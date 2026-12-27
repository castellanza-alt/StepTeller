import StepTellerCore
import SwiftUI

// The drawings of the Home (T-042 §5), ported from the Designer's `fumetto.py`: measures in points of a 393 × 852 screen.

extension CGContext {
    // The signs of the Home (T-056, Home B): the days in a row and the Jolly days, a flame and a card with their numbers, no words; grey at
    // zero. `x` of the card comes from the caller. `large`: very large text, straight and larger.

    func daysSign(_ days: String, lit: Bool, large: Bool) {
        flameSign(lit: lit, large: large)
        letters(days, large ? 54.5 : 46.5, large ? 47.5 : 43.5, large ? 44 : 38, Comic.ink, edge: large ? 8.5 : 8)
        letters(days, large ? 52 : 44, large ? 44 : 40, large ? 44 : 38, edge: large ? 8 : 7.5)
    }
    /// Without its number, as the introduction shows it.
    func flameSign(lit: Bool, large: Bool = false) {
        placed(0, 0, scale: large ? 1.15 : 1) {
            placed(large ? 2 / 1.15 : 2.2, large ? 3 / 1.15 : 3.2) { ink(Self.flame, Comic.ink, 2.6) }
            if lit { gradient(Self.flame, Comic.buttonTop, Comic.flameLow) } else { ink(Self.flame, Comic.grey) }
            ink(Self.flame, nil, 2.6)
            ink(Self.flameHeart, lit ? Comic.yellow : Comic.greyStar)
        }
    }
    func jollySign(_ jolly: String, full: Bool, x: CGFloat, large: Bool) {
        cardSign(full: full, x: x, large: large)
        letters(jolly, x + (large ? 37.5 : 33), large ? 45 : 42.5, large ? 36 : 29, Comic.ink, edge: large ? 8 : 7)
        letters(jolly, x + (large ? 35.5 : 31), large ? 42 : 39.5, large ? 36 : 29, edge: large ? 7.5 : 6.5)
    }
    /// Without its number; without the star, its back.
    func cardSign(full: Bool, star: Bool = true, x: CGFloat = 0, large: Bool = false) {
        placed(x, large ? 9 : 7, turn: large ? 0 : 6, scale: large ? 1.15 : 1) {
            placed(large ? 2 / 1.15 : 2.5, large ? 3 / 1.15 : 3.5) { ink(Self.card, Comic.ink, 2.6) }
            jollyCard(full: full, star: star)
        }
    }
    /// In a box of 40 × 48, its foot at (20, 47).
    private static let flame = CGPath.drawing("M21,1 Q21.72,5.36 25.11,8.89 Q28.50,12.42 31.89,16.78 Q35.28,21.14 36.00,28.00 Q36.45,33.55 34.52,37.81 "
        + "Q32.58,42.08 28.81,44.52 Q25.05,46.95 20.00,47.00 Q14.95,46.95 11.19,44.69 Q7.42,42.42 5.48,38.48 Q3.55,34.55 4.00,29.50 "
        + "Q4.31,26.31 5.44,23.91 Q6.58,21.50 7.89,19.09 Q9.19,16.69 10.00,13.50 Q11.24,14.50 12.09,15.52 Q12.93,16.54 13.44,17.65 "
        + "Q13.96,18.75 14.20,20.00 Q15.87,17.75 17.32,14.85 Q18.77,11.96 19.75,8.48 Q20.73,5.00 21.00,1.00 Z")
    private static let flameHeart = CGPath.drawing("M20.5,21.5 Q21.12,24.18 23.02,26.28 Q24.92,28.38 26.65,30.72 Q28.38,33.07 28.50,36.50 Q28.48,39.01 27.41,40.80 "
        + "Q26.33,42.58 24.43,43.54 Q22.52,44.49 20.00,44.50 Q17.48,44.49 15.57,43.56 Q13.67,42.62 12.59,40.94 "
        + "Q11.52,39.26 11.50,37.00 Q11.55,35.03 12.31,33.55 Q13.08,32.07 14.02,30.72 Q14.95,29.37 15.50,27.80 "
        + "Q16.34,28.40 16.89,28.95 Q17.44,29.50 17.77,30.05 Q18.11,30.60 18.30,31.20 Q18.95,29.95 19.40,28.46 "
        + "Q19.86,26.98 20.13,25.24 Q20.40,23.50 20.50,21.50 Z")
    private static let card = CGPath(roundedRect: CGRect(x: 0, y: 0, width: 24, height: 34), cornerWidth: 4, cornerHeight: 4, transform: nil)

