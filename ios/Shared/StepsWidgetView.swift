import StepTellerCore
import SwiftUI
import WidgetKit

/// Data shown by the widget: today's plan (nil = Health unavailable), streak and Jollies from the app,
/// unit chosen in the app (km or miles).
struct WidgetSnapshot {
    let plan: Plan?
    let streak: Int
    let jolly: Int
    let unit: DistanceUnit
    /// Ahead or behind the usual, for a count read now; nil: not known, and nothing is said (T-057).
    var standing: Usual.Standing? = nil
}

/// How the widget is drawn, in the Designer's measures (T-056, widget 2): 158 high, 158 or 338 wide, larger or smaller with the phone.
private struct WidgetFrame {
    let size: CGSize, medium: Bool
    var k: CGFloat { size.height / 158 }
    var width: CGFloat { size.width / k }
}

/// Behind everything, taken away by iOS when the Home Screen is tinted or clear: the blue of the sky, dark with the dark phone.
struct WidgetSky: View {
    @Environment(\.colorScheme) private var scheme
    @Environment(\.colorSchemeContrast) private var contrast
    var body: some View { scheme == .dark || contrast == .increased ? Comic.nightPage : Comic.widgetSky }
}

/// A picture made with the pen: a widget keeps views, and a plain image is always kept as it is.
private struct WidgetDrawing: View {
    let f: WidgetFrame
    let draw: (CGContext) -> Void
    var body: some View {
        if let image = ComicImage.make(CGRect(x: 0, y: 0, width: f.width, height: 158), u: f.k, draw) {
            Image(decorative: image, scale: 1).resizable().frame(width: f.size.width, height: f.size.height)
        }
    }
}

/// Slo, her feet at (x, feet) as in her 280 × 280 drawings: seen from close by, only the part that is not cut; or whole.
private struct WidgetSlo: View {
    let done: Bool
    let x, feet, scale: CGFloat
    var whole = false
    /// Grey with her outlines, where iOS allows one tint only.
    let grey: Bool
    var body: some View {
        // in the colours of the day also on the dark blue
        if let image = WorldArt.slo(whole ? (done ? .cheering : .waving) : done ? .closeCheering : .close, .day) {
            let r = whole ? CGRect(x: -140, y: -256, width: 280, height: 280) : CGRect(x: -80, y: -186, width: 164, height: 136)
            picture(Image(uiImage: image).resizable()).frame(width: r.width * scale, height: r.height * scale).offset(x: x + r.minX * scale, y: feet + r.minY * scale)
        }
    }
    @ViewBuilder private func picture(_ image: Image) -> some View {
        if #available(iOS 18.0, *), grey { image.widgetAccentedRenderingMode(.desaturated) } else { image }
    }
}

/// The words of the widget and where they go: the same with the black edges and without.
private struct WidgetWords {
    struct Piece { let text: String, size, x, y: CGFloat }
    let steps: Piece, word: Piece?
    /// The line below, whole, and its number again where it is.
    let line: Piece?, number: Piece?

    init(steps text: String, line: String?, counted: String?, medium: Bool, whole: Bool, width w: CGFloat) {
        /// `full`, or smaller where the text is wider than `most`.
        func fit(_ text: String, _ full: CGFloat, _ most: CGFloat) -> CGFloat { min(full, full * most / max(1, ComicType.width(text, full))) }
        let size = fit(text, medium ? 62 : 48, medium ? 144 : 128)
        // small: the black edge of the number starts 14 from the top, also when the number is smaller (T-063); higher over the whole Slo of StandBy
        steps = Piece(text: text, size: size, x: medium ? 20 : 14, y: medium ? 82 : whole ? 47 : 14 + size * 0.927)
        if medium {
            // as far as Slo's head
            let x = steps.x + ComicType.width(text, steps.size) + 9
            word = Piece(text: WidgetText.steps, size: fit(WidgetText.steps, 22, w - 119 - x), x: x, y: 82)
        } else { word = nil }
        guard let line else { self.line = nil; number = nil; return }
        let below = Piece(text: line, size: fit(line, medium ? 21 : 15.5, medium ? 192 : 132), x: medium ? 21 : 14, y: medium ? 118 : steps.y + 22)
        self.line = below
        // in Japanese it is in the middle
        number = counted.flatMap { line.range(of: $0) }.map {
            Piece(text: String(line[$0]), size: below.size, x: below.x + ComicType.width(String(line[..<$0.lowerBound]), below.size), y: below.y)
        }
    }
}

/// Small and medium: today's steps, one line and Slo. With black edges on the blue; plain where iOS takes the background away, and with
/// increased contrast.
struct WidgetHomeView: View {
    let data: WidgetSnapshot
    let medium: Bool
    @Environment(\.widgetRenderingMode) private var mode
    @Environment(\.showsWidgetContainerBackground) private var background
    @Environment(\.colorSchemeContrast) private var contrast
    @Environment(\.redactionReasons) private var reasons

