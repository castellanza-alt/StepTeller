import SwiftUI
import StepTellerCore

// Components of Slo's style (`docs/design/T-039-neat-2.md` §4), used by every screen of the app.

@MainActor
enum Haptic {
    static func light() { UIImpactFeedbackGenerator(style: .light).impactOccurred() }
    static func success() { UINotificationFeedbackGenerator().notificationOccurred(.success) }
}

// MARK: paper

private struct PaperCard: ViewModifier {
    let radius: CGFloat
    let line: CGFloat
    @Environment(\.slo) private var c
    func body(content: Content) -> some View {
        let shape = RoundedRectangle(cornerRadius: radius, style: .continuous)
        content.background {
            shape.fill(.sloPaper(c)).overlay(shape.strokeBorder(c.ink, lineWidth: line)).paperShadow()
        }
    }
}

extension View {
    fileprivate func paperShadow() -> some View {
        compositingGroup()
            .shadow(color: .black.opacity(0.12), radius: 0, y: 4)
            .shadow(color: SloPalette.warmShadow, radius: 11, y: 10)
    }
    func paperCard(_ radius: CGFloat = 22, line: CGFloat = 2.5) -> some View { modifier(PaperCard(radius: radius, line: line)) }
}

/// Dashed line between the rows of a card.
struct DashedLine: View {
    @Environment(\.slo) private var c
    var body: some View {
        GeometryReader { g in
            Path { $0.move(to: CGPoint(x: 0, y: 1)); $0.addLine(to: CGPoint(x: g.size.width, y: 1)) }
                .stroke(c.dashes, style: StrokeStyle(lineWidth: 2, dash: [6, 5]))
        }
        .frame(height: 2)
        .padding(.horizontal, 3)
        .accessibilityHidden(true)
    }
}

// MARK: speech bubble

/// Bubble and tail in one outline. The tail hangs out of the rectangle: `tail` is its left edge.
struct BubbleShape: Shape {
    let radius: CGFloat, line: CGFloat
    var tail: CGFloat?
    func path(in r: CGRect) -> Path {
        let card = r.insetBy(dx: line / 2, dy: line / 2)
        let body = Path(roundedRect: card, cornerRadius: radius - line / 2, style: .continuous)
        guard let tail else { return body }
        func at(_ x: CGFloat, _ y: CGFloat) -> CGPoint { CGPoint(x: r.minX + tail + x, y: r.maxY - 2 + y) }
        var p = Path()
        p.move(to: at(1, -6))
        p.addLine(to: at(1, 0))
        p.addCurve(to: at(2, 18), control1: at(6, 8), control2: at(4, 14))
        p.addCurve(to: at(27, 0), control1: at(12, 15), control2: at(20, 9))
        p.addLine(to: at(27, -6))
        p.closeSubpath()
        return body.union(p)
    }
}

/// Paper with a tail towards Slo: `tail` is the tail's left edge from the bubble's.
struct Bubble<Content: View>: View {
    var radius: CGFloat = 24
    var tail: CGFloat?
    /// Narrower margins, for short screens.
    var tight = false
    @ViewBuilder var content: () -> Content
    @Environment(\.slo) private var c
    var body: some View {
        content()
            .padding(tight ? EdgeInsets(top: 11, leading: 15, bottom: 11, trailing: 15) : EdgeInsets(top: 13, leading: 18, bottom: 14, trailing: 18))
            .background {
                let shape = BubbleShape(radius: radius, line: 2.5, tail: tail)
                shape.fill(.sloPaper(c)).overlay(shape.stroke(c.ink, style: StrokeStyle(lineWidth: 2.5, lineJoin: .round))).paperShadow()
            }
    }
}

// MARK: buttons