    private func jollyCard(full: Bool, star: Bool = true) {
        ink(Self.card, full ? Comic.red : Comic.greyCard, 2.6)
        ink(CGPath(roundedRect: CGRect(x: 3, y: 3, width: 18, height: 28), cornerWidth: 2, cornerHeight: 2, transform: nil), nil, 1, Comic.white.opacity(0.6))
        if star { ink(.star(12, 17, 7.6), full ? Comic.yellow : Comic.greyStar, 1.8) }
    }

    enum RoundSign { case bars, sliders, back }
    func roundButton(_ sign: RoundSign, down: Bool) {
        let circle = CGPath(ellipseIn: CGRect(x: -22, y: -22, width: 44, height: 44), transform: nil)
        ink(.blot(0, 1, 24, seed: sign == .sliders ? 14 : 11), Comic.ink)
        placed(2, 3.5) { ink(circle, Comic.ink) }
        placed(down ? 1 : 0, down ? 2 : 0) {
            ink(circle, Comic.white, 3)
            switch sign {
            case .bars:
                for (x, y, h) in [(-10, 1, 8), (-4, -6, 15), (2, -11, 20), (8, -3, 12)] as [(CGFloat, CGFloat, CGFloat)] {
                    ink(CGPath(roundedRect: CGRect(x: x, y: y, width: 4.6, height: h), cornerWidth: 1, cornerHeight: 1, transform: nil), Comic.ink)
                }
            case .back: ink(.drawing("M4,-8 L-4,0 L4,8"), nil, 3.8)
            case .sliders:
                ink(.drawing("M-11,-8 H11 M-11,0 H11 M-11,8 H11"), nil, 2.4)
                for (x, y) in [(5, -8), (-5, 0), (2, 8)] as [(CGFloat, CGFloat)] {
                    ink(CGPath(ellipseIn: CGRect(x: x - 3, y: y - 3, width: 6, height: 6), transform: nil), Comic.white, 2.4)
                }
            }
        }
    }

    /// The day's number with «PASSI» beside it and the goal's ribbon below. 80 until it is 200 wide, then smaller: the ribbon
    /// never reaches the flag.
    func number(_ steps: String, _ word: String, goal: String, filled: CGFloat, dots halftone: Bool, ribbonScale: CGFloat) {
        let p = NumberPlaces(steps, goal: goal, ribbonScale: ribbonScale), size = p.size, x = p.word
        let small = min(27, 27 * (393 - 22 - 16 - x) / max(1, ComicType.width(word, 27)))
        placed(22, 729, turn: -4, slant: -6) {
            letters(steps, 3, 5, size, Comic.ink, edge: 10, spacing: 1)
            let path = letters(steps, 0, 0, size, edge: 9, spacing: 1)
            if halftone { dots(path, Comic.numberDots, top: -80, height: 84) }
            letters(word, x + 2, -31, small, Comic.ink, edge: 7)
            letters(word, x, -34, small, edge: 6.5)
        }
        ribbon(goal, p.ribbon.x, p.ribbon.y, size: 14.5 * ribbonScale, turn: -4, most: p.most, filled: filled)
    }

    /// What is left to the goal, on a small piece of paper.
    func minutes(_ note: MinutesNote, red: Bool) {
        let box = CGRect(origin: .zero, size: note.size)
        func paper(_ r: CGFloat) -> CGPath { CGPath(roundedRect: box, cornerWidth: r, cornerHeight: r, transform: nil) }
        placed(note.corner.x, note.corner.y, turn: -4) {
            placed(2, 3) { ink(paper(3), Comic.ink) }
            ink(paper(3), red ? Comic.redLow : Comic.paper, 2.2)
            for line in note.lines { letters(line.text, box.midX, line.y, line.size, red ? Comic.white : Comic.ink, anchor: .middle) }
        }
    }

    /// Very large text: the number alone keeps the brand's letters.
    func largeNumber(_ steps: String, _ word: String) {
        let size = min(76, 76 * 215 / max(1, ComicType.width(steps, 76))), x = 34 + ComicType.width(steps, size)
        letters(steps, 20, 619, size, edge: 9)
        letters(word, x, 617, min(30, 30 * (377 - x) / max(1, ComicType.width(word, 30, rounded: true))), edge: 7, rounded: true)
    }

