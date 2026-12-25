import SwiftUI
import StepTellerCore

// Components of Slo's style (`docs/design/T-039-neat-2.md` §4), used by every screen of the app.

@MainActor
enum Haptic {
    static func light() { UIImpactFeedbackGenerator(style: .light).impactOccurred() }
    static func success() { UINotificationFeedbackGenerator().notificationOccurred(.success) }
}

// MARK: paper

/// Card of the comic style (T-041 M4): straight, a black edge and a hard shadow.
private struct PaperCard: ViewModifier {
    @Environment(\.slo) private var c
    func body(content: Content) -> some View {
        content.background { PaperPlate(shape: RoundedRectangle(cornerRadius: 12, style: .continuous), fill: c.card) }
    }
}

/// Anything with a black edge on its hard shadow.
struct PaperPlate<S: InsettableShape, F: ShapeStyle>: View {
    let shape: S
    let fill: F
    var line: CGFloat = 2.6
    var drop: CGFloat = 3
    @Environment(\.slo) private var c
    var body: some View {
        ZStack {
            shape.fill(c.ink).offset(y: drop)
            shape.fill(fill).overlay(shape.strokeBorder(c.ink, lineWidth: line))
        }
    }
}

extension View {
    fileprivate func paperShadow() -> some View {
        compositingGroup()
            .shadow(color: .black.opacity(0.12), radius: 0, y: 4)
            .shadow(color: SloPalette.warmShadow, radius: 11, y: 10)
    }
    func paperCard() -> some View { modifier(PaperCard()) }
}

/// A small sign drawn around the middle of its box, with the pen's commands.
struct Sign: Shape {
    let drawing: String
    static let back = "M4,-8 L-4,0 L4,8", minus = "M-8,0 H8", plus = "M-8,0 H8 M0,-8 V8", next = "M-7,0 H7 M1,-6 L7,0 L1,6"
    static let left = "M3,-6 L-3,0 L3,6", right = "M-3,-6 L3,0 L-3,6", down = "M-6,-3 L0,3 L6,-3", up = "M-6,3 L0,-3 L6,3"
    static let out = "M-5,5 L5,-5 M-3,-5 H5 V3", share = "M0,4 V-8 M-4,-4 L0,-8 L4,-4 M-7,-1 V8 H7 V-1", take = "M0,-8 V4 M-4,0 L0,4 L4,0 M-7,-1 V8 H7 V-1"
    func path(in r: CGRect) -> Path { Path(CGPath.drawing(drawing)).offsetBy(dx: r.midX, dy: r.midY) }
}
extension Sign {
    /// In ink, `line` thick.
    func ink(_ line: CGFloat = 2.8, _ color: Color = Comic.ink) -> some View {
        stroke(color, style: StrokeStyle(lineWidth: line, lineCap: .round, lineJoin: .round)).accessibilityHidden(true)
    }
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
        .padding(.horizontal, 2.6)
        .accessibilityHidden(true)
    }
}

// MARK: whole words

