import Observation
import StepTellerCore
import SwiftUI

/// Full-screen page of the comic (T-041 M4-3, M4-4): the painted head with its gold plate scrolls away with the page.
/// Nothing grows with the phone: only the widths change, and the head goes up or down with the safe area.
struct SloPage<Head: View, Content: View>: View {
    let title: String
    /// The picture at the top: `storico`, `impostazioni`.
    let art: String
    /// In the measures of a 59-high safe area: bottom of the picture, middle of the title, start of the content.
    let picture, plate, start: CGFloat
    /// Piece of the page to bring to the middle (a field being written, above the keyboard).
    var showing: String?
    let onBack: () -> Void
    /// Over the picture and under the title: in the same measures, the width is given.
    @ViewBuilder var head: (CGFloat) -> Head
    @ViewBuilder var content: () -> Content
    @Environment(\.slo) private var c
    @Environment(\.accessibilityReduceMotion) private var still
    @State private var scroll = PageScroll()
    @AccessibilityFocusState private var reading: Bool

    var body: some View {
        GeometryReader { geo in
            let top = geo.safeAreaInsets.top, width = geo.size.width, up = max(top - 59, -30)
            ScrollViewReader { reader in
                ScrollView {
                    ZStack(alignment: .topLeading) {
                        VStack(alignment: .leading, spacing: 0) { content() }
                            .padding(.horizontal, 16).padding(.top, start + up).padding(.bottom, 40)
                            .frame(width: width, alignment: .leading)
                        landscape(width, up)
                        SkyShade(safeTop: top)
                        name(width, up).accessibilitySortPriority(2)
                        // a tall bubble goes over the title
                        head(width).offset(y: up).accessibilitySortPriority(1)
                    }
                    .frame(width: width, alignment: .topLeading)
                    .onGeometryChange(for: CGFloat.self) { -$0.frame(in: .scrollView).minY } action: { scroll.moved(to: $0) }
                }
                .task(id: showing) {
                    guard let id = showing else { return }
                    try? await Task.sleep(for: .seconds(0.35))       // the keyboard is up
                    guard !Task.isCancelled else { return }
                    withAnimation(still ? nil : .easeInOut(duration: 0.25)) { reader.scrollTo(id, anchor: .center) }
                }
            }
            .defaultScrollAnchor(Self.debugScroll)
            .scrollIndicators(.hidden)
            .plainTopEdge()
            .scrollDismissesKeyboard(.interactively)
            .ignoresSafeArea(.container, edges: .top)
            .overlay(alignment: .top) { ClockCover(scroll: scroll, height: top) }
            .overlay(alignment: .bottom) { foot }
        }
        .background(c.page.ignoresSafeArea())
        .accessibilityAction(.escape) { onBack() }
        .onAppear { reading = true }
        .preference(key: ClockOnPage.self, value: scroll.away)
    }

    /// Debug only, for the screenshots: `-stepteller.debugScroll 0…1`.
    private static var debugScroll: UnitPoint? {
        #if DEBUG
        UserDefaults.standard.object(forKey: "stepteller.debugScroll").map { _ in UnitPoint(x: 0.5, y: UserDefaults.standard.double(forKey: "stepteller.debugScroll")) }
        #else
        nil
        #endif
    }

    private func landscape(_ width: CGFloat, _ up: CGFloat) -> some View {
        ZStack {
            if let image = PageArt.image(art, c.light) {
                Image(uiImage: image).id(c.light).transition(.opacity)
            }
        }
        .frame(width: width, height: picture + up, alignment: .bottom)
        .clipped()
        .allowsHitTesting(false).accessibilityHidden(true)
    }

    private func name(_ width: CGFloat, _ up: CGFloat) -> some View {
        ZStack(alignment: .topLeading) {
            ComicCanvas(area: CGRect(x: 40, y: plate - 40, width: width - 40, height: 110), u: 1) { [title, plate] cg in cg.pageTitle(title, 72, plate, most: width - 88) }
            Color.clear.frame(width: width - 88, height: 44).allowsHitTesting(false)
                .accessibilityElement().accessibilityLabel(title).accessibilityAddTraits(.isHeader).accessibilityFocused($reading)
                .offset(x: 72, y: plate)
            SignButton(sign: .back, label: L10n.text("page.back.vo"), center: CGPoint(x: 38, y: 82), u: 1, action: onBack)
        }
        .offset(y: up)
    }

