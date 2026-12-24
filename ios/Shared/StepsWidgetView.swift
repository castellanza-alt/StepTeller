import ImageIO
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
    /// Ahead or behind the usual, for a count read now; nil: not known, and nothing is said (T-057; not drawn yet).
    var standing: Usual.Standing? = nil
}

/// Pictures of the widget, one at a time and already as large as they are shown: an extension has little memory.
@MainActor
enum WidgetArt {
    /// Only the extension has the landscapes; the preview screen of the Debug app takes them from there.
    private static let folder: URL? = {
        let own = Bundle.main.resourceURL?.appendingPathComponent("Sfondi")
        if let own, FileManager.default.fileExists(atPath: own.path) { return own }
        return Bundle.main.builtInPlugInsURL?.appendingPathComponent("StepTellerLiveActivity.appex/Sfondi")
    }()

    /// The stretch of road of the last quarter reached: `100` only with the goal.
    static func stretch(_ plan: Plan?) -> Int {
        guard let plan else { return 0 }
        return plan.isDone ? 100 : min(3, Int(plan.progress * 4 + 1e-9)) * 25
    }

    static func landscape(medium: Bool, _ plan: Plan?, _ light: SloLight, height: CGFloat, scale: CGFloat) -> UIImage? {
        let name = "\(medium ? "medio" : "piccolo")-\(stretch(plan))-\(light.rawValue).webp"
        guard let url = folder?.appendingPathComponent(name), let source = CGImageSourceCreateWithURL(url as CFURL, nil) else { return nil }
        let side = (medium ? 364.0 / 170 : 1) * height * scale
        let options: [CFString: Any] = [kCGImageSourceCreateThumbnailFromImageAlways: true, kCGImageSourceShouldCacheImmediately: true,
                                        kCGImageSourceThumbnailMaxPixelSize: Int(side.rounded(.up))]
        return CGImageSourceCreateThumbnailAtIndex(source, 0, options as CFDictionary).map { UIImage(cgImage: $0, scale: scale, orientation: .up) }
    }
}

/// How the widget is drawn, in the Designer's measures (T-041 M4-6): 158 high, 158 or 338 wide, larger or smaller with the phone.
private struct WidgetFrame {
    let size: CGSize, medium: Bool
    var k: CGFloat { size.height / 158 }
    var width: CGFloat { size.width / k }
}

/// Behind everything, taken away by iOS when the Home Screen is tinted or clear: the landscape with the meadow.
struct WidgetWorld: View {
    let plan: Plan?
    let medium: Bool
    let light: SloLight
    @Environment(\.displayScale) private var scale
    @Environment(\.redactionReasons) private var reasons
    @Environment(\.colorSchemeContrast) private var contrast
    var body: some View {
        if contrast == .increased { Comic.nightPage } else {
            GeometryReader { geo in
                let f = WidgetFrame(size: geo.size, medium: medium)
                ZStack(alignment: .topLeading) {
                    if let image = WidgetArt.landscape(medium: medium, reasons.contains(.privacy) ? nil : plan, light, height: geo.size.height, scale: scale) {
                        Image(uiImage: image).resizable().scaledToFill().frame(width: geo.size.width, height: geo.size.height).clipped()
                    }
                    WidgetDrawing(f: f) { cg in cg.widgetMeadow(light, width: f.width, medium: medium) }
                }
            }
        }
    }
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

/// Slo in a still pose: 280 × 280 points at scale 1, her feet at (140, 256).
private struct WidgetSlo: View {
    let done: Bool
    let light: SloLight
    let x, feet, scale: CGFloat
    /// Grey with her outlines, where iOS allows one tint only.
    var grey = false
    var body: some View {
        if let image = WorldArt.slo(done ? .cheering : .waving, light) {
            picture(Image(uiImage: image).resizable()).frame(width: 280 * scale, height: 280 * scale).offset(x: x - 140 * scale, y: feet - 256 * scale)
        }
    }
    @ViewBuilder private func picture(_ image: Image) -> some View {
        if #available(iOS 18.0, *), grey { image.widgetAccentedRenderingMode(.desaturated) } else { image }
    }
}

/// Small and medium: in colour over the landscape, or plain where iOS takes the background away.
struct WidgetRoadView: View {
    let data: WidgetSnapshot
    let medium: Bool
    let light: SloLight
    @Environment(\.widgetRenderingMode) private var mode
    @Environment(\.showsWidgetContainerBackground) private var background
    @Environment(\.colorSchemeContrast) private var contrast
    @Environment(\.redactionReasons) private var reasons

