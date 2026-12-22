import SwiftUI
import StepTellerCore

// Slo's style (T-039, `docs/design/T-039-neat-2.md` §2–§4), shared by app and widget: the colours of the three lights,
// the rounded type, the paper, the red gloss. No colour is written by hand in the views.

/// Light of the world, by the real hour: day from 6:30, evening from 18:00, night from 20:30.
enum SloLight: String, CaseIterable {
    case day = "giorno", evening = "sera", night = "notte"

    /// Value of the Rive input `luce`.
    var number: Int { self == .day ? 0 : self == .evening ? 1 : 2 }
}

/// Choice in Settings.
enum ThemeMode: String, CaseIterable, Identifiable {
    case system, day, night, clock
    var id: String { rawValue }

    static let storageKey = "stepteller.themeMode"

    var label: String {
        switch self {
        case .system: L10n.text("set.theme.system")
        case .clock: L10n.text("set.theme.clock")
        case .day: L10n.text("set.theme.day")
        case .night: L10n.text("set.theme.night")
        }
    }

    /// «System» follows the hour outside; «Day» is never night, «Night» always; «Clock» is day from 7 to 19.
    func light(now: Date, calendar: Calendar = .current) -> SloLight {
        let t = calendar.dateComponents([.hour, .minute], from: now), m = (t.hour ?? 0) * 60 + (t.minute ?? 0)
        let evening = m >= 18 * 60 && m < 20 * 60 + 30
        switch self {
        case .system: return evening ? .evening : m >= 6 * 60 + 30 && m < 18 * 60 ? .day : .night
        case .day: return evening ? .evening : .day
        case .night: return .night
        case .clock: return m < 7 * 60 || m >= 19 * 60 ? .night : evening ? .evening : .day
        }
    }
}

struct SloPalette: Equatable {
    let light: SloLight
    let skyTop, skyBottom, meadow: Color
    let paperLight, paper, paperEdge: Color
    let muted, redText: Color
    let onSky, onSkyMuted: Color
    let dashes, empty: Color
    /// Road and grass of the small scenes (widget).
    let road: Color
    let selection: Color

    let ink = Self.inkColor
    static let inkColor = Color(hex: 0x141414)
    static let glossTop = Color(hex: 0xF2483E), gloss = Color(hex: 0xD21F18), glossLow = Color(hex: 0xB5150F)
    static let onRed = Color(hex: 0xFFF8EC)
    static let barTop = Color(hex: 0xEE4A40), barLow = Color(hex: 0xC81B14)
    static let tabOff = Color(hex: 0x3A342C)
    static let knob = Color(hex: 0xFFFFFF), knobEdge = Color(hex: 0xF1E6D0)
    static let warmShadow = Color(hex: 0x503214, opacity: 0.14)
    static let confetti = [Color(hex: 0xD8262B), Color(hex: 0xFFF8EA), Color(hex: 0xA8CC6C), Color(hex: 0xF2B53C), Color(hex: 0xD8262B)]
    static let print = UIColor(red: 0xD8 / 255, green: 0x26 / 255, blue: 0x2B / 255, alpha: 1)
    static let printEdge = UIColor(red: 0x8E / 255, green: 0x13 / 255, blue: 0x0E / 255, alpha: 1)
    static let star = UIColor(red: 1, green: 0xF6 / 255, blue: 0xDA / 255, alpha: 1)

    var isNight: Bool { light == .night }
    var colorScheme: ColorScheme { isNight ? .dark : .light }
    var sky: LinearGradient {
        LinearGradient(stops: [.init(color: skyTop, location: 0), .init(color: skyBottom, location: 0.62)],
                       startPoint: .top, endPoint: .bottom)
    }

    static func of(_ light: SloLight) -> SloPalette { light == .day ? day : light == .evening ? evening : night }

