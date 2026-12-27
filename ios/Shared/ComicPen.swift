import CoreText
import StepTellerCore
import SwiftUI
import UIKit

// How the comic interface of the Home is drawn (T-042): one pen on Core Graphics, for SwiftUI canvases and for layers.

/// The brand's letters as outlines, so that their black edge has round corners. Digits are always Anton's; where the
/// language's font lacks a sign, the heaviest of the system.
enum ComicType {
    private static let anton = "Anton-Regular"
    private static let eastern: String? = {
        let language = Locale.preferredLanguages.first ?? ""
        if language.hasPrefix("ja") { return "DelaGothicOne-Regular" }
        if language.hasPrefix("ko") { return "BlackHanSans-Regular" }
        if language.hasPrefix("zh-Hant") || language.hasPrefix("zh-TW") || language.hasPrefix("zh-HK") { return "NotoSansTC-Black" }
        return language.hasPrefix("zh") ? "NotoSansSC-Black" : nil
    }()

    private static func font(_ character: Character, _ size: CGFloat, rounded: Bool) -> CTFont {
        let system = UIFont.systemFont(ofSize: size, weight: rounded ? .heavy : .black)
        if rounded { return UIFont(descriptor: system.fontDescriptor.withDesign(.rounded) ?? system.fontDescriptor, size: size) as CTFont }
        let asian = character.unicodeScalars.contains { $0.value > 0x2E7F }
        // small ideograms in the brand's font run together
        for name in asian ? (size < 20 ? [] : [eastern].compactMap { $0 }) : [anton] {
            guard let font = UIFont(name: name, size: size) else { continue }
            let units = Array(String(character).utf16)
            var glyphs = [CGGlyph](repeating: 0, count: units.count)
            if CTFontGetGlyphsForCharacters(font as CTFont, units, &glyphs, units.count) { return font as CTFont }
        }
        return system as CTFont
    }

    private static func line(_ text: String, _ size: CGFloat, spacing: CGFloat, rounded: Bool) -> CTLine {
        let string = NSMutableAttributedString()
        for character in LineRule.spoken(text) {
            string.append(NSAttributedString(string: String(character), attributes: [
                NSAttributedString.Key(kCTFontAttributeName as String): font(character, size, rounded: rounded),
                NSAttributedString.Key(kCTKernAttributeName as String): spacing]))
        }
        return CTLineCreateWithAttributedString(string)
    }

    /// Outline with the baseline at y 0, starting from x 0, and its width.
    static func outline(_ text: String, _ size: CGFloat, spacing: CGFloat = 0, rounded: Bool = false) -> (path: CGPath, width: CGFloat) {
        let line = line(text, size, spacing: spacing, rounded: rounded), path = CGMutablePath()
        for run in CTLineGetGlyphRuns(line) as! [CTRun] {
            let count = CTRunGetGlyphCount(run)
            guard count > 0, let attributes = CTRunGetAttributes(run) as? [String: Any], let value = attributes[kCTFontAttributeName as String] else { continue }
            let font = value as! CTFont
            var glyphs = [CGGlyph](repeating: 0, count: count), places = [CGPoint](repeating: .zero, count: count)
            CTRunGetGlyphs(run, CFRange(), &glyphs)
            CTRunGetPositions(run, CFRange(), &places)
            for i in 0..<count {
                guard let glyph = CTFontCreatePathForGlyph(font, glyphs[i], nil) else { continue }
                path.addPath(glyph, transform: CGAffineTransform(a: 1, b: 0, c: 0, d: -1, tx: places[i].x, ty: -places[i].y))
            }
        }
        return (path, CGFloat(CTLineGetTypographicBounds(line, nil, nil, nil)))
    }

    /// Where the language lets a line end, or another `unit` begin.
    static func breaks(_ text: String, _ unit: CFOptionFlags = kCFStringTokenizerUnitLineBreak) -> [Int] {
        let all = text as NSString, words = CFStringTokenizerCreate(nil, all, CFRange(location: 0, length: all.length), unit, CFLocaleCopyCurrent())
        var cuts: [Int] = []
        while CFStringTokenizerAdvanceToNextToken(words) != [] {
            let cut = CFStringTokenizerGetCurrentTokenRange(words).location
            if cut > 0 { cuts.append(cut) }
        }
        return cuts
    }

    static func width(_ text: String, _ size: CGFloat, spacing: CGFloat = 0, rounded: Bool = false) -> CGFloat {
        CGFloat(CTLineGetTypographicBounds(line(text, size, spacing: spacing, rounded: rounded), nil, nil, nil))
    }

    /// Where each character of a small text starts, and where the last one ends, at size 10: measured once, to try many ways of breaking it.
    static func places(_ text: String) -> [CGFloat] {
        let line = line(text, 10, spacing: 0, rounded: false)
        let length: Int = (text as NSString).length
        var out: [CGFloat] = []
        for i in 0...length { out.append(CTLineGetOffsetForStringIndex(line, i, nil)) }
        return out
    }
}