/// The app's button: a crooked red plate on its hard shadow (T-041 M4). A second tap within 0.6 s is ignored: it could hit the
/// control that takes the place of the first one (seen in T-038).
struct RedButton: View {
    let title: String
    /// Without the shadow, in points of a 393-wide screen; `u` is how much larger this screen is.
    let height, u: CGFloat
    /// Paper instead of red.
    let secondary: Bool
    let action: () -> Void
    @State private var last = Date.distantPast
    @Environment(\.dynamicTypeSize) private var type
    @Environment(\.colorSchemeContrast) private var contrast
    init(_ title: String, height: CGFloat = 58, u: CGFloat = 1, secondary: Bool = false, action: @escaping () -> Void) {
        self.title = title; self.height = height; self.u = u; self.secondary = secondary; self.action = action
    }
    var body: some View {
        let plate = ButtonPlate(title: title, height: height, large: type.isAccessibilitySize, flat: contrast == .increased)
        Button {
            guard Date().timeIntervalSince(last) > 0.6 else { return }
            last = Date()
            Haptic.light()
            action()
        } label: {
            PlateBox(plate: plate, u: u) { Color.clear }.contentShape(Rectangle())
        }
        .buttonStyle(PlateStyle(plate: plate, u: u, secondary: secondary))
        .accessibilityLabel(title)          // the letters are drawn, and in capitals
    }
}

/// As wide as it can be, as tall as the letters ask, shadow included.
private struct PlateBox: Layout {
    let plate: ButtonPlate
    let u: CGFloat
    func sizeThatFits(proposal: ProposedViewSize, subviews: Subviews, cache: inout ()) -> CGSize {
        let width = proposal.width.flatMap { $0.isFinite ? $0 : nil } ?? 345 * u
        return CGSize(width: width, height: (plate.fit(width / u).height + ButtonPlate.shadow) * u)
    }
    func placeSubviews(in bounds: CGRect, proposal: ProposedViewSize, subviews: Subviews, cache: inout ()) {
        for view in subviews { view.place(at: bounds.origin, proposal: ProposedViewSize(bounds.size)) }
    }
}

private struct PlateStyle: ButtonStyle {
    let plate: ButtonPlate
    let u: CGFloat
    let secondary: Bool
    @Environment(\.isEnabled) private var enabled
    func makeBody(configuration: Configuration) -> some View {
        configuration.label.background { PlateFace(plate: plate, u: u, secondary: secondary, down: configuration.isPressed, enabled: enabled) }
    }
}

/// The looks one over the other, so that one fades into the next; the grey is always there, under the colour.
struct PlateFace: View {
    let plate: ButtonPlate
    let u: CGFloat
    let secondary, down, enabled: Bool
    @Environment(\.accessibilityReduceMotion) private var still
    var body: some View {
        ZStack {
            PlateLayer(plate: plate, u: u, look: nil).opacity(enabled ? 1 : 0)
            ZStack {
                PlateLayer(plate: plate, u: u, look: .off)
                PlateLayer(plate: plate, u: u, look: secondary ? .paper : .red).opacity(enabled ? 1 : 0)
                PlateLayer(plate: plate, u: u, look: secondary ? .paperDown : .redDown).opacity(enabled && down ? 1 : 0)
            }
            .offset(y: down && !still ? 5 * u : 0)
        }
        .animation(down ? .easeOut(duration: 0.08) : .spring(duration: 0.25, bounce: 0.3), value: down)
        .animation(.easeInOut(duration: 0.2), value: enabled)
        .allowsHitTesting(false)
        .accessibilityHidden(true)
    }
}

/// One drawing of the plate; without a look, what is under it. Ink goes out of the box: the canvas is larger.
private struct PlateLayer: View {
    let plate: ButtonPlate
    let u: CGFloat
    let look: ButtonPlate.Look?
    private static let margin: CGFloat = 32
    var body: some View {
        Canvas { context, size in
            context.withCGContext { cg in
                cg.scaleBy(x: u, y: u)
                cg.translateBy(x: Self.margin, y: Self.margin)
                let width = size.width / u - 2 * Self.margin
                if let look { plate.face(cg, width: width, look) } else { plate.base(cg, width: width) }
            }
        }
        .padding(-Self.margin * u)
    }
}

