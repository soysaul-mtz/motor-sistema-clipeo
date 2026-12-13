import CoreGraphics
import Foundation
let l = CGWindowListCopyWindowInfo([.optionAll], kCGNullWindowID) as! [[String: Any]]
for w in l {
    if (w["kCGWindowOwnerName"] as? String) == "Google Chrome", let b = w["kCGWindowBounds"] as? [String: Any], let h = b["Height"] as? Double, h > 300, (w["kCGWindowLayer"] as? Int) == 0 {
        print(w["kCGWindowNumber"] as! Int, Int(b["Width"] as! Double), Int(h), (w["kCGWindowName"] as? String) ?? "")
    }
}
