// 圖片小工具（macOS 內建 JXA，不需要 Xcode）：
//   osascript -l JavaScript imgtool.js dropcaption in.png out.png [0.025]  裁掉圖片最下方的一段說明文字（數字＝說明上方空白至少佔圖高的比例）
//   osascript -l JavaScript imgtool.js stack out.png a.png b.png     把多張圖由上而下疊成一張（置中、透明底）
//   osascript -l JavaScript imgtool.js row out.png a.png b.png       把多張圖由左而右並排成一張（上緣對齊、透明底）
//   osascript -l JavaScript imgtool.js unwrap in.png out.png         把排成上下兩排的 Logo 改成一整排
//   osascript -l JavaScript imgtool.js cover in.png out.png 900 [top] 裁成正方形封面（預設置中，top=從上方取）
//   osascript -l JavaScript imgtool.js mask in.png out.png x0 y0 x1 y1  用周圍的底色蓋掉一塊範圍（座標是寬高的比例 0～1，例如遮掉個資）
//   osascript -l JavaScript imgtool.js crop in.png out.png x y w h      裁出一塊矩形範圍（像素，x y 為左上角）
ObjC.import('AppKit');

function load(p) {
  var rep = $.NSBitmapImageRep.imageRepWithData($.NSData.dataWithContentsOfFile(p));
  if (!rep || rep.isNil()) throw new Error('讀不到圖片：' + p);
  rep.setSize($.NSMakeSize(Number(rep.pixelsWide), Number(rep.pixelsHigh)));  // 以像素為單位，不受 DPI 影響
  return rep;
}

function newRep(w, h) {
  return $.NSBitmapImageRep.alloc.initWithBitmapDataPlanesPixelsWidePixelsHighBitsPerSampleSamplesPerPixelHasAlphaIsPlanarColorSpaceNameBytesPerRowBitsPerPixel(
    null, w, h, 8, 4, true, false, $.NSDeviceRGBColorSpace, 0, 0);
}

// 把 rep 的 (sx, sy, w, h) 範圍（sy 從上方算起）畫到 dst 的 (dx, dyTop)
function blit(dst, dstH, rep, sx, syTop, w, h, dx, dyTop) {
  $.NSGraphicsContext.saveGraphicsState;
  $.NSGraphicsContext.setCurrentContext($.NSGraphicsContext.graphicsContextWithBitmapImageRep(dst));
  var src = Number(rep.pixelsHigh);
  rep.drawInRectFromRectOperationFractionRespectFlippedHints(
    $.NSMakeRect(dx, dstH - dyTop - h, w, h),
    $.NSMakeRect(sx, src - syTop - h, w, h),
    $.NSCompositingOperationCopy, 1, false, $());
  $.NSGraphicsContext.restoreGraphicsState;
}

function save(rep, p) {
  rep.setSize($.NSMakeSize(Number(rep.pixelsWide), Number(rep.pixelsHigh)));
  rep.representationUsingTypeProperties($.NSBitmapImageFileTypePNG, $()).writeToFileAtomically(p, true);
}

// 每一列是否有內容（不透明且不是接近白色）
function rowsWithInk(rep) {
  var W = Number(rep.pixelsWide), H = Number(rep.pixelsHigh), step = Math.max(1, Math.floor(W / 400)), ink = [];
  for (var y = 0; y < H; y++) {
    var hit = false;
    for (var x = 0; x < W && !hit; x += step) {
      var c = rep.colorAtXY(x, y);
      if (c.alphaComponent > 0.1) {
        var rgb = c.colorUsingColorSpace($.NSColorSpace.deviceRGBColorSpace);
        if (rgb.redComponent + rgb.greenComponent + rgb.blueComponent < 2.8) hit = true;
      }
    }
    ink.push(hit);
  }
  return ink;
}

function dropcaption(inp, out, gapRatio) {
  var rep = load(inp), W = Number(rep.pixelsWide), H = Number(rep.pixelsHigh), ink = rowsWithInk(rep);
  var y = H - 1;
  while (y > 0 && !ink[y]) y--;              // 底部空白
  var capBottom = y;
  // 說明文字（最多兩三行）：往上找到一段夠寬的空白就停
  var gapNeed = Math.round(H * (gapRatio || 0.025)), gap = 0;
  while (y > 0) {
    if (ink[y]) gap = 0; else if (++gap >= gapNeed) break;
    y--;
  }
  var capTop = y + gap;
  while (y > 0 && !ink[y]) y--;               // 說明上方的空白
  var margin = Math.round(H * 0.02), bottom = Math.min(H, y + 1 + margin);
  if (capBottom - capTop > H * 0.2) throw new Error('最下方那段太高，不像說明文字：' + inp);
  var top = 0;
  while (top < bottom && !ink[top]) top++;    // 順便去掉上方空白
  top = Math.max(0, top - margin);
  var keep = bottom - top, dst = newRep(W, keep);
  blit(dst, keep, rep, 0, top, W, keep, 0, 0);
  save(dst, out);
  return out + ' ' + W + 'x' + keep;
}

function stack(out, files) {
  var reps = files.map(load), gap = 80;
  var W = Math.max.apply(null, reps.map(function (r) { return Number(r.pixelsWide); }));
  var H = reps.reduce(function (s, r) { return s + Number(r.pixelsHigh); }, 0) + gap * (reps.length - 1);
  var dst = newRep(W, H), y = 0;
  reps.forEach(function (r) {
    blit(dst, H, r, 0, 0, Number(r.pixelsWide), Number(r.pixelsHigh), Math.round((W - Number(r.pixelsWide)) / 2), y);
    y += Number(r.pixelsHigh) + gap;
  });
  save(dst, out);
  return out + ' ' + W + 'x' + H;
}