    var body: some View {
        // the phone is locked and its owner hides the data: no number and no road done
        let hidden = reasons.contains(.privacy)
        GeometryReader { geo in
            let f = WidgetFrame(size: geo.size, medium: medium)
            if mode == .fullColor, background, contrast != .increased { comic(f, hidden) } else { plain(f, hidden) }
        }
        .unredacted(when: hidden)
        .privacySensitive()
        .contentTransition(.opacity)
        .accessibilityElement(children: .ignore)
        .accessibilityLabel(hidden ? "NEAT" : WidgetText.summary(data)).accessibilityValue(hidden ? "" : WidgetText.streak(data))
    }

    private func comic(_ f: WidgetFrame, _ hidden: Bool) -> some View {
        let p = data.plan, done = p?.isDone == true && !hidden
        return ZStack(alignment: .topLeading) {
            if !medium, done { WidgetDrawing(f: f) { $0.flag(103, 129, height: 66, cloth: CGSize(width: 40, height: 26)) } }
            WidgetSlo(done: done, light: light, x: (p == nil ? f.width / 2 : medium ? 274 : done ? 66 : 116) * f.k, feet: (medium ? 105 : 127) * f.k,
                      scale: (p == nil ? 0.44 : medium ? 0.46 : 0.4) * f.k)
            WidgetDrawing(f: f) { [light, medium] cg in
                cg.widgetEdge(light, width: f.width, medium: medium)
                guard let p else {
                    cg.widgetNumber(14, medium ? 48 : 38, WidgetText.open.uppercased(), medium ? 34 : 27, most: medium ? 110 : f.width - 28)
                    return
                }
                let steps = hidden ? "—" : LocalFormat.integer(p.steps), goal = L10n.text(HomeTexts.goal(p.goal)), share = hidden ? 0 : p.progress
                if medium {
                    cg.placed(-4, -538, scale: 0.85) { cg.dayRoad(light, share, head: UIImage(named: "testina")) }
                    cg.widgetNumber(15, 50, steps, 43, word: WidgetText.steps, most: 221)
                    cg.ribbon(goal, 22, 58, size: 12.5, turn: -2, least: 0.6, tail: 8)
                    let x = 22 + ComicType.width(goal, 12.5) + 24 + 11
                    if !hidden { cg.ribbon(WidgetText.left(p), x, 55, size: 11.5, turn: -2, red: done, most: 236 - x, least: 0.6, tail: 8) }
                } else {
                    cg.widgetNumber(13, 41, steps, 33, most: f.width - 26)
                    if done { cg.ribbon(WidgetText.left(p), 24, 133.5, size: 12, turn: -2, red: true, most: f.width - 34, least: 0.6, tail: 7) } else {
                        cg.widgetBar(light, share, width: f.width)
                        cg.ribbon(goal, 19, 47, size: 12, turn: -2, most: f.width - 30, least: 0.6, tail: 7)
                    }
                }
            }
        }
    }