    /// The meadow of the Home, under the hours (T-068): a soft light from above, two hills, rays at the sides. Its edge as in `meadow`.
    func field(_ light: SloLight, top: CGFloat?, dots halftone: Bool, bottom: CGFloat) {
        let c = Comic.field(light), left = top ?? 669, right = top ?? 641
        let ground = CGPath.polygon([CGPoint(x: -5, y: left + 4), CGPoint(x: 398, y: right + 4), CGPoint(x: 398, y: bottom), CGPoint(x: -5, y: bottom)])
        saveGState()
        addPath(ground); clip()
        let stops: [Gradient.Stop] = [.init(color: c.top, location: 0), .init(color: c.middle, location: 0.45), .init(color: c.low, location: 1)]
        let high: CGFloat = min(left, 650)
        gradient(stops, from: top == nil ? 650 : high, to: 854)
        ink(.drawing("M-5,692 Q90,668 190,700 Q290,732 398,722 V752 Q300,722 200,744 Q100,766 -5,742 Z"), c.hillHigh)
        ink(.drawing("M120,746 Q230,742 300,722 Q370,702 398,706 V738 Q300,752 230,752 Q160,752 120,746 Z"), c.hillLow)
        if halftone {
            let all = CGMutablePath()
            let rows = Int((bottom - right) / 3)
            for row in 0..<rows {
                let first: CGFloat = CGFloat(row % 2) * 3, y: CGFloat = right + CGFloat(row) * 3 - 0.75
                for x: CGFloat in stride(from: first, to: 396, by: 6) { all.addEllipse(in: CGRect(x: x - 0.75, y: y, width: 1.5, height: 1.5)) }
            }
            ink(all, c.dots)
            var random = SeededRandom(seed: 4)
            let rays = CGMutablePath()
            for side in [CGFloat(0), 1] {
                for i in 0..<17 {
                    let off = CGFloat.random(in: -2...2, using: &random), long = CGFloat.random(in: 26...62, using: &random), half = CGFloat.random(in: 1.6...3.8, using: &random)
                    let y: CGFloat = 664 + CGFloat(i) * 7.2 + off
                    let lean: CGFloat = (712 - y) * 0.3, tip: CGFloat = y + lean - 12 * side, foot: CGFloat = y - 16 * side
                    // the last on the left is short and steep: it crossed the one above, and the two made a wedge
                    if side == 0, i == 16 { continue }
                    let edge: CGFloat = side == 0 ? -2 : 395, end: CGFloat = side == 0 ? long : 393 - long
                    let ray: [CGPoint] = [CGPoint(x: edge, y: foot - half), CGPoint(x: end, y: tip), CGPoint(x: edge, y: foot + half)]
                    rays.addPath(.polygon(ray))
                }
            }
            ink(rays, c.rays)
        }
        restoreGState()
        slantedEdge(left, right)
    }
    private func slantedEdge(_ left: CGFloat, _ right: CGFloat) {
        let edge = CGPath.polygon([CGPoint(x: -10, y: left), CGPoint(x: 403, y: right)])
        ink(edge, nil, 13)
        ink(edge, nil, 7, Comic.white)
    }

    /// The meadow under the road, with its white edge: slanted, or straight and higher (`top`).
    func meadow(_ light: SloLight, top: CGFloat?, dots halftone: Bool, bottom: CGFloat) {
        let c = Comic.meadow(light), left = top ?? 669, right = top ?? 641
        ink(.polygon([CGPoint(x: -5, y: left + 4), CGPoint(x: 398, y: right + 4), CGPoint(x: 398, y: bottom), CGPoint(x: -5, y: bottom)]), c.near)
        let hill = CGPath.drawing("M-5,756 Q48,727 100,734 Q145,739 190,746 Q262,755 325,722 Q362,709 398,716 V\(bottom) H-5 Z")
        ink(hill, c.far)
        if halftone { dots(hill, c.dots, top: 716, height: 130, step: 6, strength: 0.3, more: max(100, bottom - 846)) }
        for (x, y) in [(250, 694), (285, 710), (18, 746), (374, 684), (226, 724)] as [(CGFloat, CGFloat)] {
            let grass = CGPath.drawing("M\(x),\(y) L\(x - 3),\(y - 7) M\(x + 2),\(y) V\(y - 9) M\(x + 4),\(y) L\(x + 8),\(y - 7)")
            ink(grass, nil, 1.8, c.dots.opacity(0.75))
        }
        slantedEdge(left, right)
    }

