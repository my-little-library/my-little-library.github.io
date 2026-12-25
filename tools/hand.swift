// 손글씨 한 줄을 SVG 선으로 옮긴다: swift tools/hand.swift <NanumPenScript-Regular.ttf> < 문장들 > tools/parts/hand.json
// 글꼴 파일을 웹에 올리지 않으려고 쓴다. 글꼴은 앱 저장소의 MyLittleLibrary/Fonts/에 있다.
import CoreText
import Foundation

let url = URL(fileURLWithPath: CommandLine.arguments[1]) as CFURL
let descriptor = (CTFontManagerCreateFontDescriptorsFromURL(url) as! [CTFontDescriptor])[0]
let size = 100.0
let font = CTFontCreateWithFontDescriptor(descriptor, size, nil)
let up = Int(CTFontGetAscent(font).rounded()), down = Int(CTFontGetDescent(font).rounded())
var result: [String: [String: Any]] = [:]

while let words = readLine() {
    let line = CTLineCreateWithAttributedString(NSAttributedString(string: words, attributes: [.init(kCTFontAttributeName as String): font]))
    var path = ""
    func at(_ p: CGPoint, _ o: CGPoint) -> String { String(format: "%.1f %.1f", p.x + o.x, Double(up) - p.y - o.y) }
    for run in CTLineGetGlyphRuns(line) as! [CTRun] {
        let used = (CTRunGetAttributes(run) as NSDictionary)[kCTFontAttributeName] as! CTFont
        guard CTFontCopyPostScriptName(used) == CTFontCopyPostScriptName(font) else { fatalError("글꼴에 없는 글자: \(words)") }
        let count = CTRunGetGlyphCount(run)
        var glyphs = [CGGlyph](repeating: 0, count: count), origins = [CGPoint](repeating: .zero, count: count)
        CTRunGetGlyphs(run, CFRange(), &glyphs); CTRunGetPositions(run, CFRange(), &origins)
        for (glyph, o) in zip(glyphs, origins) {
            CTFontCreatePathForGlyph(used, glyph, nil)?.applyWithBlock { pointer in
                let e = pointer.pointee, p = e.points
                switch e.type {
                case .moveToPoint: path += "M" + at(p[0], o)
                case .addLineToPoint: path += "L" + at(p[0], o)
                case .addQuadCurveToPoint: path += "Q" + at(p[0], o) + " " + at(p[1], o)
                case .addCurveToPoint: path += "C" + at(p[0], o) + " " + at(p[1], o) + " " + at(p[2], o)
                case .closeSubpath: path += "Z"
                @unknown default: break
                }
            }
        }
    }
    result[words] = ["width": Int(CTLineGetTypographicBounds(line, nil, nil, nil).rounded(.up)), "height": up + down, "path": path]
}
print(String(data: try! JSONSerialization.data(withJSONObject: result, options: [.sortedKeys, .withoutEscapingSlashes]), encoding: .utf8)!)
