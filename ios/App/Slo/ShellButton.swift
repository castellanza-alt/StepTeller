import SwiftUI
import StepTellerCore

/// The red button as Slo's shell, planted in the meadow (T-040 §2, `guscio.json` of the Designer): the numbers here are those.
/// `busy`: the app is working, the shell does not answer but stays red; grey (`.disabled`) only when an answer is missing.
struct ShellButton: View {
    let title: String
    var busy = false
    let action: () -> Void
    /// A second tap within 0.6 s is ignored: it could hit the control that takes the place of the first one (T-038).
    /// Of all the shells: the one of the next screen can be touched from its first instant.
    @MainActor private static var last = Date.distantPast

    init(_ title: String, busy: Bool = false, action: @escaping () -> Void) {
        self.title = title; self.busy = busy; self.action = action
    }

    var body: some View {
        Button {
            guard !busy, Date().timeIntervalSince(Self.last) > 0.6 else { return }
            Self.last = Date()
            Haptic.light()
            action()
        } label: { Text(title) }
        .buttonStyle(ShellStyle(title: title))
        .allowsHitTesting(!busy)
        .accessibilityLabel(title)
        .accessibilityShowsLargeContentViewer { Text(title) }
    }
}

/// The place gives the size: 96 points high, 76 on a short screen.
private struct ShellStyle: ButtonStyle {
    let title: String
    func makeBody(configuration: Configuration) -> some View { ShellBody(title: title, down: configuration.isPressed) }
}

private struct ShellBody: View {
    let title: String
    let down: Bool
    @Environment(\.slo) private var c
    @Environment(\.isEnabled) private var enabled
    @Environment(\.accessibilityReduceMotion) private var still
    @Environment(\.shellGone) private var gone
    /// Seconds of the entrance, 0 to `Shell.rise`.
    @State private var entered = 0.0
    @State private var pressed = 0.0
    /// Its colours, 0 grey, 1 red: nil until it appears.
    @State private var lit: Double?
    /// Stretched while it comes up and when it lights up, then it settles.
    @State private var stretch = -0.2

    var body: some View {
        ShellArt(title: title, night: c.isNight, veil: still && down, seconds: still ? Shell.rise : entered, squash: still ? 0 : pressed + stretch,
                 lit: lit ?? (enabled ? 1 : 0), gone: still ? 0 : gone)
            .contentShape(Rectangle())
            .onAppear {
                lit = enabled ? 1 : 0
                withAnimation(.linear(duration: Shell.rise)) { entered = Shell.rise }
                withAnimation(.spring(duration: 0.3, bounce: 0.3).delay(Shell.rise)) { stretch = 0 }
            }
            .onChange(of: down) { _, down in
                withAnimation(down ? .easeOut(duration: 0.08) : .spring(duration: 0.35, bounce: 0.45)) { pressed = down ? 1 : 0 }
            }
            .onChange(of: enabled) { _, on in
                withAnimation(.easeInOut(duration: 0.2)) { lit = on ? 1 : 0 }
                guard on, !still else { return }
                stretch = -0.15
                Task { withAnimation(.spring(duration: 0.3, bounce: 0.3)) { stretch = 0 } }
            }
    }
}

// MARK: leaving

private extension EnvironmentValues {
    /// 0 in its place, 1 gone: seconds of the exit over `Shell.exit`.
    @Entry var shellGone = 0.0
}

private struct ShellExit: Transition {
    func body(content: Content, phase: TransitionPhase) -> some View {
        content.environment(\.shellGone, phase == .didDisappear ? 1 : 0)
            .animation(.linear(duration: Shell.exit), value: phase == .didDisappear)
    }
}

extension AnyTransition {
    /// The shell goes back under the meadow; with Reduce Motion it fades.
    static func shell(still: Bool) -> AnyTransition {
        still ? .opacity.animation(.easeInOut(duration: 0.2)) : AnyTransition(ShellExit())
    }
}

// MARK: drawing

/// Shape in the Designer's 345 × 96: x follows the width, y the height; lines, letters and grass do not.
private enum Shell {
    static let rise = 0.3, exit = 0.28
    static let size = CGSize(width: 345, height: 96)
    static let ground: CGFloat = 91, meadow: CGFloat = 95
    static let wider: CGFloat = 0.037, lower: CGFloat = 0.205
    static let words = CGRect(x: 62, y: 25, width: 220, height: 42)

