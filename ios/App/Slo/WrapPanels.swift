import StepTellerCore
import SwiftUI

// The five panels of «Il tuo 2026» and its plate in the Home (T-086), as the Designer drew them: points of a 393-wide screen, times `u`.

/// What a panel shows, already in words.
struct WrapPanel {
    static let folder = "Strada/"
    typealias Kind = YearRecap.Panel
    let kind: Kind
    /// Behind the number, to count up to it.
    var steps = 0
    /// The big number, and the word beside it.
    var number = "", word = ""
    /// On the paper; on the cover the title, in two lines.
    var text = ""
    /// Slo's.
    var said: [String] = []
    /// Of the month: January to December, and their letters.
    var months: [Int] = [], best: Int?, letters: [String] = []
    /// Of the longest day: its month and its number.
    var leaf = ("", "")
}

/// Where things are in a panel.
struct WrapLayout {
    let u, height, top: CGFloat
    /// An iPhone with the Home button.
    let short: Bool
    let kind: WrapPanel.Kind
    init(_ kind: WrapPanel.Kind, size: CGSize, safeTop: CGFloat) {
        self.kind = kind
        u = size.width / 393; height = size.height / u; short = safeTop < 30; top = max(safeTop, 14) / u
    }
    /// The baseline of the number, the top of the paper, Slo's feet and her size (1: 280 points).
    var number: CGFloat { top + (short ? 134 : kind == .cover ? 158 : 186) }
    var paper: CGFloat { number + (short ? 28 : 38) }
    var feet: CGFloat { height - (short ? 40 : 74) }
    /// The months need room over her; in the second she jumps.
    var slo: CGFloat { kind == .month ? (short ? 0.94 : 1.2) : short ? 1 : kind == .cover ? 1.34 : 1.48 }
    var head: CGFloat { feet - (kind == .total ? 206 : 172) * slo }
    /// The ground's white edge, at the two sides.
    /// The middle of the button that closes.
    var close: CGFloat { top + (short ? 23 : 21) }
    var left: CGFloat { feet - 20 }
    var right: CGFloat { feet - 48 }
}

extension WrapPanel.Kind {
    /// The ground of the panel, from above, its dots and its rays.
    var look: Comic.Wrap {
        switch self { case .cover, .goal: Comic.wrapNight; case .total: Comic.wrapViolet; case .month: Comic.wrapBlue; case .day: Comic.wrapPink }
    }
    var pose: WorldArt.Pose { switch self { case .cover: .waving; case .total: .cheering; case .month: .happy; case .day: .walking; case .goal: .cheering } }
    var file: String { "fuochi/slo-\(rawValue + 1).webp" }
}

struct WrapPanelView: View {
    let panel: WrapPanel
    let at, count: Int
    let size: CGSize, safeTop: CGFloat
    /// While the number counts up; nil: it is there at once.
    var counted: ClosedRange<Date>?
    @Environment(\.dynamicTypeSize) private var typeSize

    var body: some View {
        let l = WrapLayout(panel.kind, size: size, safeTop: safeTop), u = l.u, kind = panel.kind
        ZStack(alignment: .topLeading) {
            ComicCanvas(area: CGRect(x: 0, y: 0, width: 393, height: l.height), u: u) { $0.wrapSky(kind, l) }
            if kind == .cover || kind == .goal { fires(l) }
            ComicCanvas(area: CGRect(x: 0, y: 0, width: 393, height: l.height), u: u) { [panel] cg in
                cg.wrapGround(kind, l)
                if kind == .cover { cg.wrapTitle(panel.text, l) }
                if kind == .month { cg.wrapMonths(panel.months, best: panel.best, panel.letters, l) }
                cg.wrapProp(panel, l)
            }
            if kind != .cover { number(l) }
            slo(l)
            if typeSize <= .xLarge {
                if hasPaper { paper(l).offset(y: l.paper * u) }
                bubbles(l).frame(height: (l.head - 14) * u, alignment: .bottomLeading)
            } else {
                largeWords(l)
            }
            ComicCanvas(area: CGRect(x: 0, y: 0, width: 393, height: l.height), u: u) { [at, count] in $0.wrapSigns(at, of: count, l) }
        }
        .frame(width: size.width, height: size.height, alignment: .topLeading)
        .clipped()
        .environment(\.slo, .day)          // the papers of the day in every panel
    }

