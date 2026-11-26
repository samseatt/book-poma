import Foundation
import PDFKit
let path = CommandLine.arguments[1]
let doc = PDFDocument(url: URL(fileURLWithPath: path))!
for i in 0..<doc.pageCount {
 let s = doc.page(at:i)?.string ?? ""
 if s.lowercased().contains("unleashed") { print("PDF page \(i+1)\n\(s)") }
}
