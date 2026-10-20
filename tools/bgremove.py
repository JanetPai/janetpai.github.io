"""去背工具（給步驟 2、5 使用）。
- lift：用 macOS 內建「主體去背」，適合手機畫面（連陰影一起去掉）
- key ：把和背景相同顏色、且連到邊緣的區域變透明，適合圖示、卡片、圖表
"""
import os, subprocess, tempfile
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
LIFT_BIN = os.path.join(HERE, "_work", "lift")
TEXT = np.array([74, 85, 104])      # 網站內文的深灰色
CREAM = np.array([242, 241, 235])   # 網站背景色


def lift(im):
    """macOS 主體去背；找不到主體時改用 key。"""
    with tempfile.TemporaryDirectory() as d:
        src, dst = os.path.join(d, "in.png"), os.path.join(d, "out.png")
        im.convert("RGB").save(src)
        r = subprocess.run([LIFT_BIN, src, dst], capture_output=True)
        if r.returncode != 0:
            return key(im)
        out = Image.open(dst).convert("RGBA")
        out.load()
        return out


def refine_dark_edges(im, band=10, dark=70):
    """裝置外框是黑色時，用「像素是不是黑色」修整去背邊緣，讓邊線俐落。"""
    from scipy import ndimage
    a = np.asarray(im).astype(float)
    alpha = a[..., 3] > 127
    edge = ndimage.binary_dilation(alpha, iterations=band) & ~ndimage.binary_erosion(alpha, iterations=band)
    lum = a[..., :3].mean(2)
    sat = a[..., :3].max(2) - a[..., :3].min(2)
    device = (lum < dark) | ((sat < 16) & (lum < 185) & (a[..., 3] > 60))  # 黑色外框或灰色金屬
    keep = np.where(edge, device, alpha)
    keep = ndimage.binary_fill_holes(ndimage.binary_opening(keep, iterations=1))
    # 只保留最大的幾塊（電腦、手機），去掉零碎雜點
    lab, n = ndimage.label(keep)
    if n:
        sizes = ndimage.sum(keep, lab, range(1, n + 1))
        keep = np.isin(lab, np.nonzero(sizes > sizes.max() * 0.02)[0] + 1)
    soft = ndimage.gaussian_filter(keep.astype(float), 0.8) * 255
    out = a.copy()
    out[..., 3] = soft
    return Image.fromarray(out.clip(0, 255).astype(np.uint8), "RGBA")


def _flood(mask_ok, seed_mask):
    """mask_ok 裡，和 seed_mask 相連的區域。"""
    from scipy import ndimage
    lab, _ = ndimage.label(mask_ok)
    keep = np.unique(lab[seed_mask & mask_ok])
    keep = keep[keep > 0]
    return np.isin(lab, keep)


def key(im, tol=26):
    a = np.asarray(im.convert("RGB")).astype(float)
    h, w, _ = a.shape
    # 背景色：網站米白色，加上色塊底色（靠近邊緣、但不是米白色的最常見顏色）
    ring = np.concatenate([a[:12].reshape(-1, 3), a[-12:].reshape(-1, 3),
                           a[:, :12].reshape(-1, 3), a[:, -12:].reshape(-1, 3),
                           a[h // 8:-h // 8:4, w // 8:-w // 8:4].reshape(-1, 3)])
    ring = ring[np.abs(ring - CREAM).sum(1) > 15]
    if len(ring):
        q = (ring // 6).astype(int)
        vals, counts = np.unique(q, axis=0, return_counts=True)
        panel = vals[counts.argmax()] * 6 + 3
    else:
        panel = CREAM
    bgs = [CREAM, panel]
    dist = np.min([np.abs(a - b).sum(2) for b in bgs], axis=0)
    near = dist < tol
    border = np.zeros((h, w), bool)
    border[0, :] = border[-1, :] = border[:, 0] = border[:, -1] = True
    bg = _flood(near, border)

    # 背景上的陰影：顏色和底色同色相、只是比較暗 → 變成半透明黑色
    base = np.where((np.abs(a - panel).sum(2) < np.abs(a - CREAM).sum(2))[..., None], panel, CREAM)
    ratio = a / np.maximum(base, 1)
    r_mean = ratio.mean(2)
    shadow_like = (ratio.std(2) < 0.035) & (r_mean < 1.0) & (r_mean > 0.55)
    grow = _flood(shadow_like | bg, bg)
    shadow = grow & ~bg

    alpha = np.full((h, w), 255.0)
    alpha[bg] = 0
    alpha[shadow] = np.clip((1 - r_mean[shadow]) * 255, 0, 255)
    rgb = a.copy()
    rgb[shadow] = 0

    # 邊緣柔化：緊鄰背景的一圈像素依顏色接近程度給半透明
    from PIL import ImageFilter
    edge = np.asarray(Image.fromarray((bg * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3))) > 0
    edge &= ~bg & ~shadow
    soft = np.clip(dist[edge] / (tol * 2.5), 0, 1)
    alpha[edge] = np.minimum(alpha[edge], soft * 255)

    # 原本放在色塊上的白色小字／小箭頭，去背後會看不見 → 改成深灰色
    rgb = _recolor_white_text(rgb, alpha, bg)

    out = np.dstack([rgb, alpha]).clip(0, 255).astype(np.uint8)
    return Image.fromarray(out, "RGBA")


def _recolor_white_text(rgb, alpha, bg):
    from scipy import ndimage
    h, w, _ = rgb.shape
    opaque = alpha > 40
    lab, n = ndimage.label(opaque)
    if n == 0:
        return rgb
    sizes = ndimage.sum(np.ones_like(lab), lab, index=np.arange(1, n + 1))
    whiteish = (rgb.min(2) > 200)
    white_frac = ndimage.mean(whiteish, lab, index=np.arange(1, n + 1))
    # 和背景相鄰的比例：被背景包圍的小塊才是文字
    small = (sizes < h * w * 0.004) & (white_frac > 0.45)
    pick = np.isin(lab, np.nonzero(small)[0] + 1)
    # 白色程度越高，越接近文字色
    t = np.clip((rgb[pick].min(1) - 150) / 105, 0, 1)[:, None]
    rgb[pick] = rgb[pick] * (1 - t) + TEXT * t
    return rgb