/// Red glossy control on its black base: the round arrow of the introduction.
struct GlossStyle<S: InsettableShape>: ButtonStyle {
    let shape: S
    @Environment(\.slo) private var c
    @Environment(\.accessibilityReduceMotion) private var still
    @Environment(\.isEnabled) private var enabled
    func makeBody(configuration: Configuration) -> some View {
        let down = configuration.isPressed
        configuration.label
            .background {
                shape.fill(.sloGloss)
                    .overlay {
                        GeometryReader { g in
                            Ellipse()
                                .fill(EllipticalGradient(colors: [.white.opacity(0.6), .white.opacity(0)]))
                                .frame(width: g.size.width * 0.3, height: g.size.height * 0.34)
                                .offset(x: g.size.width * 0.07, y: g.size.height * 0.08)
                        }
                    }
                    .overlay(shape.strokeBorder(c.ink, lineWidth: 2.5))
            }
            .offset(y: down && !still ? 3 : 0)
            .background { shape.fill(c.ink).offset(y: 4) }
            .contentShape(shape)
            .opacity(enabled ? (down && still ? 0.7 : 1) : 0.5)
            .animation(down ? .easeOut(duration: 0.08) : .spring(duration: 0.25, bounce: 0.3), value: down)
    }
}

/// Paper button on its black base (small, round, ±).
struct PaperStyle<S: InsettableShape>: ButtonStyle {
    let shape: S
    var line: CGFloat = 2.5
    var base: CGFloat = 2.5
    @Environment(\.slo) private var c
    @Environment(\.accessibilityReduceMotion) private var still
    func makeBody(configuration: Configuration) -> some View {
        let down = configuration.isPressed
        configuration.label
            .foregroundStyle(c.ink)
            .background {
                shape.fill(LinearGradient(colors: [c.paperLight, c.paperEdge], startPoint: .top, endPoint: .bottom))
                    .overlay(shape.strokeBorder(c.ink, lineWidth: line))
            }
            .offset(y: down && !still ? base * 0.8 : 0)
            .background { shape.fill(c.ink).offset(y: base) }
            .opacity(down && still ? 0.7 : 1)
            .animation(down ? .easeOut(duration: 0.08) : .spring(duration: 0.25, bounce: 0.3), value: down)
    }
}

struct RoundButton: View {
    var symbol = ""
    let label: String
    var size: CGFloat = 44
    let action: () -> Void
    var body: some View {
        Button { Haptic.light(); action() } label: {
            Image(systemName: symbol).font(.system(size: size == 44 ? 18 : 20, weight: size == 44 ? .semibold : .heavy))
                .frame(width: size, height: size).contentShape(Circle())
        }
        .buttonStyle(PaperStyle(shape: Circle(), base: size == 44 ? 2.5 : 3))
        .accessibilityLabel(label)
    }
}

struct SmallButton: View {
    let title: String
    var leading: String?
    var trailing: String?
    var wide = false
    let action: () -> Void
    var body: some View {
        Button { Haptic.light(); action() } label: {
            HStack(spacing: 5) {
                if let leading { Image(systemName: leading).font(.system(size: 14, weight: .bold)) }
                Text(title).slo(15, .bold, relativeTo: .subheadline).lineLimit(1)
                if let trailing { Image(systemName: trailing).font(.system(size: 14, weight: .bold)) }
            }
            .padding(.horizontal, 14)
            .frame(maxWidth: wide ? .infinity : nil, minHeight: 36)
        }
        .buttonStyle(PaperStyle(shape: RoundedRectangle(cornerRadius: 18, style: .continuous), line: 2))
        .padding(.vertical, 4).contentShape(Rectangle()).padding(.vertical, -4)
    }
}

// MARK: controls

struct SloToggle: ToggleStyle {
    @Environment(\.slo) private var c
    func makeBody(configuration: Configuration) -> some View {
        Button { Haptic.light(); configuration.isOn.toggle() } label: {
            HStack(spacing: 12) {
                configuration.label.frame(maxWidth: .infinity, alignment: .leading)
                Capsule()
                    .fill(configuration.isOn ? AnyShapeStyle(LinearGradient(colors: [SloPalette.glossLow, SloPalette.gloss], startPoint: .top, endPoint: .bottom))
                                             : AnyShapeStyle(c.empty))
                    .overlay(Capsule().strokeBorder(c.ink, lineWidth: 2.5))
                    .overlay(alignment: configuration.isOn ? .trailing : .leading) {
                        Knob(size: 25, line: 2).padding(3.5)
                    }
                    .frame(width: 54, height: 32)
            }
            .contentShape(Rectangle())
        }
        .buttonStyle(.plain)
        .animation(.spring(duration: 0.25, bounce: 0.25), value: configuration.isOn)
        .accessibilityRepresentation { Toggle(isOn: configuration.$isOn) { configuration.label } }
    }
}

