import StepTellerCore
import SwiftUI

// The drawings of the Home (T-042 §5), ported from the Designer's `fumetto.py`: measures in points of a 393 × 852 screen.

extension CGContext {
    /// «22 GIORNI» with the red line under it.
    func title(_ days: String, _ line: String, dots halftone: Bool) {
        let w1 = ComicType.width(days, 29) + 56, w2 = ComicType.width(line, 14, spacing: 0.35) + 26
        placed(20, 70, turn: -5, slant: -7, scale: min(1, max(0.75, 245 / max(w1, w2)))) {
            ink(.blot(8, 6, 17, seed: 3), Comic.ink)
            ink(.blot(max(w1, w2) - 6, 44, 16, seed: 4), Comic.ink)
            let plate = CGPath.polygon([CGPoint(x: 0, y: 3), CGPoint(x: w1, y: 0), CGPoint(x: w1 - 5, y: 39), CGPoint(x: -5, y: 41)])
            let under = CGPath.polygon([CGPoint(x: -1, y: 38), CGPoint(x: w2 + 4, y: 36), CGPoint(x: w2 - 1, y: 61), CGPoint(x: -7, y: 63)])
            placed(3, 4) { ink(plate, Comic.ink, 2.6); if !line.isEmpty { ink(under, Comic.ink, 2.6) } }
            if !line.isEmpty { ink(under, Comic.redLow, 2.6) }          // the count is not known yet: only the days
            gradient(plate, Comic.goldTop, Comic.goldLow)
            if halftone { dots(plate, Comic.goldDots, top: 0, height: 40, step: 4, strength: 0.42) }
            ink(plate, nil, 2.6)
            pennant()
            letters(days, 41, 32.5, 29, edge: 6.5)
            letters(line, 9, 55, 14, spacing: 0.35)
        }
    }

    private func pennant() {
        ink(.drawing("M13,8 V37"), nil, 5.4)
        ink(.drawing("M13,8 V36"), nil, 2, Comic.cream)
        ink(.drawing("M14,9 L32,13 L27,18 L32,24 L14,24 Z"), Comic.red, 2.2)
    }

    /// The ticket of the Jolly days; grey when none is left.
    func ticket(_ text: String, full: Bool) {
        let w = ComicType.width(text, 18.5) + 50
        placed(23, 146, turn: -4) {
            let path = CGMutablePath()
            path.addLines(between: [(4, 0), (w, 0), (w - 5, 8), (w, 14), (w - 5, 20), (w - 1, 30), (2, 30), (6, 22), (0, 15), (6, 8)].map { CGPoint(x: $0.0, y: $0.1) })
            path.closeSubpath()
            placed(2.5, 3.5) { ink(path, Comic.ink, 2.6) }
            if full { gradient(path, Comic.orangeLeft, Comic.orangeRight, across: true) } else { ink(path, Comic.grey) }
            ink(path, nil, 2.6)
            placed(12, -4, turn: 4) { jollyCard(full: full) }
            letters(text, 43, 22, 18.5, edge: 5)
        }
    }
    private func jollyCard(full: Bool) {
        ink(CGPath(roundedRect: CGRect(x: 0, y: 0, width: 24, height: 34), cornerWidth: 4, cornerHeight: 4, transform: nil), full ? Comic.red : Comic.greyCard, 2.6)
        ink(CGPath(roundedRect: CGRect(x: 3, y: 3, width: 18, height: 28), cornerWidth: 2, cornerHeight: 2, transform: nil), nil, 1, Comic.white.opacity(0.6))
        ink(.star(12, 17, 7.6), full ? Comic.yellow : Comic.greyStar, 1.8)
    }

    /// Very large text: the two plates, straight, with the numbers alone. `x` and width come from the caller.
    func plate(_ text: String, x: CGFloat, width: CGFloat, size: CGFloat, jolly: Bool, full: Bool = true) {
        ink(CGPath(roundedRect: CGRect(x: x, y: 64, width: width, height: 50), cornerWidth: 12, cornerHeight: 12, transform: nil),
            jolly ? (full ? Comic.orangeRight : Comic.greyStar) : Comic.goldLow, 2.8)
        if jolly { placed(x + 11, 72) { jollyCard(full: full) } } else {
            placed(x + 2, 66) { pennant() }
        }
        letters(text, x + 46, 89 + size * 0.36, size, Comic.ink, rounded: true)
    }