    /// The page fades out over the home bar, and stays there behind the keyboard.
    private var foot: some View {
        GeometryReader { geo in
            let safe = geo.safeAreaInsets.bottom, solid = max(0, safe - 8)
            VStack(spacing: 0) {
                LinearGradient(colors: [c.page.opacity(0), c.page], startPoint: .top, endPoint: .bottom).frame(height: 26)
                c.page.frame(height: solid)
            }
            .offset(y: geo.size.height + safe - solid - 26)
        }
        .ignoresSafeArea(.keyboard)
        .allowsHitTesting(false).accessibilityHidden(true)
    }
}

/// How far the page has gone. Only who reads it is drawn again.
@MainActor @Observable
final class PageScroll {
    /// 0 with the head at its place, 1 when the page is under the clock.
    private(set) var cover: CGFloat = 0
    private(set) var away = false
    func moved(to y: CGFloat) {
        let new = min(1, max(0, y / 24))
        if new != cover { cover = new }
        if (new > 0.5) != away { away = new > 0.5 }
    }
}

/// The clock is on the page's own colour, and no more on the dark shade: `RootView` picks its colour.
struct ClockOnPage: PreferenceKey {
    static let defaultValue = false
    static func reduce(value: inout Bool, nextValue: () -> Bool) { value = value || nextValue() }
}

private struct ClockCover: View {
    let scroll: PageScroll
    let height: CGFloat
    @Environment(\.slo) private var c
    var body: some View {
        VStack(spacing: 0) {
            c.page.frame(height: height)
            LinearGradient(colors: [c.page, c.page.opacity(0)], startPoint: .top, endPoint: .bottom).frame(height: 12)
        }
        .opacity(scroll.cover)
        .ignoresSafeArea(.container, edges: .top)
        .allowsHitTesting(false).accessibilityHidden(true)
    }
}

/// The two heads, one light at a time: 440 × 266 and 440 × 142 points.
@MainActor
enum PageArt {
    private static var last: (name: String, image: UIImage)?
    static func image(_ name: String, _ light: SloLight) -> UIImage? {
        let file = "\(name)-\(light.rawValue)"
        if let last, last.name == file { return last.image }
        guard let url = Bundle.main.url(forResource: file, withExtension: "webp"), let data = try? Data(contentsOf: url),
              let image = UIImage(data: data, scale: 3) else { return nil }
        last = (file, image)
        return image
    }
}

struct SectionTitle: View {
    let text: String
    init(_ text: String) { self.text = text }
    @Environment(\.slo) private var c
    var body: some View {
        WholeText(text, 20, .heavy, relativeTo: .title3).foregroundStyle(c.onSky)
            .accessibilityAddTraits(.isHeader)
            .padding(.top, 24).padding(.bottom, 9).padding(.leading, 4)
    }
}

private extension View {
    /// Without the blur iOS 26 puts under the status bar.
    @ViewBuilder func plainTopEdge() -> some View {
        if #available(iOS 26.0, *) { scrollEdgeEffectHidden(true, for: .top) } else { self }
    }
}

/// Dark behind the clock and the battery, over any cloud.
struct SkyShade: View {
    let safeTop: CGFloat
    var u: CGFloat = 1
    var body: some View {
        let full = max(20, safeTop - 12), all = full + 46 * u
        return LinearGradient(stops: [.init(color: Comic.shade.opacity(0.58), location: 0), .init(color: Comic.shade.opacity(0.58), location: full / all),
                                      .init(color: Comic.shade.opacity(0), location: 1)], startPoint: .top, endPoint: .bottom)
            .frame(height: all).allowsHitTesting(false).accessibilityHidden(true)
    }
}

/// An ink blot with a white circle: History, Settings, back. Drawn smaller on small screens, never touched on less than 44 × 44.
struct SignButton: View {
    let sign: CGContext.RoundSign
    let label: String
    let center: CGPoint
    let u: CGFloat
    let action: () -> Void
    var body: some View {
        let side = max(44, 44 * u)
        Button { Haptic.light(); action() } label: { Color.clear.frame(width: side, height: side).contentShape(Rectangle()) }
            .buttonStyle(Style(sign: sign, u: u, side: side))
            .accessibilityLabel(label)
            .offset(x: center.x * u - side / 2, y: center.y * u - side / 2)
    }
    private struct Style: ButtonStyle {
        let sign: CGContext.RoundSign
        let u, side: CGFloat
        func makeBody(configuration: Configuration) -> some View {
            let down = configuration.isPressed
            configuration.label.background(alignment: .topLeading) {
                ComicCanvas(area: CGRect(x: -42, y: -42, width: 84, height: 84), u: u) { [sign] in $0.roundButton(sign, down: down) }.offset(x: side / 2, y: side / 2)
            }
        }
    }
}
