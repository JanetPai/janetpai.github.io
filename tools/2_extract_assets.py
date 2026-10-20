"""步驟 2：從 PDF 頁面圖裁出 Logo、首頁封面、作品主圖、合作對象、About 照片。
用法：python 2_extract_assets.py <頁面圖資料夾> <website/images>"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bgremove
import numpy as np
from PIL import Image

F, O = sys.argv[1], sys.argv[2]
K = 1.5  # 頁面圖是 PDF 的 1.5 倍大
BG = (242, 241, 235)


def page(n):
    return Image.open(f"{F}/p{n}.png").convert("RGB")


def c(im, x0, y0, x1, y1):
    return im.crop(tuple(int(v * K) for v in (x0, y0, x1, y1)))


def bbox(im, x0, y0, x1, y1, bg=BG):
    a = np.asarray(c(im, x0, y0, x1, y1)).astype(int)
    m = np.abs(a - np.array(bg)).sum(2) > 12
    ys, xs = np.where(m.any(1))[0], np.where(m.any(0))[0]
    return (x0 + xs.min() / K, y0 + ys.min() / K, x0 + (xs.max() + 1) / K, y0 + (ys.max() + 1) / K)


def save(im, name, q=82):
    im.save(f"{O}/{name}.webp", quality=q, method=6)
    print(name, im.size)


p1 = page(1)

# Logo：頂部左側第一個綠色方塊
a = np.asarray(p1.crop((int(300 * K), int(55 * K), int(420 * K), int(115 * K)))).astype(int)
m = np.abs(a - 255).sum(2) > 20
xs = np.where(m.any(0))[0]
run = [xs[0]]
for x in xs[1:]:
    if x != run[-1] + 1:
        break
    run.append(x)
ys = np.where(m[:, run[0]:run[-1] + 1].any(1))[0]
icon = p1.crop((int(300 * K) + run[0], int(55 * K) + ys[0], int(300 * K) + run[-1] + 1, int(55 * K) + ys[-1] + 1))
icon.resize((96, 96), Image.LANCZOS).save(f"{O}/logo.webp", quality=95)
icon.resize((180, 180), Image.LANCZOS).save(f"{O}/apple-touch-icon.png")
icon.resize((64, 64), Image.LANCZOS).save(f"{O}/favicon.png")

# 首頁作品封面
slugs = ["laijia", "jimao", "wenwen-investor", "wenwen-borrower", "chunlang"]
pos = [(320, 450), (980, 450), (320, 1228), (980, 1228), (320, 2006)]
for s, (x, y) in zip(slugs, pos):
    b = bbox(p1, x, y - 5, x + 625, y + 625)
    save(c(p1, *b).resize((900, 900), Image.LANCZOS), f"cover-{s}")

# 每個作品頁的主圖與合作對象 Logo
for n, s in zip([2, 3, 4, 5, 6], slugs):
    im = page(n)
    hero = c(im, 320, 596, 1600, 1556)
    if s == "laijia":  # 來嘉走走主圖：把電腦和手機從插畫背景中取出
        hero = bgremove.refine_dark_edges(bgremove.lift(hero))
        l, t, r, b = hero.getchannel("A").point(lambda v: 255 if v > 20 else 0).getbbox()
        P = 48  # 去背後裁掉多餘的透明空白
        hero = hero.crop((max(0, l - P), max(0, t - P), min(hero.width, r + P), min(hero.height, b + P)))
    save(hero, f"{s}-hero")
    b = bbox(im, 300, 505, 1650, 550)
    save(c(im, b[0] - 2, b[1] - 2, b[2] + 2, b[3] + 2), f"{s}-partners", 90)

# About 照片
p7 = page(7)
a = np.asarray(p7.crop((int(320 * K), int(300 * K), int(1130 * K), int(1324 * K)))).astype(int)
m = np.abs(a - np.array(BG)).sum(2) > 12
right = np.where(m.any(0))[0].max()
save(p7.crop((int(320 * K), int(300 * K), int(320 * K) + right + 1, int(1324 * K))), "about-photo")