// 由左而右並排（上緣對齊）
function row(out, files) {
  var reps = files.map(load), gap = 120;
  var W = reps.reduce(function (s, r) { return s + Number(r.pixelsWide); }, 0) + gap * (reps.length - 1);
  var H = Math.max.apply(null, reps.map(function (r) { return Number(r.pixelsHigh); }));
  var dst = newRep(W, H), x = 0;
  reps.forEach(function (r) {
    blit(dst, H, r, 0, 0, Number(r.pixelsWide), Number(r.pixelsHigh), x, 0);
    x += Number(r.pixelsWide) + gap;
  });
  save(dst, out);
  return out + ' ' + W + 'x' + H;
}

// 兩排的 Logo 拆成上下兩半，再左右接成一排（從最靠近中間的空白處切開）
function unwrap(inp, out) {
  var rep = load(inp), W = Number(rep.pixelsWide), H = Number(rep.pixelsHigh), ink = rowsWithInk(rep);
  var cut = -1;
  for (var d = 0; d < H / 2 && cut < 0; d++)
    [Math.floor(H / 2) - d, Math.floor(H / 2) + d].forEach(function (y) { if (cut < 0 && !ink[y]) cut = y; });
  if (cut < 0) throw new Error('找不到上下兩排之間的空白：' + inp);
  var t0 = 0, t1 = cut, b0 = cut, b1 = H;
  while (t0 < t1 && !ink[t0]) t0++;
  while (t1 > t0 && !ink[t1 - 1]) t1--;
  while (b0 < b1 && !ink[b0]) b0++;
  while (b1 > b0 && !ink[b1 - 1]) b1--;
  var hh = Math.max(t1 - t0, b1 - b0), gap = Math.round(hh * 0.6), OW = W * 2 + gap;
  var dst = newRep(OW, hh);
  blit(dst, hh, rep, 0, t0, W, t1 - t0, 0, Math.round((hh - (t1 - t0)) / 2));
  blit(dst, hh, rep, 0, b0, W, b1 - b0, W + gap, Math.round((hh - (b1 - b0)) / 2));
  save(dst, out);
  return out + ' ' + OW + 'x' + hh;
}

// 用範圍左側外面一點的顏色（底色）填滿矩形範圍；座標是寬高的比例，(x0, y0) 為左上角
function mask(inp, out, x0, y0, x1, y1) {
  var rep = load(inp), W = Number(rep.pixelsWide), H = Number(rep.pixelsHigh);
  var l = Math.round(W * x0), t = Math.round(H * y0), r = Math.round(W * x1), b = Math.round(H * y1);
  var bg = rep.colorAtXY(Math.max(0, l - Math.round(W * 0.01)), t);
  var dst = newRep(W, H);                     // 原圖的像素格式不一定能直接畫，先複製到新畫布
  blit(dst, H, rep, 0, 0, W, H, 0, 0);
  $.NSGraphicsContext.saveGraphicsState;
  $.NSGraphicsContext.setCurrentContext($.NSGraphicsContext.graphicsContextWithBitmapImageRep(dst));
  bg.colorUsingColorSpace($.NSColorSpace.deviceRGBColorSpace).colorWithAlphaComponent(1).setFill;
  $.NSRectFill($.NSMakeRect(l, H - b, r - l, b - t));
  $.NSGraphicsContext.restoreGraphicsState;
  save(dst, out);
  return out;
}

// 裁出一塊矩形範圍（像素，(x, y) 為左上角）
function crop(inp, out, x, y, w, h) {
  var rep = load(inp), dst = newRep(w, h);
  blit(dst, h, rep, x, y, w, h, 0, 0);
  save(dst, out);
  return out + ' ' + w + 'x' + h;
}

// 裁成正方形並縮放（首頁卡片封面）；anchor=top 從上方取（海報標題在上方時用），預設置中
function cover(inp, out, size, anchor) {
  var rep = load(inp), W = Number(rep.pixelsWide), H = Number(rep.pixelsHigh), s = Math.min(W, H);
  var sx = Math.round((W - s) / 2), syTop = anchor === 'top' ? 0 : Math.round((H - s) / 2);
  var dst = newRep(size, size);
  $.NSGraphicsContext.saveGraphicsState;
  $.NSGraphicsContext.setCurrentContext($.NSGraphicsContext.graphicsContextWithBitmapImageRep(dst));
  $.NSGraphicsContext.currentContext.imageInterpolation = $.NSImageInterpolationHigh;
  rep.drawInRectFromRectOperationFractionRespectFlippedHints(
    $.NSMakeRect(0, 0, size, size), $.NSMakeRect(sx, H - syTop - s, s, s),
    $.NSCompositingOperationCopy, 1, false, $());
  $.NSGraphicsContext.restoreGraphicsState;
  save(dst, out);
  return out + ' ' + size + 'x' + size;
}

function run(argv) {
  if (argv[0] === "mask") return mask(argv[1], argv[2], +argv[3], +argv[4], +argv[5], +argv[6]);
  if (argv[0] === 'crop') return crop(argv[1], argv[2], +argv[3], +argv[4], +argv[5], +argv[6]);
  if (argv[0] === 'cover') return cover(argv[1], argv[2], +argv[3], argv[4]);
  if (argv[0] === 'unwrap') return unwrap(argv[1], argv[2]);
  if (argv[0] === 'dropcaption') return dropcaption(argv[1], argv[2], +argv[3]);
  if (argv[0] === 'stack') return stack(argv[1], argv.slice(2));
  if (argv[0] === 'row') return row(argv[1], argv.slice(2));
  throw new Error('用法：dropcaption in out | stack out a b ... | row out a b ...');
}
