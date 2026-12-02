// 參考工具：用 macOS 內建文字辨識讀出圖片上的文字（步驟 5 的文字就是用它取出後人工校對的）
// 用法：swiftc -O -o ocr ocr.swift && ./ocr 輸出.json 圖1.png 圖2.png ...
import Vision
import AppKit
import Foundation
// usage: ocr out.json img1 img2 ...
var all: [String: [[String: Any]]] = [:]
for path in CommandLine.arguments.dropFirst(2) {
  guard let img = NSImage(contentsOfFile: path), let cg = img.cgImage(forProposedRect: nil, context: nil, hints: nil) else { continue }
  let W = Double(cg.width), H = Double(cg.height)
  let req = VNRecognizeTextRequest()
  req.recognitionLevel = .accurate
  req.recognitionLanguages = ["zh-Hant", "en-US"]
  req.usesLanguageCorrection = true
  try? VNImageRequestHandler(cgImage: cg).perform([req])
  var lines: [[String: Any]] = []
  for o in req.results ?? [] {
    guard let t = o.topCandidates(1).first else { continue }
    let b = o.boundingBox
    lines.append(["t": t.string, "x": Int(b.minX*W), "y": Int((1-b.maxY)*H), "w": Int(b.width*W), "h": Int(b.height*H)])
  }
  all[(path as NSString).lastPathComponent] = lines
}
let d = try! JSONSerialization.data(withJSONObject: all, options: [.prettyPrinted, .sortedKeys])
try! d.write(to: URL(fileURLWithPath: CommandLine.arguments[1]))