    /// The pointed bubble, for a shout only.
    func shout(_ text: String, dots halftone: Bool) {
        let cx: CGFloat = 128, cy: CGFloat = 386
        cloud(CGPoint(x: cx, y: cy), CGSize(width: 89, height: 31), tip: CGPoint(x: 124, y: 438), dots: halftone)
        placed(cx, cy + 10, turn: -4, scale: min(1, 150 / ComicType.width(text, 27))) { letters(text, 0, 0, 27, Comic.redLow, anchor: .middle) }
    }
}

/// Where the parts of the day's number stand: 80 until it is 200 wide, then smaller.
struct NumberPlaces {
    let size: CGFloat
    /// «PASSI», from the number's corner; the ribbon, the room it has, where its tail ends.
    let word: CGFloat, ribbon: CGPoint, most: CGFloat, end: CGFloat
    init(_ steps: String, goal: String, ribbonScale: CGFloat) {
        let full: CGFloat = max(1, ComicType.width(steps, 80))
        size = min(80, 80 * 200 / full)
        word = ComicType.width(steps, size) + 14
        let down: CGFloat = (word + 40) * 0.07
        ribbon = CGPoint(x: 22 + word + 7, y: 729 - down - 24)
        most = 393 - 16 - ribbon.x
        let w: CGFloat = ComicType.width(goal, 14.5 * ribbonScale) + 24
        let shrunk: CGFloat = min(1, max(0.75, most / (w + 20)))
        end = ribbon.x + (w + 10) * shrunk
    }
}

/// The minutes to the goal on their piece of paper (T-068): beside the ribbon on two or three lines, the one with the number larger; where the
/// ribbon leaves no room, one line under it.
struct MinutesNote {
    struct Line { let text: String, size: CGFloat, y: CGFloat }
    private struct Piece { let text: String, size: CGFloat, width: CGFloat, numbered: Bool }
    let lines: [Line], size: CGSize, corner: CGPoint

    /// `after`: where the ribbon ends, with today's number and not with the one that is counting.
    init(_ text: String, after end: CGFloat, scale: CGFloat) {
        // what is seen, turned and with its shadow, ends 14 from the edge of the screen
        func right(_ height: CGFloat) -> CGFloat { 393 - 14 - 3.1 - height * 0.07 }
        // whole words, never after the hyphen of «38-minute», and not where the text itself says no
        let words = Set(ComicType.breaks(text, kCFStringTokenizerUnitWordBoundary)), marked = text as NSString
        var cuts: [Int] = []
        for cut in ComicType.breaks(text) where words.contains(cut) && marked.character(at: cut - 1) != 45 {
            let before: String = LineRule.spoken(marked.substring(to: cut))
            cuts.append((before as NSString).length)
        }
        let text = LineRule.spoken(text), all = text as NSString, places = ComicType.places(text)
        let plain: CGFloat = text.contains(where: { $0.isNumber }) ? 8.8 : 11.5
        func lines(_ at: [Int], _ scale: CGFloat) -> [Piece] {
            var out: [Piece] = [], from = 0
            for to in at + [all.length] {
                var a = from, b = to
                from = to
                while a < b, all.character(at: a) == 32 { a += 1 }
                while a < b, all.character(at: b - 1) == 32 { b -= 1 }
                let line: String = all.substring(with: NSRange(location: a, length: b - a)), numbered: Bool = line.contains(where: { $0.isNumber })
                let size: CGFloat = (numbered ? 12.8 : plain) * scale, long: CGFloat = places[b] - places[a]
                out.append(Piece(text: line, size: size, width: long * size / 10, numbered: numbered))
            }
            return out
        }
        var two: [[Int]] = [], three: [[Int]] = []
        for (i, cut) in cuts.enumerated() {
            two.append([cut])
            for next in cuts.dropFirst(i + 1) { three.append([cut, next]) }
        }
        // a little smaller before giving up the paper
        let tries: [(splits: [[Int]], scale: CGFloat)] = [(two, scale), (three, scale), (three, scale * 0.95), (three, scale * 0.9)]
        for (splits, scale) in tries where !splits.isEmpty {
            // with the number only its unit, then the narrowest
            var best: [Piece] = [], number: CGFloat = .infinity, widest: CGFloat = .infinity
            for split in splits {
                let pieces = lines(split, scale)
                let n: CGFloat = pieces.first(where: { $0.numbered })?.width ?? 0
                var w: CGFloat = 0
                for piece in pieces { w = max(w, piece.width) }
                if n < number || (n == number && w < widest) { best = pieces; number = n; widest = w }
            }
            var y: CGFloat = 1.5 * scale, placed: [Line] = []
            for line in best { y += line.size * 1.06; placed.append(Line(text: line.text, size: line.size, y: y)); y += 1.2 * scale }
            let box = CGSize(width: max(52, widest + 10), height: y + 3 * scale)
            let x: CGFloat = right(box.height) - box.width
            guard x - 1.1 >= end + 5 else { continue }
            self.lines = placed
            size = box
            // its middle where the approved drawing has it
            corner = CGPoint(x: x, y: 700 - box.height / 2)
            return
        }
        let full: CGFloat = 10.8, natural: CGFloat = max(1, ComicType.width(text, full)), one: CGFloat = min(full, full * 210 / natural)
        let wide: CGFloat = ComicType.width(text, one) + 14, h: CGFloat = one * 1.55
        self.lines = [Line(text: text, size: one, y: h * 0.77)]
        size = CGSize(width: wide, height: h)
        // under the slanted foot of the number
        let x: CGFloat = right(h) - wide, up: CGFloat = (x - 22) * 0.07
        corner = CGPoint(x: x, y: 742 - up)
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
        let full: CGFloat = large ? 28 : height < 50 ? 19 : height < 58 ? 24 : 27, least: CGFloat = large ? 28 : min(20, full * 0.8)
        let one = min(full, full * room / max(1, ComicType.width(text, full, rounded: large)))
        if one >= least { return Fit(lines: [text], size: one, height: large ? max(78, height) : height) }
        let lines = halves(text)
        let widest = lines.map { ComicType.width($0, least, rounded: large) }.max() ?? 1
        return Fit(lines: lines, size: min(least, least * room / max(1, widest)), height: large ? 94 : 72)
    }

