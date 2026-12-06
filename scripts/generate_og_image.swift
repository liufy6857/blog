import AppKit
import CoreText

let W = 1200, H = 630

// 创建 RGBA 位图
guard let rep = NSBitmapImageRep(bitmapDataPlanes: nil, pixelsWide: W, pixelsHigh: H,
                                 bitsPerSample: 8, samplesPerPixel: 4, hasAlpha: true,
                                 isPlanar: false, colorSpaceName: .deviceRGB,
                                 bytesPerRow: 0, bitsPerPixel: 0) else {
    fatalError("无法创建位图")
}
guard let ctx = NSGraphicsContext(bitmapImageRep: rep) else { fatalError("无法创建上下文") }
NSGraphicsContext.saveGraphicsState()
NSGraphicsContext.current = ctx
let cg = ctx.cgContext

// 1. 对角蓝渐变背景 #3b82f6 -> #1e40af
let colors = [
    NSColor(calibratedRed: 59.0/255, green: 130.0/255, blue: 246.0/255, alpha: 1).cgColor,
    NSColor(calibratedRed: 30.0/255, green: 64.0/255, blue: 175.0/255, alpha: 1).cgColor
] as CFArray
let grad = CGGradient(colorsSpace: CGColorSpaceCreateDeviceRGB(), colors: colors, locations: [0, 1])!
cg.drawLinearGradient(grad, start: CGPoint(x: 0, y: CGFloat(H)), end: CGPoint(x: CGFloat(W), y: 0), options: [])

// 2. logo：圆角方框轮廓 + 圆环（白 8pt）
cg.setStrokeColor(NSColor.white.cgColor)
cg.setLineWidth(8)
let logoRect = CGRect(x: 72, y: CGFloat(H) - 72 - 80, width: 80, height: 80)
let logoPath = CGPath(roundedRect: logoRect, cornerWidth: 20, cornerHeight: 20, transform: nil)
cg.addPath(logoPath)
cg.strokePath()
let circleRect = CGRect(x: 112 - 24, y: CGFloat(H) - 112 - 24, width: 48, height: 48)
cg.strokeEllipse(in: circleRect)

// 3. 文字（CTLine，原点左下，y = 630 - svg_y）
func drawText(_ s: String, _ x: CGFloat, _ ySvg: CGFloat, _ size: CGFloat, _ bold: Bool, _ alpha: CGFloat) {
    let postscript = bold ? "PingFangSC-Semibold" : "PingFangSC-Regular"
    let font = CTFontCreateWithName(postscript as CFString, size, nil)
    var attrs: [NSAttributedString.Key: Any] = [:]
    attrs[NSAttributedString.Key(kCTFontAttributeName as String)] = font
    attrs[NSAttributedString.Key(kCTForegroundColorAttributeName as String)] =
        NSColor.white.withAlphaComponent(alpha).cgColor
    let astr = NSAttributedString(string: s, attributes: attrs)
    let line = CTLineCreateWithAttributedString(astr)
    cg.textPosition = CGPoint(x: x, y: CGFloat(H) - ySvg)
    CTLineDraw(line, cg)
}
drawText("Omom", 72, 300, 88, true, 1.0)
drawText("虚拟化 · 网络 · 存储 · 系统 · 容器 · Linux", 72, 400, 44, false, 0.9)
drawText("技术笔记与部署实践", 72, 520, 30, false, 0.72)

NSGraphicsContext.restoreGraphicsState()

// 4. 输出 PNG
guard let png = rep.representation(using: .png, properties: [:]) else { fatalError("编码失败") }
let out = URL(fileURLWithPath: CommandLine.arguments.count > 1 ? CommandLine.arguments[1] : "og-image.png")
try! png.write(to: out)
print("OK ->", out.path, "size \(W)x\(H)")