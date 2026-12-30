import SwiftUI
import StepTellerCore

// Slo's style (T-039, `docs/design/T-039-neat-2.md` §2–§4), shared by app and widget: the colours of the three lights,
// the rounded type, the paper, the red gloss. No colour is written by hand in the views.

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

    /// The rule is the core's (`SloLight.of`).
    var theme: SloTheme { switch self { case .system: .system; case .day: .day; case .night: .night; case .clock: .clock } }
    func light(now: Date, phoneIsDark: Bool, calendar: Calendar = .current) -> SloLight {
        let t = calendar.dateComponents([.hour, .minute], from: now)
        return .of(theme, minuteOfDay: (t.hour ?? 0) * 60 + (t.minute ?? 0), phoneIsDark: phoneIsDark)
    }
}

struct SloPalette: Equatable {
    let light: SloLight
    let skyTop, skyBottom: Color
    let paperLight, paper, paperEdge: Color
    var muted: Color
    let redText: Color
    let onSky, onSkyMuted: Color
    var dashes: Color
    let empty: Color

    let ink = Self.inkColor
    static let inkColor = Color(hex: 0x141414)
    /// Small words on paper, and the smallest.
    static let words = Color(hex: 0x3B372F), small = Color(hex: 0x5F584C)
    /// Ground of History and Settings (T-041 M4): day and evening the same.
    var page: Color { isNight ? Comic.nightPage : Comic.dayPage }
    /// Paper of the cards: plain, shaded at night.
    var card: LinearGradient { LinearGradient(colors: [paperLight, isNight ? paperEdge : paperLight], startPoint: .top, endPoint: .bottom) }
    static let warmShadow = Color(hex: 0x503214, opacity: 0.14)
    static let confetti = [Color(hex: 0xD8262B), Color(hex: 0xFFF8EA), Color(hex: 0xA8CC6C), Color(hex: 0xF2B53C), Color(hex: 0xD8262B)]

    var isNight: Bool { light == .night }
    var colorScheme: ColorScheme { isNight ? .dark : .light }
    var sky: LinearGradient {
        LinearGradient(stops: [.init(color: skyTop, location: 0), .init(color: skyBottom, location: 0.62)],
                       startPoint: .top, endPoint: .bottom)
    }

    /// `strong`: Increase Contrast.
    static func of(_ light: SloLight, strong: Bool = false) -> SloPalette {
        var p = light == .day ? day : light == .evening ? evening : night
        if strong { p.muted = inkColor; p.dashes = inkColor.opacity(0.5) }
        return p
    }

    static let day = SloPalette(light: .day, skyTop: Color(hex: 0xFFFBF2), skyBottom: Color(hex: 0xFDEDD9),
        paperLight: Color(hex: 0xFFFEF9), paper: Color(hex: 0xFFF8EA), paperEdge: Color(hex: 0xF6ECD8),
        muted: inkColor.opacity(0.75), redText: Color(hex: 0xC81B14), onSky: Color(hex: 0x141414), onSkyMuted: Color(hex: 0x5F584C),
        dashes: inkColor.opacity(0.2), empty: Color(hex: 0xE9DFCB))
    static let evening = SloPalette(light: .evening, skyTop: Color(hex: 0xF7C9A6), skyBottom: Color(hex: 0xE9A08E),
        paperLight: Color(hex: 0xFFFEF9), paper: Color(hex: 0xFFF8EA), paperEdge: Color(hex: 0xF6ECD8),
        muted: inkColor.opacity(0.75), redText: Color(hex: 0xC81B14), onSky: Color(hex: 0x141414), onSkyMuted: Color(hex: 0x5F584C),
        dashes: inkColor.opacity(0.2), empty: Color(hex: 0xE9DFCB))
    static let night = SloPalette(light: .night, skyTop: Color(hex: 0x141A44), skyBottom: Color(hex: 0x3E4884),
        paperLight: Color(hex: 0xEFE4CF), paper: Color(hex: 0xE6D9C0), paperEdge: Color(hex: 0xDCCDB1),
        muted: inkColor.opacity(0.75), redText: Color(hex: 0xA8120C), onSky: Color(hex: 0xFFF3DA), onSkyMuted: Color(hex: 0xC3CBE2),
        dashes: inkColor.opacity(0.2), empty: Color(hex: 0xC9BBA0))
}