    enum Step { case move(CGFloat, CGFloat), line(CGFloat, CGFloat), curve(CGFloat, CGFloat, CGFloat, CGFloat, CGFloat, CGFloat), close }

    static let dome: [Step] = [.move(16, 76), .curve(14, 32, 68, 3, 166, 2), .curve(286, 3, 332, 35, 329, 76), .close]
    static let rim: [Step] = [.move(10, 75), .curve(70, 69, 265, 70, 335, 75), .curve(341, 77, 340, 90, 328, 90),
                              .curve(255, 94, 80, 93, 18, 90), .curve(6, 90, 5, 77, 10, 75), .close]
    static let plates: [[Step]] = [
        [.move(52, 8), .line(64, 29), .line(50, 51), .line(60, 74)], [.move(50, 51), .line(12, 49)],
        [.move(64, 29), .line(104, 17.5), .line(111, 0)], [.move(104, 17.5), .line(232, 17), .line(238, 0)],
        [.move(232, 17), .line(278, 29), .line(293, 10)], [.move(278, 29), .line(294, 51), .line(283, 74)],
        [.move(294, 51), .line(333, 49)],
    ]
    static let shades: [(steps: [Step], light: Bool, alpha: Double)] = [
        ([.move(10, 80), .line(10, 49), .line(50, 51), .line(60, 80), .close], false, 0.13),
        ([.move(52, -2), .line(52, 8), .line(64, 29), .line(104, 17.5), .line(111, -2), .close], true, 0.13),
        ([.move(340, 80), .line(340, 49), .line(294, 51), .line(283, 80), .close], false, 0.15),
    ]
    static let notches: [[Step]] = [
        [.move(52, 73), .curve(50, 78, 49, 84, 48.5, 91)], [.move(106, 72), .curve(104.5, 78, 104, 85, 103.5, 92)],
        [.move(170, 71.5), .line(170, 92.5)], [.move(226, 72), .curve(227, 78, 227.5, 85, 228, 92)],
        [.move(284, 73), .curve(286, 78, 287, 84, 287.5, 91)],
    ]
    static let tufts: [(x: CGFloat, y: CGFloat, size: CGFloat)] = [(24, 95, 1.1), (36, 96, 0.85), (245, 96, 0.9), (313, 95.5, 1.1)]

    /// Three blades from (0, 0); pressed, the tips go out and down.
    static func tuft(open: CGFloat) -> [Path] {
        func blade(_ a: CGFloat, _ q1: CGPoint, _ tip: CGPoint, _ q2: CGPoint, _ b: CGFloat) -> Path {
            Path { p in
                p.move(to: CGPoint(x: a, y: 0)); p.addQuadCurve(to: tip, control: q1)
                p.addQuadCurve(to: CGPoint(x: b, y: 0), control: q2); p.closeSubpath()
            }
        }
        return [
            blade(-4.6, CGPoint(x: -5.2, y: -4.8), CGPoint(x: -7.6 - open, y: -8 + open), CGPoint(x: -3.5, y: -3.2), -0.6),
            blade(-2, CGPoint(x: -1.5, y: -7.2), CGPoint(x: 0.6, y: -12 + open), CGPoint(x: 1.9, y: -4.8), 2),
            blade(0.6, CGPoint(x: 2.2, y: -4.8), CGPoint(x: 8.6 + open, y: -8 + open), CGPoint(x: 7.2, y: -3.2), 4.6),
        ]
    }

    /// Part of a movement between two moments, 0…1.
    static func part(_ t: Double, _ from: Double, _ to: Double) -> Double { min(1, max(0, (t - from) / (to - from))) }
}

/// Where the shell is in one instant.
private struct ShellPose {
    let size: CGSize
    /// 0 at rest, 1 pressed, negative when stretched.
    let squash: CGFloat
    /// Still under the meadow, 1…0.
    let under: CGFloat

    var sx: CGFloat { size.width / Shell.size.width }
    var sy: CGFloat { size.height / Shell.size.height }
    var drop: CGFloat { under * Shell.meadow * sy }
    func x(_ v: CGFloat) -> CGFloat { (172.5 + (v - 172.5) * (1 + Shell.wider * squash)) * sx }
    func y(_ v: CGFloat) -> CGFloat { (Shell.ground - (Shell.ground - v) * (1 - Shell.lower * squash)) * sy + drop }
    /// The rim gets wider, not lower.
    func rimY(_ v: CGFloat) -> CGFloat { v * sy + drop }