    private func number(_ l: WrapLayout) -> some View {
        let area = CGRect(x: 0, y: l.number - 130, width: 393, height: 180)
        return TimelineView(.animation(paused: counted == nil)) { [panel, counted] context in
            let share = counted.map { min(1, max(0, context.date.timeIntervalSince($0.lowerBound) / $0.upperBound.timeIntervalSince($0.lowerBound))) } ?? 1
            // fast, then slower and slower
            let text = share < 1 ? LocalFormat.integer(Int(Double(panel.steps) * (1 - pow(1 - share, 3)))) : panel.number
            ComicCanvas(area: area, u: l.u) { $0.wrapNumber(text, of: panel.number, panel.word, l) }
        }
        .allowsHitTesting(false)
    }

    private func fires(_ l: WrapLayout) -> some View {
        let u = l.u, cover = panel.kind == .cover
        // name, middle, width
        let all: [(String, CGFloat, CGFloat, CGFloat)] = cover
            ? [("fermo-1", 62, l.number + (l.short ? 128 : 172), 146), ("fermo-2", 314, l.number + (l.short ? 150 : 196), l.short ? 176 : 190), ("fermo-3", 192, l.number + (l.short ? 132 : 178), 80)]
            : [("fermo-1", 336, l.number - (l.short ? 18 : 34), l.short ? 92 : 112), ("fermo-2", 60, l.number - (l.short ? 26 : 44), l.short ? 116 : 138)]
        return ForEach(all, id: \.0) { f in
            if let image = WorldArt.image("fuochi/\(f.0).webp", in: WrapPanel.folder) {
                Image(uiImage: image).resizable().scaledToFit().frame(width: f.3 * u).position(x: f.1 * u, y: f.2 * u)
            }
        }
    }

    private var hasPaper: Bool { panel.kind != .cover && !panel.text.isEmpty }

    /// Very large text: the largest letters with which the paper and what Slo says are whole, and cover neither her nor the months.
    @ViewBuilder private func largeWords(_ l: WrapLayout) -> some View {
        let end = l.head - 14
        if panel.kind == .month {
            fitted(l, l.paper, l.paper + (l.short ? 58 : 64), .top) { paper(l, whole: $0) }
            fitted(l, l.paper + (l.short ? 198 : 228), end) { _ in bubbles(l) }
        } else if hasPaper {
            fitted(l, l.paper, end) { whole in
                VStack(alignment: .leading, spacing: 0) { paper(l, whole: whole); Spacer(minLength: 12 * l.u); bubbles(l) }
            }
        } else {
            fitted(l, l.number + (panel.kind == .cover ? 20 : 40), end) { _ in bubbles(l) }
        }
    }

    /// Between two heights of the panel. `words` gets false for the usual letters, the last resort.
    private func fitted(_ l: WrapLayout, _ from: CGFloat, _ to: CGFloat, _ side: VerticalAlignment = .bottom, @ViewBuilder _ words: @escaping (Bool) -> some View) -> some View {
        let sizes = [DynamicTypeSize.accessibility2, .accessibility1, .xxxLarge, .xxLarge].filter { $0 <= typeSize }
        return ViewThatFits(in: .vertical) {
            ForEach(sizes, id: \.self) { words(true).dynamicTypeSize($0) }
            words(false).dynamicTypeSize(.xLarge)
        }
        .frame(width: 393 * l.u, height: max(1, to - from) * l.u, alignment: Alignment(horizontal: .leading, vertical: side))
        .offset(y: from * l.u)
    }

    private func paper(_ l: WrapLayout, whole: Bool = false) -> some View {
        let u = l.u
        return Text(panel.text).slo(l.short ? 18 : 20, .heavy).foregroundStyle(Comic.ink)
            .multilineTextAlignment(.center).lineLimit(whole ? nil : 2).minimumScaleFactor(0.75)
            .fixedSize(horizontal: false, vertical: whole)
            .padding(EdgeInsets(top: 9 * u, leading: 15 * u, bottom: 11 * u, trailing: 15 * u))
            .background {
                let shape = RoundedRectangle(cornerRadius: 4 * u)
                ZStack { shape.fill(Comic.ink).offset(x: 1.5 * u, y: 4 * u); shape.fill(Comic.paper).strokeBorder(Comic.ink, lineWidth: 2.6 * u) }
            }
            .frame(maxWidth: 357 * u)
            .rotationEffect(.degrees(-1.5))
            .frame(width: 393 * u)
    }