struct Knob: View {
    let size: CGFloat
    var line: CGFloat = 2.5
    @Environment(\.slo) private var c
    var body: some View {
        Circle().fill(RadialGradient(colors: [SloPalette.knob, SloPalette.knobEdge], center: UnitPoint(x: 0.35, y: 0.3),
                                     startRadius: 0, endRadius: size * 0.8))
            .overlay(Circle().strokeBorder(c.ink, lineWidth: line)).frame(width: size, height: size)
    }
}

/// A choice: a row with a circle, red inside when chosen.
struct ChoiceRow: View {
    let title: String
    var detail: String?
    let on: Bool
    let action: () -> Void
    @Environment(\.slo) private var c
    var body: some View {
        Button { Haptic.light(); action() } label: {
            HStack(spacing: 13) {
                Knob(size: 26).overlay {
                    if on { Circle().fill(.sloGloss).frame(width: 14, height: 14).transition(.scale) }
                }
                VStack(alignment: .leading, spacing: 2) {
                    Text(title).slo(17, detail == nil ? .semibold : .heavy).foregroundStyle(c.ink)
                    if let detail { Text(detail).slo(14, .medium, relativeTo: .footnote).foregroundStyle(c.muted) }
                }
                Spacer(minLength: 0)
            }
            .padding(.horizontal, 16).padding(.vertical, 9)
            .frame(minHeight: 54)
            .contentShape(Rectangle())
        }
        .buttonStyle(.plain)
        .animation(.spring(duration: 0.25, bounce: 0.4), value: on)
        .accessibilityAddTraits(on ? [.isSelected] : [])
    }
}

/// Tabs; with accessibility text sizes a column of choices.
struct SloTabs<Value: Hashable>: View {
    let items: [(Value, String)]
    @Binding var selection: Value
    @Environment(\.slo) private var c
    @Environment(\.dynamicTypeSize) private var type
    @Namespace private var space
    var body: some View {
        if type.isAccessibilitySize {
            VStack(spacing: 0) {
                ForEach(items, id: \.0) { item in ChoiceRow(title: item.1, on: selection == item.0) { selection = item.0 } }
            }
            .paperCard()
        } else {
            HStack(spacing: 2) {
                ForEach(items, id: \.0) { item in
                    let on = selection == item.0
                    Button { Haptic.light(); withAnimation(.easeInOut(duration: 0.25)) { selection = item.0 } } label: {
                        Text(item.1).slo(15, .bold, relativeTo: .subheadline).lineLimit(1).minimumScaleFactor(0.7)
                            .foregroundStyle(on ? SloPalette.onRed : SloPalette.tabOff)
                            .padding(.horizontal, 4)
                            .frame(maxWidth: .infinity, maxHeight: .infinity)
                            .background {
                                if on {
                                    Capsule().fill(LinearGradient(colors: [SloPalette.gloss, SloPalette.glossLow], startPoint: .top, endPoint: .bottom))
                                        .matchedGeometryEffect(id: "tab", in: space)
                                }
                            }
                            .contentShape(Rectangle())
                    }
                    .buttonStyle(.plain)
                    .accessibilityAddTraits(on ? [.isSelected] : [])
                }
            }
            .padding(4.5)
            .frame(height: 44)
            .background(Capsule().fill(c.empty).overlay(Capsule().strokeBorder(c.ink, lineWidth: 2.5)))
        }
    }
}