    func path(_ steps: [Shell.Step], rim: Bool = false) -> Path {
        func pt(_ a: CGFloat, _ b: CGFloat) -> CGPoint { CGPoint(x: x(a), y: rim ? rimY(b) : y(b)) }
        return Path { p in
            for step in steps {
                switch step {
                case let .move(a, b): p.move(to: pt(a, b))
                case let .line(a, b): p.addLine(to: pt(a, b))
                case let .curve(a, b, c, d, e, f): p.addCurve(to: pt(e, f), control1: pt(a, b), control2: pt(c, d))
                case .close: p.closeSubpath()
                }
            }
        }
    }
}

private struct ShellArt: View, Animatable {
    let title: String
    let night: Bool
    /// Pressed with Reduce Motion.
    let veil: Bool
    var seconds: Double
    var squash: Double
    /// 0 off, 1 on.
    var lit: Double
    var gone: Double

    var animatableData: AnimatablePair<AnimatablePair<Double, Double>, AnimatablePair<Double, Double>> {
        get { .init(.init(seconds, squash), .init(lit, gone)) }
        set { seconds = newValue.first.first; squash = newValue.first.second; lit = newValue.second.first; gone = newValue.second.second }
    }

    /// Shadow and grass come out of the frame.
    private static let bleed: CGFloat = 16

    private var grown: Double { 0.3 + 0.7 * UnitCurve.easeOut.value(at: Shell.part(seconds, 0, 0.1)) }
    private var under: Double {
        let coming = 1 - UnitCurve.bezier(startControlPoint: UnitPoint(x: 0.2, y: 0.8), endControlPoint: UnitPoint(x: 0.3, y: 1)).value(at: Shell.part(seconds, 0.06, Shell.rise))
        return max(coming, UnitCurve.easeIn.value(at: Shell.part(gone * Shell.exit, 0, 0.18)))
    }

    var body: some View {
        GeometryReader { geo in
            let pose = ShellPose(size: geo.size, squash: squash, under: under)
            let meadow = Shell.meadow * pose.sy
            ZStack(alignment: .topLeading) {
                canvas(size: geo.size) { shadow($0, pose) }
                ZStack(alignment: .topLeading) {
                    canvas(size: geo.size) { ctx in
                        if lit < 1 { shell(ctx, pose, .off) }
                        if lit > 0 { ctx.drawLayer { $0.opacity = lit; $0.drawLayer { shell($0, pose, .on) } } }
                    }
                    words(pose)
                }
                // under this line it is still in the ground; always, or the shell would change layer as it lands
                .mask(alignment: .topLeading) { Rectangle().frame(width: geo.size.width + 60, height: meadow + 60).offset(x: -30, y: -60) }
                .opacity(under < 1 ? 1 : 0)                 // stretched, its top would already show
                canvas(size: geo.size) { grass($0, pose) }.opacity(1 - Shell.part(gone * Shell.exit, 0.18, Shell.exit))
            }
        }
    }

    private func canvas(size: CGSize, _ draw: @escaping (GraphicsContext) -> Void) -> some View {
        Canvas { ctx, _ in
            var ctx = ctx
            ctx.translateBy(x: Self.bleed, y: Self.bleed)
            draw(ctx)
        }
        .frame(width: size.width + 2 * Self.bleed, height: size.height + 2 * Self.bleed)
        .offset(x: -Self.bleed, y: -Self.bleed)
        .allowsHitTesting(false).accessibilityHidden(true)
    }

    private func shadow(_ ctx: GraphicsContext, _ pose: ShellPose) {
        let half = 170 * pose.sx * (1 + Shell.wider * squash) * (1 - under), y = 92 * pose.sy
        ctx.fill(Path(ellipseIn: CGRect(x: pose.x(172.5) - half, y: y - 6, width: 2 * half, height: 12)),
                 with: .color(night ? ShellColors.shadowNight : ShellColors.shadowDay))
    }

