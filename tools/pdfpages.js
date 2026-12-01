// PDF 轉圖片＋取出文字（macOS 內建 JXA/PDFKit，不需要 Xcode）：
//   osascript -l JavaScript pdfpages.js in.pdf 輸出資料夾 起始頁 結束頁 寬度
//   每頁輸出 p{頁碼}.png 與 p{頁碼}.txt
ObjC.import('AppKit');
ObjC.import('Quartz');

function run(a) {
  var doc = $.PDFDocument.alloc.initWithURL($.NSURL.fileURLWithPath(a[0]));
  var out = a[1], first = +a[2], last = +a[3], W = +a[4], log = ['共 ' + doc.pageCount + ' 頁'];
  for (var p = first; p <= last; p++) {
    var page = doc.pageAtIndex(p - 1);
    var b = page.boundsForBox($.kPDFDisplayBoxMediaBox);
    var sc = W / b.size.width, H = Math.round(b.size.height * sc);
    var rep = $.NSBitmapImageRep.alloc.initWithBitmapDataPlanesPixelsWidePixelsHighBitsPerSampleSamplesPerPixelHasAlphaIsPlanarColorSpaceNameBytesPerRowBitsPerPixel(
      null, W, H, 8, 4, true, false, $.NSDeviceRGBColorSpace, 0, 0);
    var ctx = $.NSGraphicsContext.graphicsContextWithBitmapImageRep(rep);
    $.NSGraphicsContext.saveGraphicsState;
    $.NSGraphicsContext.setCurrentContext(ctx);
    $.NSColor.whiteColor.setFill;
    $.NSRectFill($.NSMakeRect(0, 0, W, H));
    $.CGContextScaleCTM(ctx.CGContext, sc, sc);
    page.drawWithBoxToContext($.kPDFDisplayBoxMediaBox, ctx.CGContext);
    $.NSGraphicsContext.restoreGraphicsState;
    rep.representationUsingTypeProperties($.NSBitmapImageFileTypePNG, $()).writeToFileAtomically(out + '/p' + p + '.png', true);
    var s = page.string;
    $(s && !s.isNil() ? s.js : '').writeToFileAtomicallyEncodingError(out + '/p' + p + '.txt', true, $.NSUTF8StringEncoding, null);
    log.push('p' + p + ' ' + W + 'x' + H);
  }
  return log.join('\n');
}