    var body: some View {
        // the phone is locked and its owner hides the data: no number, and nothing said of it
        let hidden = reasons.contains(.privacy), done = data.plan?.isDone == true && !hidden
        GeometryReader { geo in
            let f = WidgetFrame(size: geo.size, medium: medium)
            ZStack(alignment: .topLeading) {
                slo(f, done)
                if mode == .fullColor, background, contrast != .increased { comic(f, hidden) } else { plain(f, hidden) }
            }
        }
        .unredacted(when: hidden)
        .privacySensitive()
        .contentTransition(.opacity)
        .accessibilityElement(children: .ignore)
        .accessibilityLabel(hidden ? "NEAT" : WidgetText.spoken(data)).accessibilityValue(hidden ? "" : WidgetText.streak(data))
    }

    /// StandBy: on black she would look cut. She cheers in the air, and would cover the line.
    private var whole: Bool { mode == .fullColor && !background }

    private func slo(_ f: WidgetFrame, _ done: Bool) -> some View {
        let w = f.width
        let (x, feet, scale): (CGFloat, CGFloat, CGFloat) = whole ? (data.plan == nil ? (w / 2, 150, 0.5) : (w - 52, done ? 163 : 152, 0.42)) : data.plan == nil ? (w / 2, 214, 0.98)
            : !medium ? (w - 47, 208, 0.68) : done ? (w - 68, 209, 1) : (w - 64, 213, 1.05)
        return WidgetSlo(done: done, x: x * f.k, feet: feet * f.k, scale: scale * f.k, whole: whole, grey: mode != .fullColor)
    }

    private func words(_ f: WidgetFrame, _ p: Plan, _ hidden: Bool) -> WidgetWords {
        WidgetWords(steps: hidden ? "—" : LocalFormat.integer(p.steps), line: hidden ? nil : WidgetText.line(data), counted: WidgetText.counted(data), medium: medium, whole: whole, width: f.width)
    }

    private func comic(_ f: WidgetFrame, _ hidden: Bool) -> some View {
        WidgetDrawing(f: f) { cg in
            guard let p = data.plan else {
                let text = WidgetText.open.uppercased()
                cg.letters(text, f.width / 2, 34, min(25, 25 * (f.width - 28) / max(1, ComicType.width(text, 25))), edge: 6, anchor: .middle)
                return
            }
            let w = words(f, p, hidden), n = w.steps
            cg.letters(n.text, n.x + (medium ? 2 : 1.5), n.y + (medium ? 4 : 3), n.size, Comic.ink, edge: n.size * 0.13)
            cg.letters(n.text, n.x, n.y, n.size, edge: n.size * 0.125)
            if let word = w.word { cg.letters(word.text, word.x, word.y, word.size, edge: word.size * 0.25) }
            if let line = w.line { cg.letters(line.text, line.x, line.y, line.size, edge: line.size * 0.3) }
            if let number = w.number { cg.letters(number.text, number.x, number.y, number.size, Comic.yellow) }
        }
    }

    /// One tint, or the black of StandBy: the same words, white and without edges.
    private func plain(_ f: WidgetFrame, _ hidden: Bool) -> some View {
        let k = f.k, w = data.plan.map { words(f, $0, hidden) }
        func line(_ p: WidgetWords.Piece) -> some View { WidgetLine(.mixed(p.text, p.size * k), p.x * k, p.y * k) }
        return ZStack(alignment: .topLeading) {
            if let w {
                line(w.steps).widgetAccentable()
                if let word = w.word { line(word) }
                if let below = w.line { line(below) }
            } else {
                Text(WidgetText.open.uppercased()).font(.title(WidgetText.open, 25 * k)).lineLimit(1).minimumScaleFactor(0.6)
                    .padding(.horizontal, 14 * k).frame(width: f.size.width, height: 48 * k)
            }
        }
        .foregroundStyle(.white)
    }
}

private extension View {
    /// What it shows with the data hidden is already without them.
    @ViewBuilder func unredacted(when hidden: Bool) -> some View { if hidden { unredacted() } else { self } }
}

private extension Font {
    /// Anton, or the heaviest of the system where it has no signs: by itself iOS would take a thin one.
    static func title(_ text: String, _ size: CGFloat) -> Font {
        text.unicodeScalars.contains { $0.value > 0x2E7F } ? .system(size: size, weight: .black) : .custom("Anton-Regular", fixedSize: size)
    }
}

