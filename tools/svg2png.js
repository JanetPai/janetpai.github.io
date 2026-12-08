// SVG 轉 PNG（macOS 內建，不需要 Xcode）：osascript -l JavaScript svg2png.js 輸入.svg 輸出.png 高度
ObjC.import('AppKit');
function run(a){
  var img=$.NSImage.alloc.initWithContentsOfFile(a[0]); if(!img||img.isNil()) throw 'cannot load';
  var s=img.size, H=Number(a[2]), W=Math.round(s.width*H/s.height);
  var rep=$.NSBitmapImageRep.alloc.initWithBitmapDataPlanesPixelsWidePixelsHighBitsPerSampleSamplesPerPixelHasAlphaIsPlanarColorSpaceNameBytesPerRowBitsPerPixel(null,W,H,8,4,true,false,$.NSCalibratedRGBColorSpace,0,0);
  $.NSGraphicsContext.saveGraphicsState;
  $.NSGraphicsContext.setCurrentContext($.NSGraphicsContext.graphicsContextWithBitmapImageRep(rep));
  img.drawInRectFromRectOperationFraction($.NSMakeRect(0,0,W,H),$.NSZeroRect,$.NSCompositingOperationSourceOver,1);
  $.NSGraphicsContext.restoreGraphicsState;
  rep.representationUsingTypeProperties($.NSBitmapImageFileTypePNG,$()).writeToFileAtomically(a[1],true);
  return W+'x'+H;
}