    enum RoundSign { case bars, sliders }
    func roundButton(_ sign: RoundSign, down: Bool) {
        let circle = CGPath(ellipseIn: CGRect(x: -22, y: -22, width: 44, height: 44), transform: nil)
        ink(.blot(0, 1, 24, seed: sign == .bars ? 11 : 14), Comic.ink)
        placed(2, 3.5) { ink(circle, Comic.ink) }
        placed(down ? 1 : 0, down ? 2 : 0) {
            ink(circle, Comic.white, 3)
            switch sign {
            case .bars:
                for (x, y, h) in [(-10, 1, 8), (-4, -6, 15), (2, -11, 20), (8, -3, 12)] as [(CGFloat, CGFloat, CGFloat)] {
                    ink(CGPath(roundedRect: CGRect(x: x, y: y, width: 4.6, height: h), cornerWidth: 1, cornerHeight: 1, transform: nil), Comic.ink)
                }
            case .sliders:
                ink(.drawing("M-11,-8 H11 M-11,0 H11 M-11,8 H11"), nil, 2.4)
                for (x, y) in [(5, -8), (-5, 0), (2, 8)] as [(CGFloat, CGFloat)] {
                    ink(CGPath(ellipseIn: CGRect(x: x - 3, y: y - 3, width: 6, height: 6), transform: nil), Comic.white, 2.4)
                }
            }
        }
    }

    /// A paper ribbon with its folded tails, its corner at (x, y).
    func ribbon(_ text: String, _ x: CGFloat, _ y: CGFloat, size: CGFloat, turn: CGFloat, red: Bool = false, most: CGFloat = 340) {
        let w = ComicType.width(text, size) + 24, h = size * 1.55
        placed(x, y, turn: turn, scale: min(1, max(0.75, most / (w + 20)))) {
            for (x0, v) in [(0, -1), (w, 1)] as [(CGFloat, CGFloat)] {
                ink(.polygon([CGPoint(x: x0 - v * 9, y: 5), CGPoint(x: x0 + v * 10, y: 5), CGPoint(x: x0 + v * 5, y: 5 + h / 2), CGPoint(x: x0 + v * 10, y: 5 + h),
                              CGPoint(x: x0 - v * 9, y: 5 + h)]), red ? Comic.redBack : Comic.paperBack, 2.2)
            }
            ink(CGPath(rect: CGRect(x: 0, y: 0, width: w, height: h), transform: nil), red ? Comic.redLow : Comic.paper, 2.4)
            letters(text, w / 2, h * 0.78, size, red ? Comic.white : Comic.ink, anchor: .middle)
        }
    }

    /// The day's number with «PASSI» beside it and the goal's ribbon below. 80 until it is 200 wide, then smaller: the ribbon
    /// never reaches the flag.
    func number(_ steps: String, _ word: String, goal: String, dots halftone: Bool, ribbonScale: CGFloat) {
        let size = min(80, 80 * 200 / max(1, ComicType.width(steps, 80))), w = ComicType.width(steps, size), x = w + 14
        let small = min(27, 27 * (393 - 22 - 16 - x) / max(1, ComicType.width(word, 27)))
        placed(22, 729, turn: -4, slant: -6) {
            letters(steps, 3, 5, size, Comic.ink, edge: 10, spacing: 1)
            let path = letters(steps, 0, 0, size, edge: 9, spacing: 1)
            if halftone { dots(path, Comic.numberDots, top: -80, height: 84) }
            letters(word, x + 2, -31, small, Comic.ink, edge: 7)
            letters(word, x, -34, small, edge: 6.5)
        }
        ribbon(goal, 22 + x + 7, 729 - (x + 40) * 0.07 - 24, size: 14.5 * ribbonScale, turn: -4, most: 393 - 16 - (22 + x + 7))
    }

    /// Very large text: the number alone keeps the brand's letters.
    func largeNumber(_ steps: String, _ word: String) {
        let size = min(76, 76 * 215 / max(1, ComicType.width(steps, 76))), x = 34 + ComicType.width(steps, size)
        letters(steps, 20, 619, size, edge: 9)
        letters(word, x, 617, min(30, 30 * (377 - x) / max(1, ComicType.width(word, 30, rounded: true))), edge: 7, rounded: true)
    }