/// − number +: a tap steps, holding repeats every 0.15 s after 0.4 s.
struct SloStepper<Middle: View>: View {
    let minus: String
    let plus: String
    let step: (Int) -> Void
    @ViewBuilder var middle: () -> Middle
    var body: some View {
        HStack {
            HoldButton(symbol: "minus", label: minus) { step(-1) }
            Spacer(minLength: 8)
            middle()
            Spacer(minLength: 8)
            HoldButton(symbol: "plus", label: plus) { step(1) }
        }
        .padding(EdgeInsets(top: 12, leading: 16, bottom: 14, trailing: 16))
    }
}

struct HoldButton: View {
    let symbol: String
    let label: String
    let action: () -> Void
    @State private var held = false
    @State private var repeating: Task<Void, Never>?
    /// Falls by itself also when the touch is taken away (the page scrolls, a call, Control Centre): `onEnded` does not come.
    @GestureState private var pressed = false
    @Environment(\.scenePhase) private var phase
    var body: some View {
        RoundButton(symbol: symbol, label: label, size: 48) { if !held { action() }; held = false }
            .simultaneousGesture(LongPressGesture(minimumDuration: 0.4).sequenced(before: DragGesture(minimumDistance: 0))
                .updating($pressed) { value, on, _ in
                    if case .second(true, _) = value { on = true }
                })
            .onChange(of: pressed) { _, now in if now { start() } else { stop() } }
            .onChange(of: phase) { _, now in if now != .active { stop() } }
            .onDisappear { stop() }
    }
    private func start() {
        guard repeating == nil else { return }
        held = true
        repeating = Task {
            while !Task.isCancelled { action(); Haptic.light(); try? await Task.sleep(for: .seconds(0.15)) }
        }
    }
    private func stop() {
        repeating?.cancel(); repeating = nil
        Task { try? await Task.sleep(for: .seconds(0.05)); held = false }
    }
}

// MARK: confetti

/// Paper confetti that fall once in 2.5 s (twelve, still, with Reduce Motion).
struct Confetti: UIViewRepresentable {
    let count: Int
    var still = false
    func makeUIView(context: Context) -> ConfettiView { ConfettiView(count: still ? 12 : count, still: still) }
    func updateUIView(_ view: ConfettiView, context: Context) {}

    final class ConfettiView: UIView {
        private let count: Int, still: Bool
        private var done = false
        init(count: Int, still: Bool) {
            self.count = count; self.still = still
            super.init(frame: .zero)
            isUserInteractionEnabled = false
            isAccessibilityElement = false
        }
        required init?(coder: NSCoder) { fatalError() }
        override func layoutSubviews() {
            guard !done, bounds.width > 0 else { return }
            done = true
            for i in 0..<count {
                let piece = CALayer()
                let round = i % 4 == 1
                piece.bounds = CGRect(x: 0, y: 0, width: round ? 10 : 9, height: round ? 10 : 14)
                piece.cornerRadius = round ? 5 : 3
                piece.backgroundColor = UIColor(SloPalette.confetti[i % SloPalette.confetti.count]).cgColor
                piece.borderColor = UIColor(SloPalette.inkColor).cgColor
                piece.borderWidth = 1.8
                let x = CGFloat.random(in: 0...bounds.width)
                piece.position = CGPoint(x: x, y: still ? .random(in: 0.05...0.45) * bounds.height : -30)
                piece.transform = CATransform3DMakeRotation(.random(in: 0...3), 0, 0, 1)
                layer.addSublayer(piece)
                guard !still else { continue }
                let time = Double.random(in: 1.6...2.5)
                let fall = CABasicAnimation(keyPath: "position.y")
                fall.fromValue = -CGFloat.random(in: 20...bounds.height * 0.5)
                fall.toValue = bounds.height + 30
                let sway = CABasicAnimation(keyPath: "position.x")
                sway.fromValue = x
                sway.toValue = x + .random(in: -60...60)
                let spin = CABasicAnimation(keyPath: "transform.rotation.z")
                spin.byValue = Double.random(in: -9...9)
                let all = CAAnimationGroup()
                all.animations = [fall, sway, spin]
                all.duration = time
                all.timingFunction = CAMediaTimingFunction(controlPoints: 0.3, 0.2, 0.8, 0.9)
                piece.add(all, forKey: "fall")
            }
        }
    }
}