private extension Text {
    /// Each sign in its font, as `ComicType` draws and measures it: in Japanese the numbers too are Anton's.
    static func mixed(_ text: String, _ size: CGFloat) -> Text {
        var all = AttributedString()
        for sign in text {
            var one = AttributedString(String(sign))
            one.font = .title(String(sign), size)
            all += one
        }
        return Text(all)
    }
}

/// One line with its baseline at `y`. It hangs from a point, so its guides do not move what is around it.
private struct WidgetLine: View {
    let text: Text, x, y: CGFloat, centred: Bool
    init(_ text: Text, _ x: CGFloat, _ y: CGFloat, centred: Bool = false) {
        self.text = text; self.x = x; self.y = y; self.centred = centred
    }
    init(_ text: String, _ font: Font, _ x: CGFloat, _ y: CGFloat, centred: Bool = false) { self.init(Text(text).font(font), x, y, centred: centred) }
    var body: some View {
        Color.clear.frame(width: 0, height: 0).overlay(alignment: .topLeading) {
            text.fixedSize().alignmentGuide(.top) { $0[.firstTextBaseline] }.alignmentGuide(.leading) { centred ? $0.width / 2 : 0 }
        }
        .offset(x: x, y: y)
    }
}

private struct WidgetBar: View {
    let share: Double, width, height: CGFloat
    var body: some View {
        ZStack(alignment: .leading) {
            Capsule().fill(.white.opacity(0.32))
            Capsule().fill(.white).frame(width: height + (width - height) * min(1, max(0, share))).widgetAccentable()
        }
        .frame(width: width, height: height)
    }
}

/// The flag of one tint: empty while there is road to do, full when it is taken. The state does not depend on the colour.
private struct PlainFlag: View {
    let full: Bool
    let line: CGFloat
    var body: some View {
        ZStack(alignment: .topLeading) {
            Path { $0.move(to: CGPoint(x: line / 2, y: 0)); $0.addLine(to: CGPoint(x: line / 2, y: 100)) }
                .stroke(.white, style: StrokeStyle(lineWidth: line, lineCap: .round)).clipShape(Rectangle().inset(by: -line / 2))
            let cloth = Cloth()
            ZStack { if full { cloth.fill(.white) }; cloth.stroke(.white, style: StrokeStyle(lineWidth: line * 0.62, lineJoin: .round)) }
                .padding(.leading, line * 0.8).widgetAccentable()
        }
    }
    private struct Cloth: Shape {
        func path(in r: CGRect) -> Path {
            Path { $0.addLines([CGPoint(x: r.minX, y: r.minY), CGPoint(x: r.maxX, y: r.minY + r.height * 0.21), CGPoint(x: r.minX, y: r.minY + r.height * 0.43)]); $0.closeSubpath() }
        }
    }
}

/// The bed of one tint: headboard, pillow, blanket, foot.
private struct PlainBed: Shape {
    func path(in r: CGRect) -> Path {
        Path { p in
            for (x, y, w, h) in [(0, 0, 0.13, 1), (0.87, 0.35, 0.13, 0.65), (0.13, 0.62, 0.74, 0.22)] as [(CGFloat, CGFloat, CGFloat, CGFloat)] {
                p.addRect(CGRect(x: r.minX + x * r.width, y: r.minY + y * r.height, width: w * r.width, height: h * r.height))
            }
            for (x, w) in [(0.18, 0.2), (0.44, 0.43)] as [(CGFloat, CGFloat)] {
                p.addRoundedRect(in: CGRect(x: r.minX + x * r.width, y: r.minY + 0.3 * r.height, width: w * r.width, height: 0.26 * r.height), cornerSize: CGSize(width: 1, height: 1))
            }
        }
    }
}

// MARK: - Lock screen (monochrome)

struct LockCircular: View {
    let plan: Plan?
    var body: some View {
        GeometryReader { geo in
            let k = min(geo.size.width, geo.size.height) / 72, text = WidgetText.compactSteps(plan), share = min(1, plan?.progress ?? 0)
            ZStack(alignment: .topLeading) {
                AccessoryWidgetBackground()
                Circle().inset(by: 3.5 * k).stroke(Color.white.opacity(0.35), lineWidth: 7 * k)
                if share > 0 {
                    Circle().inset(by: 3.5 * k).trim(from: 0, to: share)
                        .stroke(Color.white, style: StrokeStyle(lineWidth: 7 * k, lineCap: .round)).rotationEffect(.degrees(-90)).widgetAccentable()
                }
                PlainFlag(full: plan?.isDone ?? false, line: 2 * k).frame(width: 9.5 * k, height: 13.2 * k).offset(x: 32 * k, y: 10 * k)
                WidgetLine(text, .custom("Anton-Regular", fixedSize: min(20, 20 * 44 / max(1, ComicType.width(text, 20))) * k), 36 * k, 47 * k, centred: true)
            }
            .frame(width: 72 * k, height: 72 * k)
            .position(x: geo.size.width / 2, y: geo.size.height / 2)
        }
        .foregroundStyle(.white)
        .privacySensitive()
        .accessibilityElement(children: .ignore)
        .accessibilityLabel(plan.map { L10n.plain(Phrase("w.vo.steps", .number($0.steps), .number($0.goal))) } ?? L10n.plain("w.vo.none.short"))
    }
}