    private func slo(_ l: WrapLayout) -> some View {
        let w = 280 * l.slo * l.u
        return Group {
            if let image = WorldArt.image(panel.kind.file, in: WrapPanel.folder) ?? WorldArt.slo(panel.kind.pose, .day) {
                Image(uiImage: image).resizable().frame(width: w, height: w)
                    .offset(x: 112 * l.u - w / 2, y: l.feet * l.u - w * 256 / 280)
            }
        }
    }

    private func bubbles(_ l: WrapLayout) -> some View {
        let u = l.u
        return VStack(alignment: .leading, spacing: 7 * u) {
            ForEach(panel.said.indices, id: \.self) { i in
                Bubble(tail: i == panel.said.count - 1 ? 104 * u : nil, tight: l.short) {
                    Text(panel.said[i]).slo(l.short ? 18 : 20, .bold).foregroundStyle(Comic.ink).fixedSize(horizontal: false, vertical: true)
                }
            }
        }
        .frame(maxWidth: (l.short ? 326 : 310) * u, alignment: .bottomLeading)
        .offset(x: 16 * u)
    }
}

extension CGContext {
    func wrapSky(_ kind: WrapPanel.Kind, _ l: WrapLayout) {
        let all = CGPath(rect: CGRect(x: -2, y: -2, width: 397, height: l.height + 4), transform: nil), c = kind.look
        saveGState(); addPath(all); clip()
        gradient([.init(color: c.high, location: 0), .init(color: c.low, location: 1)], from: 0, to: l.feet)
        // rays from Slo's shell
        let from = CGPoint(x: 112, y: l.feet - 90 * l.slo), rays = CGMutablePath()
        for i in 0..<20 {
            let a = CGFloat(i) * .pi / 10 + 0.05, w: CGFloat = i % 2 == 0 ? 0.075 : 0.05
            rays.addPath(.polygon([from, CGPoint(x: from.x + 1100 * cos(a - w), y: from.y + 1100 * sin(a - w)), CGPoint(x: from.x + 1100 * cos(a + w), y: from.y + 1100 * sin(a + w))]))
        }
        ink(rays, c.rays)
        if kind == .cover || kind == .goal {
            var random = SeededRandom(seed: 12)
            let stars = CGMutablePath()
            for _ in 0..<70 {
                let r = CGFloat.random(in: 0.4...1.3, using: &random)
                stars.addEllipse(in: CGRect(x: .random(in: 0...393, using: &random), y: .random(in: 0...(l.feet - 120), using: &random), width: 2 * r, height: 2 * r))
            }
            ink(stars, Comic.wrapStar.opacity(0.75))
        }
        // the halftone grows from below, as on printed paper; darker from above
        dots(all, c.dots.opacity(0.42), top: l.feet - 330, height: 330, step: 9, strength: 0.42)
        restoreGState()
    }

    func wrapGround(_ kind: WrapPanel.Kind, _ l: WrapLayout) {
        let c = kind.look
        let ground = CGPath.polygon([CGPoint(x: -5, y: l.left + 4), CGPoint(x: 398, y: l.right + 4), CGPoint(x: 398, y: l.height + 5), CGPoint(x: -5, y: l.height + 5)])
        ink(ground, c.ground)
        dots(ground, c.groundDots, top: l.right, height: l.height - l.right + 30, step: 7, strength: 0.4)
        let edge = CGPath.polygon([CGPoint(x: -10, y: l.left), CGPoint(x: 403, y: l.right)])
        ink(edge, nil, 13); ink(edge, nil, 7, Comic.white)
    }

    /// The cover: the title of the celebrations, as large as the width allows.
    func wrapTitle(_ text: String, _ l: WrapLayout) {
        let title = PartyTitle(text, y: l.number - (l.short ? 0 : 8), size: l.short ? 78 : 104, halftone: true)
        for i in title.lines.indices { title.draw(i, self) }
    }