/// Colours of the comic interface (T-042): the same in the three lights, except the meadow under the road.
enum Comic {
    static let ink = SloPalette.inkColor, paper = Color(hex: 0xFFFEF9), white = Color(hex: 0xFFFFFF)
    static let red = Color(hex: 0xE5231B), redLow = Color(hex: 0xC81B14)
    static let yellow = Color(hex: 0xFFC629), paperBack = Color(hex: 0xD9D0BF), cream = Color(hex: 0xFFF3DA), pole = Color(hex: 0xF3D9A4)
    static let goldTop = Color(hex: 0xFFDB57), goldLow = Color(hex: 0xFFB01F), goldDots = Color(hex: 0xF08A12)
    static let numberDots = Color(hex: 0xA9ACB8), bubbleDots = Color(hex: 0xD9D6CE)
    /// The flame of the days in a row, from `buttonTop`.
    static let flameLow = Color(hex: 0xFF8A3C)
    /// The widgets of the Home Screen; with the dark phone, `nightPage`.
    static let widgetSky = Color(hex: 0x1767DE)
    /// Slo's day colours, multiplied by this, are those of her evening.
    static let eveningOverDay = Color(hex: 0xFCE6CD)
    /// No Jolly left, no days in a row.
    static let grey = Color(hex: 0x8E8A93), greyCard = Color(hex: 0x6B6773), greyStar = Color(hex: 0xD9D5DE)
    /// Outside the black edge at night, when black on the dark meadow is lost.
    static let thread = Color(hex: 0xC9D1EA)
    /// The button (T-041 M4): red from top to bottom, its dots, pressed; then switched off, plate and letters.
    static let buttonTop = Color(hex: 0xF0372B), buttonLow = Color(hex: 0xCF1C14), buttonDots = Color(hex: 0x9E0F0A), buttonDown = Color(hex: 0xB5160F)
    static let buttonOff = Color(hex: 0xC9C4BB), buttonOffText = Color(hex: 0x6B6660)
    /// The pennant of a day not taken.
    static let limp = Color(hex: 0xF4F0E8)
    static let dayPage = Color(hex: 0xFFF6E3), nightPage = Color(hex: 0x1B2C50)
    /// The panels of «Il tuo 2026» (T-086): the sky from above, its dots and its rays, the ground and its dots.
    struct Wrap { let high, low, dots, rays, ground, groundDots: Color }
    static let wrapNight = Wrap(high: Color(hex: 0x0A1238), low: Color(hex: 0x3A4C9A), dots: Color(hex: 0x141C52), rays: Color(hex: 0x7F93E0, opacity: 0.1),
                                ground: Color(hex: 0x1C2F68), groundDots: Color(hex: 0x101C4A))
    static let wrapViolet = Wrap(high: Color(hex: 0x6A35D8), low: Color(hex: 0xA590FF), dots: Color(hex: 0x4A1FA8), rays: Color(hex: 0xFFFFFF, opacity: 0.1),
                                 ground: Color(hex: 0x3A1A8C), groundDots: Color(hex: 0x280E68))
    static let wrapBlue = Wrap(high: Color(hex: 0x101C50), low: Color(hex: 0x2C4C98), dots: Color(hex: 0x0C1540), rays: Color(hex: 0x91AEFF, opacity: 0.12),
                               ground: Color(hex: 0x15265A), groundDots: Color(hex: 0x0B1540))
    static let wrapPink = Wrap(high: Color(hex: 0xD02C86), low: Color(hex: 0xFF7CC4), dots: Color(hex: 0x9C1560), rays: Color(hex: 0xFFFFFF, opacity: 0.12),
                               ground: Color(hex: 0x8C1258), groundDots: Color(hex: 0x660A3E))
    static let wrapStar = Color(hex: 0xE7EEFF), wrapRing = Color(hex: 0xFFF8E0)
    /// Behind the clock and the battery.
    static let shade = Color(hex: 0x051233)

    /// Over what is drawn by the app and stands in the painted world.
    static let eveningTint = Color(hex: 0xE07A4A, opacity: 0.2), nightTint = Color(hex: 0x16255C, opacity: 0.5)

    struct Meadow { let near, far, dots, road: Color }
    static func meadow(_ light: SloLight) -> Meadow {
        switch light {
        case .day: Meadow(near: Color(hex: 0x7DBE66), far: Color(hex: 0x5FA355), dots: Color(hex: 0x3E7F42), road: Color(hex: 0xFFF3DA))
        case .evening: Meadow(near: Color(hex: 0x9BA05C), far: Color(hex: 0x7A834E), dots: Color(hex: 0x535C3A), road: Color(hex: 0xFFE9C9))
        case .night: Meadow(near: Color(hex: 0x2B4470), far: Color(hex: 0x20345C), dots: Color(hex: 0x15244A), road: Color(hex: 0xC9D1EA))
        }
    }