extension CGPath {
    /// The few commands the drawings use: M L H V Q Z with absolute numbers.
    static func drawing(_ text: String) -> CGPath {
        let path = CGMutablePath(), scanner = Scanner(string: text)
        scanner.charactersToBeSkipped = CharacterSet(charactersIn: " ,")
        var command: Character = "M"
        func number() -> CGFloat { CGFloat(scanner.scanDouble() ?? 0) }
        while !scanner.isAtEnd {
            if let c = scanner.scanCharacters(from: CharacterSet(charactersIn: "MLHVQZ")) { command = c.last! }
            switch command {
            case "M": path.move(to: CGPoint(x: number(), y: number()))
            case "L": path.addLine(to: CGPoint(x: number(), y: number()))
            case "H": path.addLine(to: CGPoint(x: number(), y: path.currentPoint.y))
            case "V": path.addLine(to: CGPoint(x: path.currentPoint.x, y: number()))
            case "Q": let c = CGPoint(x: number(), y: number()); path.addQuadCurve(to: CGPoint(x: number(), y: number()), control: c)
            default: path.closeSubpath()
            }
        }
        return path
    }

    static func polygon(_ points: [CGPoint]) -> CGPath {
        let path = CGMutablePath()
        path.addLines(between: points)
        path.closeSubpath()
        return path
    }

    /// An open line.
    static func polyline(_ points: [CGPoint]) -> CGPath {
        let path = CGMutablePath()
        path.addLines(between: points)
        return path
    }

    static func star(_ x: CGFloat, _ y: CGFloat, _ r: CGFloat) -> CGPath {
        polygon((0..<10).map { i in
            let a = CGFloat(i) * .pi / 5 - .pi / 2, q = i % 2 == 1 ? r / 2 : r
            return CGPoint(x: x + q * cos(a), y: y + q * sin(a))
        })
    }

    /// An ink blot with a few drops.
    static func blot(_ x: CGFloat, _ y: CGFloat, _ r: CGFloat, seed: UInt64) -> CGPath {
        var random = SeededRandom(seed: seed)
        let n = 26, path = CGMutablePath()
        var radii = (0..<n).map { _ in r * (0.62 + 0.16 * .random(in: 0...1, using: &random)) }
        for i in (0..<n).shuffled(using: &random).prefix(7) { radii[i] *= .random(in: 1.35...1.95, using: &random) }
        let points = radii.enumerated().map { i, q in
            CGPoint(x: x + q * cos(CGFloat(i) * 2 * .pi / CGFloat(n)), y: y + q * sin(CGFloat(i) * 2 * .pi / CGFloat(n)))
        }
        func middle(_ a: CGPoint, _ b: CGPoint) -> CGPoint { CGPoint(x: (a.x + b.x) / 2, y: (a.y + b.y) / 2) }
        path.move(to: middle(points[n - 1], points[0]))
        for i in 0..<n { path.addQuadCurve(to: middle(points[i], points[(i + 1) % n]), control: points[i]) }
        path.closeSubpath()
        for _ in 0..<7 {
            let a = CGFloat.random(in: 0...(2 * .pi), using: &random), q = r * .random(in: 1.15...1.65, using: &random), d = r * .random(in: 0.03...0.09, using: &random)
            path.addEllipse(in: CGRect(x: x + q * cos(a) - d, y: y + q * sin(a) - d, width: 2 * d, height: 2 * d))
        }
        return path
    }
}

extension CGContext {
    private static let rgb = CGColorSpace(name: CGColorSpace.sRGB)!

    /// Filled, then outlined in ink; a nil colour is not drawn.
    func ink(_ path: CGPath, _ fill: Color?, _ line: CGFloat = 0, _ stroke: Color = Comic.ink) {
        if let fill { addPath(path); setFillColor(UIColor(fill).cgColor); fillPath() }
        guard line > 0 else { return }
        addPath(path)
        setStrokeColor(UIColor(stroke).cgColor)
        setLineWidth(line); setLineJoin(.round); setLineCap(.round)
        strokePath()
    }

    func gradient(_ path: CGPath, _ from: Color, _ to: Color) {
        guard let g = CGGradient(colorsSpace: Self.rgb, colors: [UIColor(from).cgColor, UIColor(to).cgColor] as CFArray, locations: nil) else { return }
        let r = path.boundingBoxOfPath
        saveGState()
        addPath(path); clip()
        drawLinearGradient(g, start: r.origin, end: CGPoint(x: r.minX, y: r.maxY), options: [.drawsBeforeStartLocation, .drawsAfterEndLocation])
        restoreGState()
    }

    /// From one height to another, all across.
    func gradient(_ stops: [Gradient.Stop], from top: CGFloat, to bottom: CGFloat) {
        let colors = stops.map { UIColor($0.color).cgColor } as CFArray
        guard let g = CGGradient(colorsSpace: Self.rgb, colors: colors, locations: stops.map(\.location)) else { return }
        drawLinearGradient(g, start: CGPoint(x: 0, y: top), end: CGPoint(x: 0, y: bottom), options: [.drawsBeforeStartLocation, .drawsAfterEndLocation])
    }