    /// The number of the panel, gold, with its word under its end.
    /// `whole`: the one it counts up to, that gives the size.
    func wrapNumber(_ number: String, of whole: String, _ word: String, _ l: WrapLayout) {
        let size = min(l.short ? 88 : 112, 112 * 342 / max(1, ComicType.width(whole, 112))), w = ComicType.width(number, size)
        let small: CGFloat = l.short ? 24 : 27, ww = ComicType.width(word, small)
        placed(196, l.number, turn: -4, slant: -5) {
            letters(number, -w / 2 + 3, 6, size, Comic.ink, edge: 14)
            let path = letters(number, -w / 2, 0, size, edge: 12)
            gradient(path, Comic.goldTop, Comic.goldLow)
            dots(path, Comic.goldDots, top: -size * 0.95, height: size, strength: 0.42)
            if !word.isEmpty {
                let x = min(w / 2 - ww + 12, 172 - ww)
                letters(word, x + 2, 20, small, Comic.ink, edge: 8)
                letters(word, x, 17, small, edge: 7)
            }
        }
    }

    /// The twelve months, as the hours in the Home: the strongest in the colours of the day and with its ring.
    func wrapMonths(_ months: [Int], best: Int?, _ names: [String], _ l: WrapLayout) {
        let most = CGFloat(max(1, months.max() ?? 1)), half: CGFloat = l.short ? 50 : 62, pitch: CGFloat = 353 / 12, wide: CGFloat = 19
        let y = l.paper + (l.short ? 116 : 134)
        let night = Comic.field(.night).capsule, day = Comic.field(.day).capsule
        for (i, n) in months.enumerated() {
            let x = 20 + (CGFloat(i) + 0.5) * pitch, tall = max(wide * 0.6, 2 * half * CGFloat(n) / most), w = min(wide, tall), top = i == best
            func capsule(_ more: CGFloat) -> CGPath {
                let r = CGRect(x: x - w / 2 - more, y: y - tall / 2 - more, width: w + 2 * more, height: tall + 2 * more)
                return CGPath(roundedRect: r, cornerWidth: r.width / 2, cornerHeight: r.width / 2, transform: nil)
            }
            if n > 0 {
                if top { ink(capsule(5.4), Comic.wrapRing) }
                placed(1, 3) { ink(capsule(1.4), Comic.ink.opacity(0.5)) }
                ink(capsule(1.4), Comic.ink)
                saveGState(); addPath(capsule(-0.8)); clip()
                gradient(top ? day : night, from: y + half, to: y - half)
                restoreGState()
            } else {
                ink(CGPath(ellipseIn: CGRect(x: x - 4.5, y: y - 4.5, width: 9, height: 9), transform: nil), Comic.field(.night).unknown)
            }
            if i < names.count { letters(names[i], x, y + half + 24, 14, top ? Comic.goldTop : Comic.wrapStar, edge: top ? 4 : 0, anchor: .middle) }
        }
    }

    /// What stands beside Slo: the medal, the page of the calendar, the flag.
    func wrapProp(_ panel: WrapPanel, _ l: WrapLayout) {
        let k: CGFloat = l.short ? 0.8 : 1.16
        switch panel.kind {
        case .total: placed(288, l.feet - 140 * k, turn: 9, scale: k) { medal() }
        case .day: placed(l.short ? 276 : 290, l.feet - (l.short ? 94 : 80) * k, turn: 6, scale: k) { leaf(panel.leaf.0, panel.leaf.1) }
        case .goal: flag(262, l.feet - 14, height: 176 * k, cloth: CGSize(width: 104 * k, height: 66 * k), line: 2.8, phase: 1.2)
        default: break
        }
    }

    /// Its ribbon from (0, 0), the disk under it.
    private func medal() {
        for v in [CGFloat(-1), 1] {
            let band = CGPath.polygon([CGPoint(x: v * 52, y: -62), CGPoint(x: v * 26, y: -70), CGPoint(x: -v * 10, y: 22), CGPoint(x: v * 14, y: 30)])
            placed(3, 5) { ink(band, Comic.ink, 3) }
            ink(band, v < 0 ? Comic.redLow : Comic.red, 3.4)
            ink(.polyline([CGPoint(x: v * 39, y: -64), CGPoint(x: v * 2, y: 24)]), nil, 6, Comic.white)
        }
        func disk(_ r: CGFloat) -> CGPath { CGPath(ellipseIn: CGRect(x: -r, y: 66 - r, width: 2 * r, height: 2 * r), transform: nil) }
        placed(4, 6) { ink(disk(50), Comic.ink, 3) }
        gradient(disk(50), Comic.goldTop, Comic.goldLow)
        dots(disk(50), Comic.goldDots, top: 20, height: 96, step: 6, strength: 0.42)
        ink(disk(50), nil, 4); ink(disk(39), nil, 2.6)
        ink(.star(0, 67, 27), Comic.white, 3.6)
        ink(.polyline([CGPoint(x: -34, y: 42), CGPoint(x: -26, y: 33)]), nil, 5, Comic.white)
    }