    /// The meadow under the road, with its white edge: slanted, or straight and higher (`top`).
    func meadow(_ light: SloLight, top: CGFloat?, dots halftone: Bool, bottom: CGFloat) {
        let c = Comic.meadow(light), left = top ?? 669, right = top ?? 641
        ink(.polygon([CGPoint(x: -5, y: left + 4), CGPoint(x: 398, y: right + 4), CGPoint(x: 398, y: bottom), CGPoint(x: -5, y: bottom)]), c.near)
        let hill = CGPath.drawing("M-5,756 Q48,727 100,734 Q145,739 190,746 Q262,755 325,722 Q362,709 398,716 V\(bottom) H-5 Z")
        ink(hill, c.far)
        if halftone { dots(hill, c.dots, top: 716, height: 130, step: 6, strength: 0.3, more: 100) }
        for (x, y) in [(250, 694), (285, 710), (18, 746), (374, 684), (226, 724)] as [(CGFloat, CGFloat)] {
            let grass = CGPath.drawing("M\(x),\(y) L\(x - 3),\(y - 7) M\(x + 2),\(y) V\(y - 9) M\(x + 4),\(y) L\(x + 8),\(y - 7)")
            ink(grass, nil, 1.8, c.dots.opacity(0.75))
        }
        let edge = CGPath.polygon([CGPoint(x: -10, y: left), CGPoint(x: 403, y: right)])
        ink(edge, nil, 13)
        ink(edge, nil, 7, Comic.white)
    }

    /// The five places of the road, each in a 40 × 40 box with its foot at (20, 39): house, train, bridge, temple, flag.
    func place(_ n: Int, off: Bool) {
        let red = off ? Comic.offRed : Comic.red, roof = off ? Comic.offRoof : Comic.roof, cream = off ? Comic.offCream : Comic.cream
        let wood = off ? Comic.offWood : Comic.wood, glass = off ? Comic.offGlass : Comic.glass, lamp = off ? Comic.offCream : Comic.yellow
        func p(_ d: String, _ c: Color, _ line: CGFloat = 2) { ink(.drawing(d), c, line) }
        switch n {
        case 0:
            p("M7,20 H33 V39 H7 Z", cream); p("M2,21 L10,7 H30 L38,21 Z", roof); p("M12,26 H20 V39 H12 Z", wood, 1.6); p("M24,25 H30 V31 H24 Z", lamp, 1.6)
            ink(.drawing("M13,12 L10,18 M20,11 V18 M27,12 L30,18"), nil, 1.4, Comic.white.opacity(0.7))
        case 1:
            p("M3,36 H37 V39 H3 Z", roof, 1.6); p("M8,10 Q8,5 13,5 H27 Q32,5 32,10 V35 H8 Z", cream); p("M8,24 H32 V35 H8 Z", red)
            p("M11,10 H19 V20 H11 Z", glass, 1.6); p("M21,10 H29 V20 H21 Z", glass, 1.6)
            for x in [13.0, 27] { ink(CGPath(ellipseIn: CGRect(x: x - 2.2, y: 27.3, width: 4.4, height: 4.4), transform: nil), lamp, 1.2) }
        case 2:
            p("M1,35 Q20,12 39,35 L33,39 Q20,24 7,39 Z", red)
            let rail = CGPath.drawing("M4,24 Q20,5 36,24 M4,34 V21 M13,26 V15 M20,23 V13 M27,26 V15 M36,34 V21")
            ink(rail, nil, 5.2); ink(rail, nil, 2.2, red)
        case 3:
            p("M9,27 H31 V39 H9 Z", red); p("M16,30 H24 V39 H16 Z", cream, 1.6); p("M2,28 Q10,24 12,18 H28 Q30,24 38,28 Z", roof)
            p("M13,12 H27 V19 H13 Z", red, 1.8); p("M6,14 Q14,10 20,3 Q26,10 34,14 Z", roof)
            ink(.drawing("M20,4 V-3"), nil, 4); ink(.drawing("M20,3 V-2"), nil, 1.6, lamp)
        default: flag(9, 39, height: 40, cloth: CGSize(width: 25, height: 17))
        }
    }

