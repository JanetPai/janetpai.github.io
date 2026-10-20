// 步驟 1：把 PDF 每一頁轉成圖片（p1.png ~ p9.png）
// 用法：swift 1_render_pages.swift <PDF> <倍率，用 1.5>（在輸出資料夾裡執行）
import PDFKit
import AppKit
let doc = PDFDocument(url: URL(fileURLWithPath: CommandLine.arguments[1]))!
let scale = CGFloat(Double(CommandLine.arguments[2])!)
for i in 0..<doc.pageCount {
  let p = doc.page(at: i)!
  let b = p.bounds(for: .mediaBox)
  let w = Int(b.width*scale), h = Int(b.height*scale)
  let rep = NSBitmapImageRep(bitmapDataPlanes: nil, pixelsWide: w, pixelsHigh: h, bitsPerSample: 8, samplesPerPixel: 4, hasAlpha: true, isPlanar: false, colorSpaceName: .deviceRGB, bytesPerRow: 0, bitsPerPixel: 0)!
  let ctx = NSGraphicsContext(bitmapImageRep: rep)!
  NSGraphicsContext.current = ctx
  let cg = ctx.cgContext
  cg.setFillColor(NSColor.white.cgColor); cg.fill(CGRect(x:0,y:0,width:w,height:h))
  cg.scaleBy(x: scale, y: scale)
  p.draw(with: .mediaBox, to: cg)
  ctx.flushGraphics()
  try! rep.representation(using: .png, properties: [:])!.write(to: URL(fileURLWithPath: "p\(i+1).png"))
}