    /// A page of a calendar, from its middle.
    private func leaf(_ month: String, _ day: String) {
        func box(_ y: CGFloat, _ h: CGFloat) -> CGPath { CGPath(rect: CGRect(x: -62, y: y, width: 124, height: h), transform: nil) }
        placed(-5, 8, turn: -7) { ink(box(-68, 136), Comic.ink, 3); ink(box(-68, 136), Comic.paperBack, 3) }
        placed(4, 6) { ink(box(-68, 136), Comic.ink, 3) }
        ink(box(-68, 136), Comic.paper)
        gradient(box(-68, 38), Comic.buttonTop, Comic.buttonLow)
        ink(box(-68, 136), nil, 3.6); ink(box(-68, 38), nil, 3.6)
        let m = month.uppercased(), s = min(24, 24 * 100 / max(1, ComicType.width(m, 24)))
        // the close strokes of 月 want a thinner edge
        letters(m, 0, -40, s, edge: m.unicodeScalars.contains { $0.value > 0x2E80 } ? 3 : 5, anchor: .middle)
        letters(day, 0, 52, min(84, 84 * 104 / max(1, ComicType.width(day, 84))), Comic.ink, anchor: .middle)
        for x in [CGFloat(-34), 34] { ink(CGPath(roundedRect: CGRect(x: x - 5, y: -80, width: 10, height: 22), cornerWidth: 5, cornerHeight: 5, transform: nil), Comic.white, 3) }
    }

    /// How many panels, which one, how to leave, how to go on.
    func wrapSigns(_ at: Int, of count: Int, _ l: WrapLayout) {
        let y = l.top + (l.short ? 14 : 12), gap: CGFloat = 5, w = (393 - 20 - 72 - gap * CGFloat(count - 1)) / CGFloat(count)
        for i in 0..<count {
            let r = CGRect(x: 20 + CGFloat(i) * (w + gap), y: y, width: w, height: 7)
            let path = CGPath(roundedRect: r, cornerWidth: 3.5, cornerHeight: 3.5, transform: nil)
            ink(path, i <= at ? Comic.yellow : Comic.white.opacity(0.45), 0); ink(path, nil, 2)
        }
        func button(_ x: CGFloat, _ y: CGFloat, _ sign: String) {
            let circle = CGPath(ellipseIn: CGRect(x: -19, y: -19, width: 38, height: 38), transform: nil)
            placed(x, y) { placed(2, 3) { ink(circle, Comic.ink) }; ink(circle, Comic.white, 3); ink(.drawing(sign), nil, 3.6) }
        }
        button(352, y + 9, "M-6,-6 L6,6 M6,-6 L-6,6")
        if at < count - 1 { button(352, l.height - (l.short ? 30 : 40), "M-3,-7 L4,0 L-3,7") }
    }

    /// The gold plate in the Home, its right corner at (x, y): the way back to the year.
    func yearPlate(_ title: String, right x: CGFloat, _ y: CGFloat) {
        let size: CGFloat = 20, text = title.uppercased(), star: CGFloat = 25, w = ComicType.width(text, size) + 27 + star
        let plate = CGPath.polygon([CGPoint(x: 0, y: 2), CGPoint(x: w, y: 0), CGPoint(x: w - 4, y: 34), CGPoint(x: -4, y: 36)])
        placed(x - w, y, turn: -3, slant: -5) {
            placed(2.5, 4) { ink(plate, Comic.ink, 2.6) }
            gradient(plate, Comic.goldTop, Comic.goldLow)
            dots(plate, Comic.goldDots, top: 0, height: 36, step: 4, strength: 0.42)
            ink(plate, nil, 2.6)
            ink(.star(21, 18.5, 10.5), Comic.red, 2.2)
            letters(text, 13 + star, 26, size, edge: 5.5)
        }
    }
}