    /// Chequered flag: `phase` turns once for a whole wave.
    func flag(_ x: CGFloat, _ y: CGFloat, height h: CGFloat, cloth: CGSize, line: CGFloat = 2.2, phase: CGFloat = 0) {
        func f(_ u: CGFloat, _ v: CGFloat) -> CGPoint {
            // it is tied to the pole: the wave grows with the distance
            CGPoint(x: x + u * cloth.width, y: y - h + 2 + v * cloth.height + (sin(u * 5.2 - phase) + sin(phase) * (1 - u)) * cloth.height * 0.13)
        }
        for i in 0..<5 { for j in 0..<3 {
            let a = CGFloat(i) / 5, m = (CGFloat(i) + 0.5) / 5, b = CGFloat(i + 1) / 5, top = CGFloat(j) / 3, low = CGFloat(j + 1) / 3
            let c = (i + j) % 2 == 0 ? Comic.red : Comic.cream
            ink(.polygon([f(a, top), f(m, top), f(b, top), f(b, low), f(m, low), f(a, low)]), c, 0.4, c)
        } }
        let steps = (0...15).map { CGFloat($0) / 15 }
        ink(.polygon(steps.map { f($0, 0) } + steps.reversed().map { f($0, 1) }), nil, line)
        let pole = CGPath.drawing("M\(x),\(y) V\(y - h)")
        ink(pole, nil, line * 2.6); ink(pole, nil, line * 0.9, Comic.pole)
    }

    /// The pointed bubble, for a shout only.
    func shout(_ text: String, dots halftone: Bool) {
        let cx: CGFloat = 128, cy: CGFloat = 386
        cloud(CGPoint(x: cx, y: cy), CGSize(width: 89, height: 31), tip: CGPoint(x: 124, y: 438), dots: halftone)
        placed(cx, cy + 10, turn: -4, scale: min(1, 150 / ComicType.width(text, 27))) { letters(text, 0, 0, 27, Comic.redLow, anchor: .middle) }
    }
}

/// The button's plate (T-041 M4), in the Designer's measures: `width` is the whole box, the hard shadow is `shadow` more below.
struct ButtonPlate: Equatable {
    enum Look { case red, redDown, paper, paperDown, off }
    let title: String
    var height: CGFloat = 58
    /// Very large text: straighter, plain, SF Rounded as written.
    var large = false
    /// Increase Contrast: one red, no dots.
    var flat = false

    static let shadow: CGFloat = 6

    struct Fit { let lines: [String], size, height: CGFloat }
    /// One line down to 20, then two and a taller plate; past that it only gets smaller: never cut.
    func fit(_ width: CGFloat) -> Fit {
        let text = large ? title : title.uppercased(), room = max(1, width - 48)
        let full: CGFloat = large ? 28 : height < 58 ? 24 : 27, least: CGFloat = large ? 28 : 20
        let one = min(full, full * room / max(1, ComicType.width(text, full, rounded: large)))
        if one >= least { return Fit(lines: [text], size: one, height: large ? max(78, height) : height) }
        let lines = halves(text)
        let widest = lines.map { ComicType.width($0, least, rounded: large) }.max() ?? 1
        return Fit(lines: lines, size: min(least, least * room / max(1, widest)), height: large ? 94 : 72)
    }

    /// The most even break among the ones the language allows.
    private func halves(_ text: String) -> [String] {
        let all = text as NSString
        let words = CFStringTokenizerCreate(nil, all, CFRange(location: 0, length: all.length), kCFStringTokenizerUnitLineBreak, CFLocaleCopyCurrent())
        var best = [text], width = CGFloat.infinity
        while CFStringTokenizerAdvanceToNextToken(words) != [] {
            let cut = CFStringTokenizerGetCurrentTokenRange(words).location
            guard cut > 0 else { continue }
            let pair = [all.substring(to: cut), all.substring(from: cut)].map { $0.trimmingCharacters(in: .whitespaces) }
            let w = pair.map { ComicType.width($0, 20, rounded: large) }.max() ?? 0
            if w < width { (best, width) = (pair, w) }
        }
        return best
    }

    private func shape(_ w: CGFloat, _ h: CGFloat) -> CGPath {
        .polygon(large ? [CGPoint(x: 3, y: 3), CGPoint(x: w, y: 0), CGPoint(x: w - 8, y: h - 2), CGPoint(x: -1, y: h)]
                       : [CGPoint(x: 5, y: 6), CGPoint(x: w + 2, y: 0), CGPoint(x: w - 11, y: h - 3), CGPoint(x: -4, y: h + 1)])
    }

    /// What stays still under the plate: ink blots and hard shadow.
    func base(_ cg: CGContext, width w: CGFloat) {
        let h = fit(w).height
        if !large {
            cg.ink(.blot(8, h - 6, 17, seed: 57), Comic.ink)
            cg.ink(.blot(w - 9, 8, 18, seed: 58), Comic.ink)
        }
        cg.placed(0, Self.shadow) { cg.ink(shape(w, h), Comic.ink, 3) }
    }