    /// From a point outwards.
    func glow(_ stops: [Gradient.Stop], at middle: CGPoint, reach: CGFloat) {
        let colors = stops.map { UIColor($0.color).cgColor } as CFArray
        guard let g = CGGradient(colorsSpace: Self.rgb, colors: colors, locations: stops.map(\.location)) else { return }
        drawRadialGradient(g, startCenter: middle, startRadius: 0, endCenter: middle, endRadius: reach, options: [])
    }

    /// The halftone of comics: dots that grow downwards, from `top` for `height`; then, for `more`, as large as they got.
    func dots(_ path: CGPath, _ color: Color, top: CGFloat, height: CGFloat, step: CGFloat = 4.6, strength: CGFloat = 0.5, more: CGFloat = 0) {
        let r = path.boundingBoxOfPath, rows = Int(height / step * 2) + 2, all = CGMutablePath()
        for row in 0..<rows + Int(more / step * 2) {
            let t = min(1, CGFloat(row) / CGFloat(rows)), d = step * strength * pow(max(0, (t - 0.38) / 0.62), 0.8), y = top + CGFloat(row) * step / 2
            guard d > 0.15, y + d > r.minY, y - d < r.maxY else { continue }
            var x = (r.minX / step).rounded(.down) * step + (row % 2 == 1 ? step / 2 : 0)
            while x - d < r.maxX { all.addEllipse(in: CGRect(x: x - d, y: y - d, width: 2 * d, height: 2 * d)); x += step }
        }
        saveGState()
        addPath(path); clip()
        addPath(all); setFillColor(UIColor(color).cgColor); fillPath()
        restoreGState()
    }

    enum Anchor { case start, middle }
    /// Letters with their black edge, the baseline at (x, y).
    @discardableResult
    func letters(_ text: String, _ x: CGFloat, _ y: CGFloat, _ size: CGFloat, _ color: Color = Comic.white, edge: CGFloat = 0, edgeColor: Color = Comic.ink,
                 anchor: Anchor = .start, spacing: CGFloat = 0, rounded: Bool = false) -> CGPath {
        let (outline, width) = ComicType.outline(text, size, spacing: spacing, rounded: rounded)
        var move = CGAffineTransform(translationX: anchor == .middle ? x - width / 2 : x, y: y)
        let path = outline.copy(using: &move) ?? outline
        // ideograms are full of lines: a thinner edge
        let thin = text.unicodeScalars.contains { $0.value > 0x2E7F }
        if edge > 0 { ink(path, nil, thin ? min(edge, size * 0.16) : edge, edgeColor) }
        ink(path, color)
        return path
    }

    /// Moves, turns (degrees) and slants what is drawn inside.
    func placed(_ x: CGFloat, _ y: CGFloat, turn: CGFloat = 0, slant: CGFloat = 0, scale: CGFloat = 1, _ draw: () -> Void) {
        saveGState()
        translateBy(x: x, y: y)
        rotate(by: turn * .pi / 180)
        if slant != 0 { concatenate(CGAffineTransform(a: 1, b: 0, c: tan(slant * .pi / 180), d: 1, tx: 0, ty: 0)) }
        scaleBy(x: scale, y: scale)
        draw()
        restoreGState()
    }
}

/// A piece drawn with the pen in the Designer's measures (points of a 393-wide screen), shown `u` times larger. `area` is
/// what is kept of the drawing, in the same measures.
struct ComicCanvas: View {
    let area: CGRect
    let u: CGFloat
    let draw: (CGContext) -> Void
    var body: some View {
        Canvas { context, _ in
            context.withCGContext { cg in
                cg.scaleBy(x: u, y: u)
                cg.translateBy(x: -area.minX, y: -area.minY)
                draw(cg)
            }
        }
        .frame(width: area.width * u, height: area.height * u)
        .offset(x: area.minX * u, y: area.minY * u)
        .allowsHitTesting(false)
        .accessibilityHidden(true)
    }
}

@MainActor
enum ComicImage {
    /// The same for a layer.
    static func make(_ area: CGRect, u: CGFloat, _ draw: (CGContext) -> Void) -> CGImage? {
        let format = UIGraphicsImageRendererFormat.preferred()
        format.preferredRange = .standard
        return UIGraphicsImageRenderer(size: CGSize(width: area.width * u, height: area.height * u), format: format).image { r in
            r.cgContext.scaleBy(x: u, y: u)
            r.cgContext.translateBy(x: -area.minX, y: -area.minY)
            draw(r.cgContext)
        }.cgImage
    }
}

struct SeededRandom: RandomNumberGenerator {
    private var state: UInt64
    init(seed: UInt64) { state = seed &* 0x9E3779B97F4A7C15 }
    mutating func next() -> UInt64 {
        state &+= 0x9E3779B97F4A7C15
        var z = state
        z = (z ^ (z >> 30)) &* 0xBF58476D1CE4E5B9
        z = (z ^ (z >> 27)) &* 0x94D049BB133111EB
        return z ^ (z >> 31)
    }
}