    /// The meadow of the Home, under the hours of the day (T-068), and the hours: `capsule` from its foot to its top, `ring` around the hour
    /// of now; `still` an hour without steps, `unknown` one to come or not read.
    struct Field {
        let top, middle, low, hillHigh, hillLow, dots, rays: Color
        let still, stillEdge, unknown, label, ring: Color
        let capsule: [Gradient.Stop]
    }
    static func field(_ light: SloLight) -> Field {
        switch light {
        case .day: Field(top: Color(hex: 0xAFE47E), middle: Color(hex: 0x7FCB67), low: Color(hex: 0x60B55E), hillHigh: Color(hex: 0x8FD571, opacity: 0.55),
                         hillLow: Color(hex: 0x6CBC5E, opacity: 0.5), dots: Color(hex: 0x3E7F42, opacity: 0.2), rays: Color(hex: 0x3F8B45, opacity: 0.5),
                         still: Color(hex: 0xFFF9DD), stillEdge: Color(hex: 0x2E5B34), unknown: Color(hex: 0x4F6B55), label: Color(hex: 0x173A22),
                         ring: Color(hex: 0xFFFBEA), capsule: sunny)
        // the olive of its meadow
        case .evening: Field(top: Color(hex: 0xBDBF72), middle: Color(hex: 0x9BA05C), low: Color(hex: 0x7A834E), hillHigh: Color(hex: 0xACB069, opacity: 0.55),
                             hillLow: Color(hex: 0x858E53, opacity: 0.5), dots: Color(hex: 0x535C3A, opacity: 0.2), rays: Color(hex: 0x5F683C, opacity: 0.5),
                             still: Color(hex: 0xFFF9DD), stillEdge: Color(hex: 0x4A4F2B), unknown: Color(hex: 0x5A5F42), label: Color(hex: 0x2A2D16),
                             ring: Color(hex: 0xFFFBEA), capsule: sunny)
        case .night: Field(top: Color(hex: 0x2B4676), middle: Color(hex: 0x15265A), low: Color(hex: 0x0B1540), hillHigh: Color(hex: 0x24396F, opacity: 0.55),
                           hillLow: Color(hex: 0x13214F, opacity: 0.5), dots: Color(hex: 0x4C66A8, opacity: 0.2), rays: Color(hex: 0x4564B0, opacity: 0.5),
                           still: Color(hex: 0xECF5FF), stillEdge: Color(hex: 0x7F93C4), unknown: Color(hex: 0x6A7591), label: Color(hex: 0xE7EEFF),
                           ring: Color(hex: 0xFFF8E0), capsule: starry)
        }
    }
    private static let starry: [Gradient.Stop] = [
        .init(color: Color(hex: 0x81F8E6), location: 0), .init(color: Color(hex: 0x83E0F6), location: 0.16),
        .init(color: Color(hex: 0x91AEFF), location: 0.36), .init(color: Color(hex: 0xA590FF), location: 0.55),
        .init(color: Color(hex: 0xCD79FF), location: 0.75), .init(color: Color(hex: 0xFF5CB8), location: 1)]
    private static let sunny: [Gradient.Stop] = [
        .init(color: Color(hex: 0xFFF4A2), location: 0), .init(color: Color(hex: 0xFFEB72), location: 0.14), .init(color: Color(hex: 0xFFBB37), location: 0.36),
        .init(color: Color(hex: 0xFF8A2D), location: 0.62), .init(color: Color(hex: 0xFF6936), location: 0.84), .init(color: Color(hex: 0xFF573B), location: 1)]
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

/// The brand's letters for numbers, following «Larger Text», on lines as tall as the Designer's.
private struct AntonType: ViewModifier {
    @ScaledMetric private var size: CGFloat
    init(_ size: CGFloat, _ style: Font.TextStyle) { _size = ScaledMetric(wrappedValue: size, relativeTo: style) }
    func body(content: Content) -> some View { content.font(.custom("Anton-Regular", fixedSize: size)).padding(.vertical, -0.19 * size) }
}

extension View {
    func anton(_ size: CGFloat, relativeTo style: Font.TextStyle = .largeTitle) -> some View { modifier(AntonType(size, style)) }
}

/// Slo's words with the red parts («*1.200*»).
struct SloWords: View {
    let text: MarkedText
    @Environment(\.slo) private var c
    init(_ phrase: Phrase) { text = MarkedText(L10n.text(phrase)) }
    var body: some View {
        text.runs.reduce(Text("")) { text, run in
            text + Text(run.text).foregroundColor(run.red ? c.redText : c.ink)
        }
        .accessibilityLabel(LineRule.spoken(text.plain).replacingOccurrences(of: "\n", with: " "))
    }
}

// MARK: surfaces

extension ShapeStyle where Self == EllipticalGradient {
    static func sloPaper(_ c: SloPalette) -> EllipticalGradient {
        EllipticalGradient(stops: [.init(color: c.paperLight, location: 0), .init(color: c.paper, location: 0.6),
                                   .init(color: c.paperEdge, location: 1)],
                           center: UnitPoint(x: 0.3, y: 0.2), startRadiusFraction: 0, endRadiusFraction: 1.1)
    }
}

// MARK: drawings