    func face(_ cg: CGContext, width w: CGFloat, _ look: Look) {
        let fit = fit(w), h = fit.height, plate = shape(w, h), red = look == .red || look == .redDown
        switch look {
        case .red: if flat || large { cg.ink(plate, Comic.redLow) } else { cg.gradient(plate, Comic.buttonTop, Comic.buttonLow) }
        case .redDown: cg.ink(plate, Comic.buttonDown)
        case .paper: cg.ink(plate, Comic.paper)
        case .paperDown: cg.ink(plate, Comic.paperBack)
        case .off: cg.ink(plate, Comic.buttonOff)
        }
        if red, !flat, !large { cg.dots(plate, Comic.buttonDots, top: 0, height: h + 4, strength: 0.4) }
        cg.ink(plate, nil, red ? 3.2 : 3)
        if red, !large { cg.ink(.polyline([CGPoint(x: 12, y: 8.5), CGPoint(x: w * 0.34, y: 6)]), nil, 2.4, Comic.white.opacity(0.55)) }
        let step: CGFloat = large ? 33 : 25, first = h / 2 + fit.size * (large ? 0.36 : 0.4) - step * CGFloat(fit.lines.count - 1) / 2
        for (i, line) in fit.lines.enumerated() {
            cg.letters(line, w / 2, first + step * CGFloat(i), fit.size, red ? Comic.white : look == .off ? Comic.buttonOffText : Comic.ink,
                       edge: red && !large ? 6.5 : 0, anchor: .middle, rounded: large)
        }
    }
}

// MARK: celebrations (T-041 M4-2), in the Designer's measures

/// The title of a celebration: one or two lines, gold then white, slanted together around the first baseline.
struct PartyTitle: Equatable {
    let lines: [String]
    var y: CGFloat = 166
    var size: CGFloat = 74
    /// Increase Contrast: no dots.
    var halftone = true

    static func goal(halftone: Bool) -> PartyTitle { PartyTitle(["Bandierina", "presa!"], y: 166, halftone: halftone) }
    init(_ lines: [String], y: CGFloat, size: CGFloat = 74, halftone: Bool) {
        self.lines = lines.map { $0.uppercased() }
        self.y = lines.count > 1 ? y : 205
        self.size = size
        self.halftone = halftone
    }

    /// Where a line stands, from the first baseline.
    func place(_ i: Int) -> (x: CGFloat, drop: CGFloat, size: CGFloat, width: CGFloat) {
        let c = min(size, size * 350 / max(1, ComicType.width(lines[i], size))), w = ComicType.width(lines[i], c)
        return ((393 - w) / 2 - 4 + (lines.count > 1 ? CGFloat(i) * 10 - 5 : 0), CGFloat(i) * size * 1.06, c, w)
    }
    /// The middle of a line, for its fall.
    func middle(_ i: Int) -> CGPoint { CGPoint(x: 196, y: y + place(i).drop - size * 0.4) }

    func draw(_ i: Int, _ cg: CGContext) {
        let p = place(i)
        cg.placed(196, y, turn: -4, slant: -5) {
            cg.letters(lines[i], p.x - 196 + 3, p.drop + 6, p.size, Comic.ink, edge: 15)
            let path = cg.letters(lines[i], p.x - 196, p.drop, p.size, edge: 13)
            if i == 0 { cg.gradient(path, Comic.goldTop, Comic.goldLow) }
            guard halftone else { return }
            if i == 0 { cg.dots(path, Comic.goldDots, top: p.drop - size * 0.95, height: size, strength: 0.42) }
            else { cg.dots(path, Comic.numberDots, top: p.drop - size * 0.94, height: size * 1.06) }
        }
    }

    /// The red plate with the days in a row, under the last line.
    func plate(_ text: String, _ cg: CGContext) {
        let t = text.uppercased(), c = min(21, 21 * 316 / max(1, ComicType.width(t, 21))), w = ComicType.width(t, c) + 34
        let path = CGPath.polygon([CGPoint(x: 0, y: 2), CGPoint(x: w, y: 0), CGPoint(x: w - 6, y: 35), CGPoint(x: -5, y: 37)])
        cg.placed(196, y, turn: -4, slant: -5) {
            cg.placed((393 - w) / 2 - 196, place(lines.count - 1).drop + 21) {
                cg.placed(3, 4) { cg.ink(path, Comic.ink, 2.6) }
                cg.ink(path, Comic.redLow, 2.8)
                cg.letters(t, w / 2 - 2, 26.5, c, anchor: .middle)
            }
        }
    }