    private func shell(_ ctx: GraphicsContext, _ pose: ShellPose, _ colors: ShellColors) {
        let dome = pose.path(Shell.dome), rim = pose.path(Shell.rim, rim: true), w = pose.size.width, h = pose.size.height
        func line(_ width: CGFloat) -> StrokeStyle { StrokeStyle(lineWidth: width, lineCap: .round, lineJoin: .round) }
        ctx.drawLayer { inside in
            inside.clip(to: dome)
            // the light stays with the shell: the frame of the gradient goes up with it
            inside.drawLayer { g in
                g.translateBy(x: 0.36 * w, y: 0.12 * h + pose.drop)
                g.scaleBy(x: 0.72 * w, y: 0.92 * h)
                g.fill(Path(CGRect(x: -3, y: -3, width: 6, height: 6)),
                       with: .radialGradient(Gradient(stops: colors.dome), center: .zero, startRadius: 0, endRadius: 1))
            }
            for shade in Shell.shades {
                inside.fill(pose.path(shade.steps), with: .color((shade.light ? Color.white : .black).opacity(shade.alpha * colors.shades)))
            }
            if colors.shines {
                inside.drawLayer { g in
                    g.translateBy(x: pose.x(108), y: pose.y(13))
                    g.rotate(by: .degrees(-3))
                    g.scaleBy(x: 60 * pose.sx, y: 8.5 * pose.sy)
                    g.fill(Path(ellipseIn: CGRect(x: -1, y: -1, width: 2, height: 2)),
                           with: .radialGradient(Gradient(colors: [.white.opacity(0.62), .white.opacity(0)]), center: .zero, startRadius: 0, endRadius: 1))
                }
            }
            for plate in Shell.plates { inside.stroke(pose.path(plate), with: .color(colors.plates), style: line(2.1)) }
        }
        ctx.stroke(dome, with: .color(colors.edge), style: line(2.9))
        let box = rim.boundingRect
        ctx.fill(rim, with: .linearGradient(Gradient(colors: colors.rim), startPoint: CGPoint(x: 0, y: box.minY), endPoint: CGPoint(x: 0, y: box.maxY)))
        ctx.stroke(rim, with: .color(colors.edge), style: line(2.7))
        for notch in Shell.notches { ctx.stroke(pose.path(notch, rim: true), with: .color(colors.notches), style: line(1.7)) }
        if veil {
            ctx.fill(dome.union(rim), with: .color(.black.opacity(0.16)))
        }
    }

    private func grass(_ ctx: GraphicsContext, _ pose: ShellPose) {
        let blades = Shell.tuft(open: 3 * min(1, max(0, squash)))
        for tuft in Shell.tufts {
            var g = ctx
            g.translateBy(x: tuft.x * pose.sx, y: tuft.y * pose.sy)
            g.scaleBy(x: tuft.size * grown, y: tuft.size * grown)
            for blade in blades {
                g.fill(blade, with: .color(night ? ShellColors.grassNight : ShellColors.grassDay))
                g.stroke(blade, with: .color(SloPalette.inkColor), style: StrokeStyle(lineWidth: 1.5, lineJoin: .round))
            }
        }
    }

    /// It moves with the shell and is not squashed.
    private func words(_ pose: ShellPose) -> some View {
        let r = Shell.words
        return ZStack {
            ShellWords(title: title, short: pose.sy < 1).foregroundStyle(ShellColors.off.words).opacity(1 - lit)
            ShellWords(title: title, short: pose.sy < 1).foregroundStyle(ShellColors.on.words)
                .shadow(color: ShellColors.wordsShadow, radius: 0, y: 1.4).opacity(lit)
        }
        .dynamicTypeSize(...DynamicTypeSize.xxxLarge)
        .frame(width: r.width * pose.sx, height: r.height * pose.sy)
        .position(x: pose.x(r.midX), y: pose.y(r.midY))
    }
}

/// One line that gets smaller, then two; never dots. It follows «Larger Text» as long as it stays in the middle plate.
private struct ShellWords: View {
    let title: String
    let short: Bool
    @ScaledMetric(relativeTo: .title3) private var full: CGFloat = 22

    var body: some View {
        let least: CGFloat = short ? 15 : 17
        ViewThatFits {
            ForEach(Array(stride(from: max(full, least), to: least, by: -0.5)) + [least], id: \.self) { size in
                text(size).lineLimit(1).fixedSize()
            }
            text(short ? 14 : 17).lineLimit(2).minimumScaleFactor(0.8).multilineTextAlignment(.center)
        }
    }
    private func text(_ size: CGFloat) -> some View { Text(title).font(.system(size: size, weight: .heavy, design: .rounded).leading(.tight)) }
}