    /// One tint, or the black of StandBy: only full shapes, no edges and no landscape.
    private func plain(_ f: WidgetFrame, _ hidden: Bool) -> some View {
        let p = data.plan, done = p?.isDone == true && !hidden, k = f.k, end = f.width - (medium ? 40 : 34)
        return ZStack(alignment: .topLeading) {
            WidgetSlo(done: done, light: .day, x: (p == nil ? f.width / 2 : medium ? f.width - 54 : f.width - 38) * k, feet: (p == nil ? 144 : 127) * k,
                      scale: (p == nil || medium ? 0.52 : 0.44) * k, grey: mode != .fullColor)
            if let p {
                let steps = hidden ? "—" : LocalFormat.integer(p.steps), full: CGFloat = medium ? 42 : 36
                let room = medium ? 230 : f.width - 30, word = medium ? ComicType.width(WidgetText.steps, 19) + 8 : 0
                let size = max(0.6 * full, min(full, full * (room - word) / max(1, ComicType.width(steps, full))))
                WidgetLine(steps, .custom("Anton-Regular", fixedSize: size * k), 15 * k, 48 * k).widgetAccentable()
                if medium { WidgetLine(WidgetText.steps, .title(WidgetText.steps, 19 * k), (15 + ComicType.width(steps, size) + 8) * k, 48 * k) }
                VStack(alignment: .leading, spacing: 2 * k) {
                    if medium {
                        Text(L10n.text(HomeTexts.goal(p.goal)))
                        if !hidden { Text(WidgetText.left(p)) }
                    } else { Text(done ? WidgetText.left(p) : L10n.text(HomeTexts.goal(p.goal))) }
                }
                .font(.system(size: 15 * k, weight: .bold, design: .rounded)).minimumScaleFactor(0.7).lineLimit(medium || !done ? 1 : 2)
                .frame(width: (medium ? f.width - 125 : 78) * k, alignment: .leading).offset(x: 16 * k, y: 55 * k)
                WidgetBar(share: hidden ? 0 : p.progress, width: (end - 16 + 9) * k, height: 9 * k).offset(x: 11.5 * k, y: 134.5 * k)
                PlainFlag(full: done, line: 2.6 * k).frame(width: 14 * k, height: 22 * k).offset(x: (end + 9) * k, y: 122 * k)
            } else {
                Text(WidgetText.open.uppercased()).font(.title(WidgetText.open, 24 * k)).lineLimit(1).minimumScaleFactor(0.6)
                    .padding(.horizontal, 12 * k).frame(width: f.size.width, height: 52 * k)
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

/// One line with its baseline at `y`. It hangs from a point, so its guides do not move what is around it.
private struct WidgetLine: View {
    let text: String, font: Font, x, y: CGFloat, centred: Bool
    init(_ text: String, _ font: Font, _ x: CGFloat, _ y: CGFloat, centred: Bool = false) {
        self.text = text; self.font = font; self.x = x; self.y = y; self.centred = centred
    }
    var body: some View {
        Color.clear.frame(width: 0, height: 0).overlay(alignment: .topLeading) {
            Text(text).font(font).fixedSize().alignmentGuide(.top) { $0[.firstTextBaseline] }.alignmentGuide(.leading) { centred ? $0.width / 2 : 0 }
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

private extension CGContext {
    /// White letters with their edge and shadow, narrower than `most`; beside them the word, smaller.
    func widgetNumber(_ x: CGFloat, _ y: CGFloat, _ text: String, _ full: CGFloat, word: String? = nil, most: CGFloat) {
        let beside = word.map { ComicType.width($0, 18) + 7 } ?? 0
        let size = max(0.6 * full, min(full, full * (most - beside) / max(1, ComicType.width(text, full))))
        letters(text, x + 1.5, y + 3, size, Comic.ink, edge: size * 0.13)
        letters(text, x, y, size, edge: size * 0.125)
        if let word { letters(word, x + ComicType.width(text, size) + 7, y, 18, edge: 18 * 0.24) }
    }

    func widgetMeadow(_ light: SloLight, width w: CGFloat, medium: Bool) {
        let a: CGFloat = medium ? 111 : 133, b: CGFloat = medium ? 95 : 127
        ink(.polygon([CGPoint(x: -4, y: a), CGPoint(x: w + 4, y: b), CGPoint(x: w + 4, y: 162), CGPoint(x: -4, y: 162)]), Comic.meadow(light).near)
    }

    /// The meadow again and its edge: they stand before Slo's feet.
    func widgetEdge(_ light: SloLight, width w: CGFloat, medium: Bool) {
        widgetMeadow(light, width: w, medium: medium)
        let up: CGFloat = medium ? 0 : 1, edge = CGPath.polyline([CGPoint(x: -4, y: (medium ? 111 : 133) - up), CGPoint(x: w + 4, y: (medium ? 95 : 127) - up)])
        ink(edge, nil, medium ? 7.5 : 6.5)
        ink(edge, nil, medium ? 3.6 : 3, Comic.white)
    }

    func widgetBar(_ light: SloLight, _ share: Double, width w: CGFloat) {
        let end = w - 26, all = CGPath.polyline([CGPoint(x: 14, y: 146), CGPoint(x: end, y: 146)])
        ink(all, nil, 13)
        ink(all, nil, 8.5, Comic.meadow(light).road)
        ink(.polyline([CGPoint(x: 14, y: 146), CGPoint(x: 14 + (end - 14) * CGFloat(min(1, max(0, share))) + 0.01, y: 146)]), nil, 8.5, Comic.red)
        flag(w - 20, 152, height: 20, cloth: CGSize(width: 15, height: 10), line: 1.7)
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

    /// For VoiceOver: the day as the label, the streak as the value.
    static func summary(_ d: WidgetSnapshot) -> String { d.plan.map { L10n.text(HomeTexts.spoken($0)) } ?? L10n.text("w.open.vo") }
    static func streak(_ d: WidgetSnapshot) -> String {
        d.plan == nil ? "" : L10n.text(Phrase("w.vo.days", .number(d.streak), .number(d.jolly), plural: d.streak))
    }
}
