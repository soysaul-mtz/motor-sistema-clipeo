// personas <video> <inicio_s> <fin_s> [fps=5]  -> JSON: [{"t":..,"p":[[cx,cy,w,h],...],"c":[[cx,cy,w,h],...]}] (coords 0-1, origen arriba-izquierda)
import Foundation
import AVFoundation
import Vision
import CoreImage
let a = CommandLine.arguments
guard a.count >= 4, let ini = Double(a[2]), let fin = Double(a[3]) else { FileHandle.standardError.write("uso: personas <video> <ini> <fin> [fps]\n".data(using: .utf8)!); exit(1) }
let fps = a.count > 4 ? (Double(a[4]) ?? 5) : 5
let asset = AVURLAsset(url: URL(fileURLWithPath: a[1]))
let gen = AVAssetImageGenerator(asset: asset)
gen.requestedTimeToleranceBefore = CMTime(seconds: 0.05, preferredTimescale: 600); gen.requestedTimeToleranceAfter = CMTime(seconds: 0.05, preferredTimescale: 600)
gen.appliesPreferredTrackTransform = true
var out: [[String: Any]] = []
var t = ini
while t <= fin {
    if let img = try? gen.copyCGImage(at: CMTime(seconds: t, preferredTimescale: 600), actualTime: nil) {
        let h = VNImageRequestHandler(cgImage: img, options: [:])
        let rp = VNDetectHumanRectanglesRequest(); rp.upperBodyOnly = false
        let rf = VNDetectFaceRectanglesRequest()
        try? h.perform([rp, rf])
        func conv(_ r: CGRect) -> [Double] { return [Double(r.midX), Double(1 - r.midY), Double(r.width), Double(r.height)] }
        var p: [[Double]] = []; var c: [[Double]] = []
        for r in rp.results ?? [] { p.append(conv(r.boundingBox)) }
        for r in rf.results ?? [] { c.append(conv(r.boundingBox)) }
        // caras chicas (plano general): se vuelve a buscar en mosaicos del escenario (mitad de arriba), donde la cara ocupa más del recorte
        let W = Double(img.width), H = Double(img.height)
        for (x0, x1) in [(0.0, 0.5), (0.25, 0.75), (0.5, 1.0)] {
            let rect = CGRect(x: x0 * W, y: 0, width: (x1 - x0) * W, height: 0.55 * H)
            guard let sub = img.cropping(to: rect) else { continue }
            let h2 = VNImageRequestHandler(cgImage: sub, options: [:]); let r2 = VNDetectFaceRectanglesRequest()
            try? h2.perform([r2])
            for r in r2.results ?? [] {
                let b = r.boundingBox
                let cx = x0 + Double(b.midX) * (x1 - x0), cy = (1 - Double(b.midY)) * 0.55, w = Double(b.width) * (x1 - x0), hh = Double(b.height) * 0.55
                if !c.contains(where: { abs($0[0] - cx) < 0.03 && abs($0[1] - cy) < 0.05 }) { c.append([cx, cy, w, hh]) }
            }
        }
        var e: [String: Any] = [:]
        e["t"] = (t * 1000).rounded() / 1000; e["p"] = p; e["c"] = c
        out.append(e)
    }
    t += 1 / fps
}
let d = try! JSONSerialization.data(withJSONObject: out)
print(String(data: d, encoding: .utf8)!)