struct LockRectangular: View {
    let data: WidgetSnapshot
    var body: some View {
        GeometryReader { geo in
            if let p = data.plan {
                // the bed, the road, the flag
                let steps = LocalFormat.integer(p.steps), from: CGFloat = 20, end = geo.size.width - 23, road = end - from, room = geo.size.width - ComicType.width(WidgetText.steps, 14) - 8
                let size = min(27, 27 * room / max(1, ComicType.width(steps, 27)))
                ZStack(alignment: .topLeading) {
                    WidgetLine(steps, .custom("Anton-Regular", fixedSize: size), 0, 25).widgetAccentable()
                    WidgetLine(WidgetText.steps, .title(WidgetText.steps, 14), ComicType.width(steps, size) + 6, 25)
                    Text(WidgetText.left(p)).font(.system(size: 15, weight: .bold, design: .rounded)).lineLimit(1).minimumScaleFactor(0.7)
                        .frame(width: geo.size.width, height: 20, alignment: .leading).offset(y: 30)
                    // the quarters are notches: holes in what is done, white on the rest
                    PlainBed().frame(width: 16, height: 11).offset(y: 54)
                    WidgetBar(share: p.progress, width: road, height: 9)
                        .overlay(alignment: .topLeading) {
                            ZStack(alignment: .topLeading) { ForEach(DayLine.quarters.filter { p.progress > $0 }, id: \.self) { notch($0, road).blendMode(.destinationOut) } }
                        }
                        .compositingGroup().offset(x: from, y: 55.5)
                    ForEach(DayLine.quarters.filter { p.progress <= $0 }, id: \.self) { notch($0, road).offset(x: from, y: 55.5) }
                    PlainFlag(full: p.isDone, line: 2.4).frame(width: 12, height: 16).offset(x: end + 9, y: 51)
                }
            } else {
                Text(WidgetText.open).font(.system(size: 20, weight: .heavy, design: .rounded)).frame(maxHeight: .infinity)
            }
        }
        .foregroundStyle(.white)
        .privacySensitive()
        .accessibilityElement(children: .ignore)
        .accessibilityLabel(WidgetText.summary(data)).accessibilityValue(WidgetText.streak(data))
    }
    private func notch(_ f: Double, _ road: CGFloat) -> some View {
        Rectangle().frame(width: 2, height: 9).offset(x: 4.5 + (road - 9) * f - 1)
    }
}

enum WidgetText {
    static let open = L10n.text("w.open"), steps = L10n.text("w.lock.steps")
    static func left(_ p: Plan) -> String { L10n.text(HomeTexts.left(p)) }

    /// Compact steps for the lock-screen circle: from 10.000 up «10,4K» (suffix from the catalog).
    static func compactSteps(_ plan: Plan?) -> String {
        guard let s = plan?.steps else { return "—" }
        return s >= 10_000 ? LocalFormat.number(Double(s) / 1000, decimals: s >= 100_000 ? 0 : 1) + L10n.text("w.thousands")
                           : LocalFormat.integer(s)
    }

    /// The only line of small and medium; nil: nothing to say.
    static func line(_ d: WidgetSnapshot) -> String? { d.plan.flatMap { HomeTexts.widgetLine($0, d.standing) }.map(L10n.text) }
    /// The number inside that line, as it is written there.
    static func counted(_ d: WidgetSnapshot) -> String? {
        switch d.standing {
        case .ahead(let n)?, .behind(let n)?: d.plan?.isDone == false ? LocalFormat.integer(n) : nil
        default: nil
        }
    }
    /// Small and medium for VoiceOver: the day, and the comparison.
    static func spoken(_ d: WidgetSnapshot) -> String { ([summary(d)] + (d.plan?.isDone == true ? [] : [line(d)].compactMap { $0 })).joined(separator: "\n") }

    /// For VoiceOver: the day as the label, the streak as the value.
    static func summary(_ d: WidgetSnapshot) -> String { d.plan.map { L10n.text(HomeTexts.spoken($0)) } ?? L10n.text("w.open.vo") }
    static func streak(_ d: WidgetSnapshot) -> String {
        d.plan == nil ? "" : L10n.text(Phrase("w.vo.days", .number(d.streak), .number(d.jolly), plural: d.streak))
    }
}