    /// Her shout on the way to the title: `q` 0, the red word in the cloud with its baseline `down` lower than the title's.
    func fly(_ shout: String, _ q: CGFloat, down: CGFloat, _ cg: CGContext) {
        let p = place(0), text = q < 0.5 ? shout.uppercased() : lines[0], size = 32 + (p.size - 32) * q
        let end = p.x + p.width / 2
        cg.placed(150 + (end - 150) * q, y + down * (1 - q), turn: -4, slant: -5 * q) {
            if q > 0 { cg.letters(text, 3 * q, 6 * q, size, Comic.ink, edge: 15 * q, anchor: .middle) }
            let path = cg.letters(text, 0, 0, size, Comic.redLow, edge: 13 * q, anchor: .middle)
            guard q > 0 else { return }
            cg.saveGState()
            cg.setAlpha(min(1, q * 2))
            cg.gradient(path, Comic.goldTop, Comic.goldLow)
            cg.restoreGState()
        }
    }
}

extension CGContext {
    fileprivate func cloud(_ c: CGPoint, _ size: CGSize, tip: CGPoint, dots halftone: Bool) {
        var random = SeededRandom(seed: 5)
        let n = 26
        var points = (0..<n).map { i in
            let a = CGFloat(i) * 2 * .pi / CGFloat(n) + 0.06, r: CGFloat = i % 2 == 1 ? 1 : 1.24 + 0.16 * .random(in: 0...1, using: &random)
            return CGPoint(x: c.x + size.width * r * cos(a), y: c.y + size.height * r * sin(a))
        }
        if let near = stride(from: 0, to: n, by: 2).min(by: { hypot(points[$0].x - tip.x, points[$0].y - tip.y) < hypot(points[$1].x - tip.x, points[$1].y - tip.y) }) { points[near] = tip }
        let path = CGPath.polygon(points)
        placed(3, 5) { ink(path, Comic.ink, 3) }
        ink(path, Comic.paper)
        if halftone { dots(path, Comic.bubbleDots, top: c.y - 52, height: 90, step: 5, strength: 0.35, more: 24) }
        ink(path, nil, 3)
    }

    /// The cloud of the shout beside her head, without the word: it flies away.
    func shoutCloud(dots halftone: Bool) {
        cloud(CGPoint(x: 150, y: 372), CGSize(width: 100, height: 35), tip: CGPoint(x: 176, y: 432), dots: halftone)
    }

    /// The big Jolly card, 96 × 136 from its corner; `bow` alone is the ribbon of the gift, over it.
    func bigJolly() {
        func rounded(_ r: CGRect, _ radius: CGFloat) -> CGPath { CGPath(roundedRect: r, cornerWidth: radius, cornerHeight: radius, transform: nil) }
        let card = rounded(CGRect(x: 0, y: 0, width: 96, height: 136), 13)
        placed(4, 6) { ink(card, Comic.ink) }
        gradient(card, Comic.buttonTop, Comic.buttonLow)
        ink(card, nil, 5)
        ink(rounded(CGRect(x: 9, y: 9, width: 78, height: 118), 7), nil, 2.6, Comic.white.opacity(0.75))
        ink(.star(48, 70, 34), Comic.yellow, 5)
        ink(.polyline([CGPoint(x: 36, y: 57), CGPoint(x: 45, y: 54)]), nil, 4, Comic.white.opacity(0.85))
    }
    func bow() {
        ink(.polyline([CGPoint(x: 0, y: 28), CGPoint(x: 96, y: 28)]), nil, 18)
        ink(.polyline([CGPoint(x: 1, y: 28), CGPoint(x: 95, y: 28)]), nil, 12, Comic.white)
        for v in [CGFloat(-1), 1] {
            let loop = CGMutablePath()
            loop.move(to: CGPoint(x: 48, y: 28))
            loop.addCurve(to: CGPoint(x: 48 + v * 44, y: 16), control1: CGPoint(x: 48 + v * 18, y: -14), control2: CGPoint(x: 48 + v * 54, y: -10))
            loop.addCurve(to: CGPoint(x: 48, y: 28), control1: CGPoint(x: 48 + v * 40, y: 34), control2: CGPoint(x: 48 + v * 20, y: 32))
            loop.closeSubpath()
            ink(loop, Comic.white, 4.4)
        }
        ink(CGPath(ellipseIn: CGRect(x: 39, y: 17, width: 18, height: 18), transform: nil), Comic.white, 4.4)
    }
}