    /// The most even break among the ones the language allows.
    private func halves(_ text: String) -> [String] {
        let all = text as NSString
        var best = [text], width = CGFloat.infinity
        for cut in ComicType.breaks(text) {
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
        if !large, height >= 50 {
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

// MARK: History and Settings (T-041 M4-3, M4-4)

extension CGContext {
    /// The gold plate with the page's name, its corner at (x, y): it gets smaller when wider than `most`.
    func pageTitle(_ title: String, _ x: CGFloat, _ y: CGFloat, most: CGFloat) {
        let text = title.uppercased(), w = ComicType.width(text, 27) + 34
        placed(x, y, turn: -3, slant: -5, scale: min(1, most / (w + 8))) {
            let plate = CGPath.polygon([CGPoint(x: 0, y: 3), CGPoint(x: w, y: 0), CGPoint(x: w - 5, y: 42), CGPoint(x: -5, y: 44)])
            ink(.blot(w - 4, 38, 15, seed: 6), Comic.ink)
            placed(3, 4.5) { ink(plate, Comic.ink, 2.6) }
            gradient(plate, Comic.goldTop, Comic.goldLow)
            dots(plate, Comic.goldDots, top: 0, height: 44, step: 4, strength: 0.42)
            ink(plate, nil, 2.8)
            letters(text, 16, 32.5, 27, edge: 6.5)
        }
    }

    /// The slanted edge under the head of Settings: the page begins there.
    func pageEdge(_ page: Color, width: CGFloat) {
        let e = width + 5, edge = CGPath.polyline([CGPoint(x: -5, y: 133), CGPoint(x: e, y: 119)])
        ink(.polygon([CGPoint(x: -5, y: 136), CGPoint(x: e, y: 122), CGPoint(x: e, y: 146), CGPoint(x: -5, y: 146)]), page)
        ink(edge, nil, 12)
        ink(edge, nil, 6.5, Comic.white)
    }

    /// The meadow of History, from its slanted edge down to the line that closes the head.
    func pageMeadow(_ light: SloLight, width: CGFloat) {
        let c = Comic.meadow(light), e = width + 5
        ink(.polygon([CGPoint(x: -5, y: 262), CGPoint(x: e, y: 240), CGPoint(x: e, y: 371.5), CGPoint(x: -5, y: 371.5)]), c.near)
        let hill = CGMutablePath()
        hill.move(to: CGPoint(x: -5, y: 300))
        hill.addCurve(to: CGPoint(x: 230, y: 284), control1: CGPoint(x: 80, y: 274), control2: CGPoint(x: 150, y: 296))
        hill.addCurve(to: CGPoint(x: e, y: 276), control1: CGPoint(x: 300, y: 274), control2: CGPoint(x: 340, y: 286))
        hill.addLine(to: CGPoint(x: e, y: 371.5))
        hill.addLine(to: CGPoint(x: -5, y: 371.5))
        hill.closeSubpath()
        ink(hill, c.far)
        let edge = CGPath.polyline([CGPoint(x: -5, y: 258), CGPoint(x: e, y: 236)])
        ink(edge, nil, 13)
        ink(edge, nil, 7, Comic.white)
        ink(.polyline([CGPoint(x: -5, y: 370), CGPoint(x: e, y: 370)]), nil, 3)
    }

    /// The road of the days between two points: cream, then red with the footprints where something is known.
    func daysRoad(_ light: SloLight, over range: ClosedRange<CGFloat>, red: ClosedRange<CGFloat>, y: (CGFloat) -> CGFloat) {
        func line(_ a: CGFloat, _ b: CGFloat) -> CGPath {
            .polyline((stride(from: a, to: b, by: 3) + [b]).map { CGPoint(x: $0, y: y($0)) })
        }
        let all = line(range.lowerBound, range.upperBound)
        if light == .night { ink(all, nil, 26, Comic.thread) }
        ink(all, nil, 22)
        ink(all, nil, 17, Comic.meadow(light).road)
        let from = max(range.lowerBound, red.lowerBound), to = min(range.upperBound, red.upperBound)
        guard from < to else { return }
        saveGState()
        setLineCap(.butt)
        addPath(line(from, to))
        setStrokeColor(UIColor(Comic.red).cgColor)
        setLineWidth(17)
        strokePath()
        restoreGState()
        // the same print at the same place in every piece of the road
        var n = Int((from / 8.5).rounded(.up))
        while true {
            let x = CGFloat(n) * 8.5 + 4
            guard x < to else { break }
            if x > red.lowerBound + 6, x < red.upperBound - 16 {
                placed(x, y(x), turn: atan2(y(x + 3) - y(x - 3), 6) * 180 / .pi) {
                    footprint(n % 2 == 0 ? 3.4 : -3.4)
                }
            }
            n += 1
        }
    }

    /// Slo's little head in its circle, for today.
    func todayHead(_ y: CGFloat) {
        func circle(_ x: CGFloat, _ y: CGFloat) -> CGPath { CGPath(ellipseIn: CGRect(x: x - 20, y: y - 20, width: 40, height: 40), transform: nil) }
        ink(circle(1.5, y - 5), Comic.ink)
        ink(circle(0, y - 8), Comic.white, 3)
        UIGraphicsPushContext(self)
        UIImage(named: "testina")?.draw(in: CGRect(x: -18.8, y: y - 27, width: 37, height: 37))
        UIGraphicsPopContext()
    }

    /// The pennant of a day, its foot at (x, y): red with the star, or white and limp.
    func dayPennant(_ x: CGFloat, _ y: CGFloat, taken: Bool) {
        let pole = CGPath.polyline([CGPoint(x: x, y: y), CGPoint(x: x, y: y - 40)])
        ink(pole, nil, 6)
        ink(pole, nil, 2.2, Comic.pole)
        if taken {
            ink(.polygon([(1, -40), (27, -35), (20, -27), (27, -18), (1, -18)].map { CGPoint(x: x + $0.0, y: y + $0.1) }), Comic.red, 2.6)
            ink(.star(x + 10, y - 28.5, 5.6), Comic.yellow, 1.4)
        } else {
            ink(.polygon([(1, -34), (14, -30), (18, -14), (1, -17)].map { CGPoint(x: x + $0.0, y: y + $0.1) }), Comic.limp, 2.6)
        }
    }

    /// The red card with the star, its corner at (0, 0).
    func smallJolly(_ size: CGSize, star r: CGFloat, inset: CGFloat) {
        ink(CGPath(roundedRect: CGRect(origin: .zero, size: size), cornerWidth: 5, cornerHeight: 5, transform: nil), Comic.red, 3)
        ink(CGPath(roundedRect: CGRect(x: inset, y: inset, width: size.width - 2 * inset, height: size.height - 2 * inset), cornerWidth: 2.5, cornerHeight: 2.5, transform: nil),
            nil, 1, Comic.white.opacity(0.65))
        ink(.star(size.width / 2, size.height / 2 + 0.5, r), Comic.yellow, 2)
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

    /// The two lines are in the text itself; a language may use one.
    init(_ text: String, y: CGFloat, size: CGFloat = 74, halftone: Bool) {
        let lines = text.split(separator: "\n")
        self.lines = lines.prefix(2).map { $0.uppercased() }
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