    static let day = SloPalette(light: .day, skyTop: Color(hex: 0xFFFBF2), skyBottom: Color(hex: 0xFDEDD9), meadow: Color(hex: 0xE6E5C4),
        paperLight: Color(hex: 0xFFFEF9), paper: Color(hex: 0xFFF8EA), paperEdge: Color(hex: 0xF6ECD8),
        muted: Color(hex: 0x665E53), redText: Color(hex: 0xC81B14), onSky: Color(hex: 0x141414), onSkyMuted: Color(hex: 0x665E53),
        dashes: Color(hex: 0xE2D6BE), empty: Color(hex: 0xF3E8D2), road: Color(hex: 0xF3E3BB), selection: Color(hex: 0xC81B14))
    static let evening = SloPalette(light: .evening, skyTop: Color(hex: 0xF7C9A6), skyBottom: Color(hex: 0xE9A08E), meadow: Color(hex: 0xE3CE9F),
        paperLight: Color(hex: 0xFFFEF9), paper: Color(hex: 0xFFF8EA), paperEdge: Color(hex: 0xF6ECD8),
        muted: Color(hex: 0x665E53), redText: Color(hex: 0xC81B14), onSky: Color(hex: 0x141414), onSkyMuted: Color(hex: 0x5A332D),
        dashes: Color(hex: 0xE2D6BE), empty: Color(hex: 0xF3E8D2), road: Color(hex: 0xEBC68F), selection: Color(hex: 0xC81B14))
    static let night = SloPalette(light: .night, skyTop: Color(hex: 0x141A44), skyBottom: Color(hex: 0x3E4884), meadow: Color(hex: 0x8798AE),
        paperLight: Color(hex: 0xEFE4CF), paper: Color(hex: 0xE6D9C0), paperEdge: Color(hex: 0xDCCDB1),
        muted: Color(hex: 0x564E44), redText: Color(hex: 0xA8120C), onSky: Color(hex: 0xF3ECDD), onSkyMuted: Color(hex: 0xDCDDF0),
        dashes: Color(hex: 0xC9B998), empty: Color(hex: 0xD3C5A9), road: Color(hex: 0x8D93A8), selection: Color(hex: 0xFFD9C8))
}

extension EnvironmentValues {
    @Entry var slo = SloPalette.day
}

extension Color {
    init(hex: UInt32, opacity: Double = 1) {
        self.init(.sRGB, red: Double((hex >> 16) & 0xFF) / 255, green: Double((hex >> 8) & 0xFF) / 255,
                  blue: Double(hex & 0xFF) / 255, opacity: opacity)
    }
}

// MARK: type

/// SF Rounded, following «Larger Text».
private struct SloType: ViewModifier {
    @ScaledMetric private var size: CGFloat
    let weight: Font.Weight
    init(_ size: CGFloat, _ weight: Font.Weight, _ style: Font.TextStyle) {
        _size = ScaledMetric(wrappedValue: size, relativeTo: style)
        self.weight = weight
    }
    func body(content: Content) -> some View { content.font(.system(size: size, weight: weight, design: .rounded)) }
}

extension View {
    func slo(_ size: CGFloat, _ weight: Font.Weight = .semibold, relativeTo style: Font.TextStyle = .body) -> some View {
        modifier(SloType(size, weight, style))
    }
}

/// Slo's words with the red parts («*1.200*»).
struct SloWords: View {
    let marked: String
    @Environment(\.slo) private var c
    init(_ line: SloLine) { marked = line.marked }
    init(_ marked: String) { self.marked = marked }
    var body: some View {
        SloLine(id: "", marked: marked).runs.reduce(Text("")) { text, run in
            text + Text(run.text).foregroundColor(run.red ? c.redText : c.ink)
        }
        .accessibilityLabel(SloLine(id: "", marked: marked).plain.replacingOccurrences(of: "\n", with: " "))
    }
}

// MARK: surfaces

extension ShapeStyle where Self == EllipticalGradient {
    static func sloPaper(_ c: SloPalette) -> EllipticalGradient {
        EllipticalGradient(stops: [.init(color: c.paperLight, location: 0), .init(color: c.paper, location: 0.6),
                                   .init(color: c.paperEdge, location: 1)],
                           center: UnitPoint(x: 0.3, y: 0.2), startRadiusFraction: 0, endRadiusFraction: 1.1)
    }
    static var sloGloss: EllipticalGradient {
        EllipticalGradient(stops: [.init(color: SloPalette.glossTop, location: 0), .init(color: SloPalette.gloss, location: 0.48),
                                   .init(color: SloPalette.glossLow, location: 1)],
                           center: UnitPoint(x: 0.32, y: 0.12), startRadiusFraction: 0, endRadiusFraction: 0.9)
    }
}

// MARK: drawings

