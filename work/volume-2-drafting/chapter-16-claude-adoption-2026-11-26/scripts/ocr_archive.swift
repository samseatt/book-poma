import Foundation
import PDFKit
import AppKit
import Vision
let base = URL(fileURLWithPath: CommandLine.arguments[1])
let doc = PDFDocument(url: base)!
print("Pages: \(doc.pageCount)")
for i in 0..<doc.pageCount {
 autoreleasepool {
  let page = doc.page(at:i)!
  let img = page.thumbnail(of: NSSize(width:1600,height:2200), for:.mediaBox)
  var rect = CGRect(origin:.zero, size:img.size)
  guard let cg = img.cgImage(forProposedRect:&rect,context:nil,hints:nil) else { return }
  let req = VNRecognizeTextRequest(); req.recognitionLevel = .accurate
  try! VNImageRequestHandler(cgImage:cg).perform([req])
  let txt = (req.results ?? []).compactMap{$0.topCandidates(1).first?.string}.joined(separator:"\n")
  if txt.lowercased().contains("unleashed") {
   print("FOUND PDF PAGE \(i+1)\n\(txt)")
   try! txt.write(to:base.deletingLastPathComponent().appendingPathComponent("einstein-page-\(i+1).txt"),atomically:true,encoding:.utf8)
   let rep = NSBitmapImageRep(cgImage:cg)
   try! rep.representation(using:.png,properties:[:])!.write(to:base.deletingLastPathComponent().appendingPathComponent("einstein-page-\(i+1).png"))
  }
 }
}
