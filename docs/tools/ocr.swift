// ocr <frames_dir> <fps> -> JSON lines: {"t":sec,"items":[{"text":..,"x":..,"y":..,"w":..,"h":..,"conf":..}]}
// Uses macOS Vision (accurate). Coordinates normalised 0-1, origin top-left.
import Foundation
import Vision
import AppKit

let args = CommandLine.arguments
let dir = URL(fileURLWithPath: args[1])
let fps = Double(args[2]) ?? 6
let files = try FileManager.default.contentsOfDirectory(at: dir, includingPropertiesForKeys: nil)
    .filter { $0.pathExtension == "png" }.sorted { $0.lastPathComponent < $1.lastPathComponent }
for (i, f) in files.enumerated() {
    guard let img = NSImage(contentsOf: f), let cg = img.cgImage(forProposedRect: nil, context: nil, hints: nil) else { continue }
    let req = VNRecognizeTextRequest()
    req.recognitionLevel = .accurate
    req.usesLanguageCorrection = false
    try? VNImageRequestHandler(cgImage: cg).perform([req])
    var items: [[String: Any]] = []
    for o in req.results ?? [] {
        guard let c = o.topCandidates(1).first else { continue }
        let b = o.boundingBox
        items.append(["text": c.string, "conf": c.confidence, "x": b.minX, "y": 1 - b.maxY, "w": b.width, "h": b.height])
    }
    let rec: [String: Any] = ["t": Double(i) / fps, "items": items]
    let d = try JSONSerialization.data(withJSONObject: rec)
    print(String(data: d, encoding: .utf8)!)
}
