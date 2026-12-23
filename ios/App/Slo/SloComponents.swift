import SwiftUI
import StepTellerCore

// Components of Slo's style (`docs/design/T-039-neat-2.md` §4), used by every screen of the app.

enum Haptic { @MainActor static func light() { UIImpactFeedbackGenerator(style: .light).impactOccurred() } }

// MARK: paper

private struct PaperCard: ViewModifier {
    let radius: CGFloat
    let line: CGFloat
    @Environment(\.slo) private var c
    func body(content: Content) -> some View {
        let shape = RoundedRectangle(cornerRadius: radius, style: .continuous)
        content.background {
            shape.fill(.sloPaper(c)).overlay(shape.strokeBorder(c.ink, lineWidth: line)).compositingGroup()
                .shadow(color: .black.opacity(0.12), radius: 0, y: 4)
                .shadow(color: SloPalette.warmShadow, radius: 11, y: 10)
        }
    }
}

extension View {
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

struct BubbleTail: Shape {
    var closed: Bool
    func path(in r: CGRect) -> Path {
        var p = Path()
        p.move(to: CGPoint(x: 1, y: 0))
        p.addCurve(to: CGPoint(x: 2, y: 18), control1: CGPoint(x: 6, y: 8), control2: CGPoint(x: 4, y: 14))
        p.addCurve(to: CGPoint(x: 27, y: 0), control1: CGPoint(x: 12, y: 15), control2: CGPoint(x: 20, y: 9))
        if closed { p.closeSubpath() }
        return p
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
            .paperCard(radius)
            .overlay(alignment: .bottomLeading) {
                if let tail {
                    ZStack {
                        BubbleTail(closed: true).fill(c.paperEdge)
                        BubbleTail(closed: false).stroke(c.ink, style: StrokeStyle(lineWidth: 2.5, lineJoin: .round))
                        Rectangle().fill(c.paperEdge).frame(width: 23, height: 3).offset(x: -1.5, y: -10)
                    }
                    .frame(width: 30, height: 19)
                    .offset(x: tail, y: 17)
                    .accessibilityHidden(true)
                }
            }
    }
}

// MARK: buttons

/// Red glossy button on its black base. A second tap within 0.6 s is ignored: it could hit the control that takes the
/// place of the first one (seen in T-038).
struct RedButton: View {
    let title: String
    var height: CGFloat = 58
    let action: () -> Void
    @State private var last = Date.distantPast
    init(_ title: String, height: CGFloat = 58, action: @escaping () -> Void) {
        self.title = title; self.height = height; self.action = action
    }
    var body: some View {
        Button {
            guard Date().timeIntervalSince(last) > 0.6 else { return }
            last = Date()
            Haptic.light()
            action()
        } label: {
            Text(title).slo(20, .heavy, relativeTo: .title3).foregroundStyle(SloPalette.onRed)
                .multilineTextAlignment(.center).minimumScaleFactor(0.7)
                .padding(.horizontal, 18).padding(.vertical, 8)
                .frame(maxWidth: .infinity, minHeight: height)
        }
        .buttonStyle(GlossStyle(shape: RoundedRectangle(cornerRadius: height / 2, style: .continuous)))
    }
}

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

/// Drawings of the Home's two buttons: thin lines, round ends.
struct ThinDrawing: Shape {
    enum Kind { case bars, sliders }
    let kind: Kind
    func path(in r: CGRect) -> Path {
        var p = Path()
        let x = r.midX, y = r.midY
        switch kind {
        case .bars:
            for (dx, h) in [(-6.5, 8.0), (0, 16), (6.5, 11)] {
                p.move(to: CGPoint(x: x + dx, y: y + 8)); p.addLine(to: CGPoint(x: x + dx, y: y + 8 - h))
            }
        case .sliders:
            for (dy, knob) in [(-4.5, 3.5), (4.5, -3.5)] {
                p.move(to: CGPoint(x: x - 9, y: y + dy)); p.addLine(to: CGPoint(x: x + knob - 3, y: y + dy))
                p.addEllipse(in: CGRect(x: x + knob - 3, y: y + dy - 3, width: 6, height: 6))
                p.move(to: CGPoint(x: x + knob + 3, y: y + dy)); p.addLine(to: CGPoint(x: x + 9, y: y + dy))
            }
        }
        return p
    }
}

struct RoundButton: View {
    var symbol = ""
    var drawing: ThinDrawing.Kind?
    let label: String
    var size: CGFloat = 44
    let action: () -> Void
    var body: some View {
        Button { Haptic.light(); action() } label: {
            Group {
                if let drawing { ThinDrawing(kind: drawing).stroke(style: StrokeStyle(lineWidth: 2.6, lineCap: .round)) }
                else { Image(systemName: symbol).font(.system(size: size == 44 ? 18 : 20, weight: size == 44 ? .semibold : .heavy)) }
            }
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

/// Plate of the top bar (streak, Jolly): not a button.
struct Plate<Icon: View>: View {
    let text: String
    @ViewBuilder var icon: () -> Icon
    @Environment(\.slo) private var c
    var body: some View {
        HStack(spacing: 6) {
            icon()
            Text(text).slo(16, .bold, relativeTo: .callout).monospacedDigit().lineLimit(1).foregroundStyle(c.ink)
        }
        .padding(.leading, 9).padding(.trailing, 13)
        .frame(minHeight: 36)
        .background {
            let shape = RoundedRectangle(cornerRadius: 18, style: .continuous)
            shape.fill(LinearGradient(colors: [c.paperLight, c.paperEdge], startPoint: .top, endPoint: .bottom))
                .overlay(shape.strokeBorder(c.ink, lineWidth: 2))
        }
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

// MARK: the day's bar

struct DayBar: View {
    let progress: Double
    let stops: [(fraction: Double, taken: Bool)]
    let done: Bool
    @Environment(\.slo) private var c
    @Environment(\.accessibilityReduceMotion) private var still
    var body: some View {
        GeometryReader { g in
            let w = g.size.width - 16
            Capsule().fill(c.empty)
                .overlay(alignment: .leading) {
                    Rectangle().fill(LinearGradient(colors: [SloPalette.barTop, SloPalette.barLow], startPoint: .top, endPoint: .bottom))
                        .frame(width: max(0, w * min(1, progress)))
                }
                .clipShape(Capsule())
                .overlay(Capsule().strokeBorder(c.ink, lineWidth: 2.5))
                .frame(width: w, height: 14).offset(y: 9)
            ForEach(stops.indices, id: \.self) { i in
                Group {
                    if stops[i].taken { Circle().fill(.sloGloss).overlay(Circle().strokeBorder(c.ink, lineWidth: 2.5)) } else { Knob(size: 18) }
                }
                .frame(width: 18, height: 18)
                .offset(x: w * stops[i].fraction - 9, y: 7)
            }
            // the pole stands 4 past the end of the bar
            WorldObject(name: done ? "gagliardetto_rosso" : "gagliardetto_bianco", height: 28).offset(x: w, y: -4)
        }
        .frame(height: 26)
        .animation(still ? nil : .easeOut(duration: 0.5), value: progress)
        .accessibilityHidden(true)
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