/// A text always whole (T-051): as tall as it needs, never with dots; with very large letters, where its longest word is wider than the room,
/// all of it is a little smaller instead of breaking the word.
struct WholeText: View {
    let text: String
    let weight: Font.Weight
    let size: CGFloat, style: Font.TextStyle
    @ScaledMetric private var scaled: CGFloat
    @Environment(\.dynamicTypeSize) private var type
    init(_ text: String, _ size: CGFloat, _ weight: Font.Weight, relativeTo style: Font.TextStyle = .body) {
        self.text = text; self.weight = weight; self.size = size; self.style = style
        _scaled = ScaledMetric(wrappedValue: size, relativeTo: style)
    }
    var body: some View {
        if type.isAccessibilitySize {
            let word = longest
            // the first whose longest word fits
            ViewThatFits(in: .horizontal) {
                ForEach([1, 0.94, 0.88, 0.82, 0.76, 0.7, 0.64, 0.58, 0.5], id: \.self) { part in
                    Text(text).slo(size * part, weight, relativeTo: style).fixedSize(horizontal: false, vertical: true)
                        .frame(idealWidth: (word * part).rounded(.up))
                }
            }
        } else {
            Text(text).slo(size, weight, relativeTo: style).fixedSize(horizontal: false, vertical: true)
        }
    }
    /// Measured in the heaviest letters used.
    private var longest: CGFloat {
        let system = UIFont.systemFont(ofSize: scaled, weight: .heavy)
        let font = UIFont(descriptor: system.fontDescriptor.withDesign(.rounded) ?? system.fontDescriptor, size: scaled)
        return LineRule.pieces(text).map { ($0 as NSString).size(withAttributes: [.font: font]).width }.max() ?? 0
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

/// Round control on its hard shadow: paper, or red for the arrow of the introduction.
struct RoundStyle: ButtonStyle {
    var red = false
    @Environment(\.accessibilityReduceMotion) private var still
    func makeBody(configuration: Configuration) -> some View {
        let down = configuration.isPressed
        configuration.label
            .background { Circle().fill(red ? Comic.redLow : Comic.white).overlay(Circle().stroke(Comic.ink, lineWidth: 2.8)).frame(width: 42, height: 42) }
            .offset(y: down && !still ? 2.5 : 0)
            .background { Circle().fill(Comic.ink).frame(width: 44.8, height: 44.8).offset(y: 3.5) }
            .opacity(down && still ? 0.7 : 1)
            .animation(down ? .easeOut(duration: 0.08) : .spring(duration: 0.25, bounce: 0.3), value: down)
    }
}

struct RoundButton: View {
    let sign: String
    let label: String
    var red = false
    let action: () -> Void
    var body: some View {
        Button { Haptic.light(); action() } label: {
            Sign(drawing: sign).ink(red ? 3.6 : 3.8, red ? Comic.white : Comic.ink).frame(width: 48, height: 48).contentShape(Rectangle())
        }
        .buttonStyle(RoundStyle(red: red))
        .accessibilityLabel(label)
    }
}

/// A number to choose: a small plate, red when it is the one.
struct NumberChip: View {
    let title: String
    let on: Bool
    let action: () -> Void
    @Environment(\.slo) private var c
    var body: some View {
        Button { Haptic.light(); action() } label: {
            Text(title).anton(19).foregroundStyle(on ? Comic.white : c.ink).lineLimit(1).minimumScaleFactor(0.6)
                .padding(.horizontal, 6).frame(maxWidth: .infinity, minHeight: 44)
        }
        .buttonStyle(ChipStyle(fill: on ? AnyShapeStyle(Comic.redLow) : AnyShapeStyle(c.paperLight)))
        .accessibilityAddTraits(on ? [.isSelected] : [])
    }
    private struct ChipStyle: ButtonStyle {
        let fill: AnyShapeStyle
        func makeBody(configuration: Configuration) -> some View {
            configuration.label.background { PaperPlate(shape: RoundedRectangle(cornerRadius: 10, style: .continuous), fill: fill) }
                .opacity(configuration.isPressed ? 0.7 : 1).contentShape(Rectangle())
        }
    }
}

// MARK: controls

struct SloToggle: ToggleStyle {
    @Environment(\.slo) private var c
    @Environment(\.accessibilityReduceMotion) private var still
    func makeBody(configuration: Configuration) -> some View {
        let on = configuration.isOn, shape = RoundedRectangle(cornerRadius: 9, style: .continuous)
        return Button { Haptic.light(); configuration.isOn.toggle() } label: {
            HStack(spacing: 12) {
                configuration.label.frame(maxWidth: .infinity, alignment: .leading)
                shape.fill(on ? Comic.redLow : c.empty)
                    .overlay(shape.stroke(c.ink, lineWidth: 2.8))
                    // the tick is for who does not see the colour
                    .overlay(alignment: .leading) { Sign(drawing: "M-5.500,0 L-1.500,4.500 L5.500,-4.500").ink(3, Comic.white).frame(width: 27, height: 29).opacity(on ? 1 : 0) }
                    .overlay(alignment: on ? .trailing : .leading) {
                        RoundedRectangle(cornerRadius: 6.5, style: .continuous).fill(Comic.white)
                            .overlay(RoundedRectangle(cornerRadius: 6.5, style: .continuous).stroke(c.ink, lineWidth: 2.6)).frame(width: 23, height: 23).padding(3)
                            .id(still ? on : false).transition(.opacity)
                    }
                    .frame(width: 52, height: 29).padding(1.4)
            }
            .contentShape(Rectangle())
        }
        .buttonStyle(.plain)
        .animation(still ? .easeInOut(duration: 0.2) : .spring(duration: 0.25, bounce: 0.25), value: on)
        .accessibilityRepresentation { Toggle(isOn: configuration.$isOn) { configuration.label } }
    }
}

/// A choice: a row with a circle, red inside when chosen.
struct ChoiceRow: View {
    let title: String
    var detail: String?
    /// As tall as the row should be, at least.
    var least: CGFloat = 51
    let on: Bool
    let action: () -> Void
    @Environment(\.slo) private var c
    @Environment(\.accessibilityReduceMotion) private var still
    var body: some View {
        Button { Haptic.light(); action() } label: {
            HStack(spacing: 12) {
                Circle().fill(Comic.white).overlay(Circle().strokeBorder(c.ink, lineWidth: 2.8)).frame(width: 25, height: 25)
                    .overlay { if on { Circle().fill(Comic.redLow).frame(width: 12, height: 12).transition(still ? .opacity : .scale) } }
                VStack(alignment: .leading, spacing: 0) {
                    WholeText(title, 17, on ? .heavy : .semibold).foregroundStyle(c.ink)
                    if let detail { WholeText(detail, 14, .medium, relativeTo: .footnote).foregroundStyle(c.muted) }
                }
                .multilineTextAlignment(.leading)
                Spacer(minLength: 0)
            }
            .padding(.horizontal, 15).padding(.vertical, 6)
            // as tall as its words: a list asks for less and they would come out of the row
            .frame(minHeight: least).fixedSize(horizontal: false, vertical: true)
            .contentShape(Rectangle())
        }
        .buttonStyle(.plain)
        .animation(still ? .easeInOut(duration: 0.2) : .spring(duration: 0.25, bounce: 0.4), value: on)
        .accessibilityAddTraits(on ? [.isSelected] : [])
    }
}

/// The red plate under what is chosen, four crooked corners.
struct CrookedPlate: Shape {
    func path(in r: CGRect) -> Path {
        func p(_ x: CGFloat, _ y: CGFloat) -> CGPoint { CGPoint(x: r.minX + x * r.width, y: r.minY + y * r.height) }
        return Path { $0.addLines([p(0.02, 0.06), p(0.99, 0.03), p(0.96, 0.97), p(0.01, 0.97)]); $0.closeSubpath() }
    }
}

/// Tabs; with accessibility text sizes a column of choices.
struct SloTabs<Value: Hashable>: View {
    let items: [(Value, String)]
    @Binding var selection: Value
    @Environment(\.slo) private var c
    @Environment(\.dynamicTypeSize) private var type
    @Environment(\.accessibilityReduceMotion) private var still
    @Namespace private var space
    var body: some View {
        if type.isAccessibilitySize {
            VStack(spacing: 0) {
                ForEach(items.indices, id: \.self) { i in
                    if i > 0 { DashedLine() }
                    ChoiceRow(title: items[i].1, on: selection == items[i].0) { selection = items[i].0 }
                }
            }
            .paperCard()
        } else {
            HStack(spacing: 0) {
                ForEach(items, id: \.0) { item in
                    let on = selection == item.0
                    Button { Haptic.light(); withAnimation(.easeInOut(duration: still ? 0.2 : 0.25)) { selection = item.0 } } label: {
                        Text(item.1).slo(15, on ? .heavy : .bold, relativeTo: .subheadline).lineLimit(1).minimumScaleFactor(0.7)
                            .foregroundStyle(on ? Comic.white : c.ink)
                            .padding(.horizontal, 5)
                            .frame(maxWidth: .infinity, maxHeight: .infinity)
                            .background {
                                if on {
                                    let plate = CrookedPlate().fill(Comic.redLow).overlay(CrookedPlate().stroke(c.ink, style: StrokeStyle(lineWidth: 2.4, lineJoin: .round)))
                                    if still { plate.transition(.opacity) } else { plate.matchedGeometryEffect(id: "tab", in: space) }
                                }
                            }
                            .contentShape(Rectangle())
                    }
                    .buttonStyle(.plain)
                    .accessibilityAddTraits(on ? [.isSelected] : [])
                }
            }
            .padding(5)
            .frame(height: 44)
            .paperCard()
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
            HoldButton(sign: Sign.minus, label: minus) { step(-1) }
            Spacer(minLength: 8)
            middle()
            Spacer(minLength: 8)
            HoldButton(sign: Sign.plus, label: plus) { step(1) }
        }
        .padding(EdgeInsets(top: 8, leading: 12, bottom: 9, trailing: 12))
    }
}

struct HoldButton: View {
    let sign: String
    let label: String
    let action: () -> Void
    @State private var held = false
    @State private var repeating: Task<Void, Never>?
    /// Falls by itself also when the touch is taken away (the page scrolls, a call, Control Centre): `onEnded` does not come.
    @GestureState private var pressed = false
    @Environment(\.scenePhase) private var phase
    var body: some View {
        RoundButton(sign: sign, label: label) { if !held { action() }; held = false }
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
