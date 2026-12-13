import Cocoa
import ApplicationServices
// Lee (solo lectura) el árbol de accesibilidad de la ventana de Chrome: textos y enlaces.
guard AXIsProcessTrusted() else { print("SIN_PERMISO"); exit(1) }
let apps = NSRunningApplication.runningApplications(withBundleIdentifier: "com.google.Chrome")
guard let app = apps.first else { print("SIN_CHROME"); exit(1) }
let ax = AXUIElementCreateApplication(app.processIdentifier)
AXUIElementSetAttributeValue(ax, "AXEnhancedUserInterface" as CFString, kCFBooleanTrue); AXUIElementSetAttributeValue(ax, "AXManualAccessibility" as CFString, kCFBooleanTrue); sleep(3)
func attr(_ e: AXUIElement, _ k: String) -> AnyObject? { var v: AnyObject?; return AXUIElementCopyAttributeValue(e, k as CFString, &v) == .success ? v : nil }
var n = 0
func walk(_ e: AXUIElement, _ d: Int) {
  n += 1; if n > 20000 || d > 60 { return }
  let role = attr(e, "AXRole") as? String ?? ""
  let title = attr(e, "AXTitle") as? String ?? ""
  let val = attr(e, "AXValue") as? String ?? ""
  let desc = attr(e, "AXDescription") as? String ?? ""
  var url = ""
  if let u = attr(e, "AXURL") { url = "\(u)" }
  let t = [title, val, desc].filter { !$0.isEmpty }.joined(separator: " | ")
  if !t.isEmpty || !url.isEmpty { print("\(role)\t\(t)\t\(url)") }
  if let kids = attr(e, "AXChildren") as? [AXUIElement] { for k in kids { walk(k, d + 1) } }
}
if let wins = attr(ax, "AXWindows") as? [AXUIElement] { for w in wins { walk(w, 0) } }
