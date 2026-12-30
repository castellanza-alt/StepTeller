import RiveRuntime
import StepTellerCore
import SwiftUI

/// First launch with Slo (T-037, T-041 M4-5): eight screens for a new user, five for who already uses NEAT (D-059),
/// one less where the language has nothing to ask about the gender (D-074), on the road
/// and with the Slo of the Home. Everything one reads or touches is native; the system prompts come from here, at their moment.
struct IntroView: View {
    let path: Onboarding.Path
    /// The launch screen is still fading: she waits for it.
    let launching: Bool
    let onFinish: () -> Void

    @Environment(StepsStore.self) private var store
    @Environment(\.slo) private var home
    @Environment(\.accessibilityReduceMotion) private var still
    @Environment(\.scenePhase) private var phase
    @Environment(\.dynamicTypeSize) private var type
    @Environment(\.colorSchemeContrast) private var contrast
    @AppStorage(Onboarding.healthAskedKey) private var healthAsked = false

    @State private var scene = IntroScene()
    @State private var remote = WorldRemote()
    @State private var screen: Int
    /// Steps of the screen that have come in (controls, ribbons…).
    @State private var beat = 0
    @State private var beats: Task<Void, Never>?
    /// From the loading of the close-up to its start.
    @State private var opening: Task<Void, Never>?
    @State private var talking: Task<Void, Never>?
    /// Slo's entrance in close-up is due or on screen (T-040): nothing over it but «Salta»; a touch takes it to its end.
    @State private var entering: Bool
    /// The entrance is still: the app is covered. `away`: it also went to the background, and the entrance starts again.
    @State private var frozen = false
    @State private var away = false
    /// The Slo of the road is there, and how long she takes to appear.
    @State private var present: Bool
    @State private var appears = 0.0
    @State private var name = ""
    @State private var address: Address?
    @State private var goal = 7_000
    @State private var average: Int?
    /// Steps of today, once Health may be read.
    @State private var walked = 0
    @State private var minutes = 20 * 60 + 30
    @State private var busy = false
    @State private var loaded = false
    /// As `launching`, for the tasks: they keep the view of when they began.
    @State private var launched = false
    /// Heights of the bubble, of the controls and of the button of each screen: from them comes where the road is.
    @State private var bubbles: [Page: CGFloat] = [:]
    @State private var panels: [Page: CGFloat] = [:]
    @State private var buttons: [Page: CGFloat] = [:]
    @State private var keyboard: CGFloat = 0
    /// The evening has fallen, on the reminder's screen.
    @State private var dusk = false
    /// She has set off, on the third screen: the hours grow with her.
    @State private var strolled = false
    /// She runs off the road at the last touch: everything else has gone.
    @State private var gone = false
    @State private var skipped = Date.distantPast
    @ScaledMetric private var letters: CGFloat = 17
    @FocusState private var typing: Bool
    @AccessibilityFocusState private var reading: Bool

    init(path: Onboarding.Path, startAt: Int? = nil, launching: Bool, onFinish: @escaping () -> Void) {
        self.path = path
        self.launching = launching
        self.onFinish = onFinish
        let first = startAt.flatMap { path.screens.contains($0) ? $0 : nil } ?? path.screens[0]
        _screen = State(initialValue: first)
        // known before the first frame, so that nobody shows before the entrance
        let enters = path != .replay && first == path.screens[0] && Onboarding.entranceDue
        _entering = State(initialValue: enters)
        _present = State(initialValue: !enters && !UIAccessibility.isReduceMotionEnabled)
    }

    /// Where each screen is along the road.
    private static let places: [Int: Double] = [3: 0.25, 4: 0.25, 5: 0.25, 8: 0.25, 6: 0.5]
    private var place: Double { Self.places[screen] ?? 0 }
    /// Her x, in points of a 393-wide screen: where the entrance leaves her.
    private static let x: CGFloat = 158
    /// How long she walks on the third screen.
    private static let stroll = 1.5

    /// Day or night: `slo-entrata.riv` has no evening. It falls on the reminder's screen only.
    private var light: SloLight { home.isNight ? .night : dusk ? .evening : .day }
    private var c: SloPalette { .of(home.isNight ? .night : .day, strong: contrast == .increased) }
    private var large: Bool { type.isAccessibilitySize }

    /// A screen, in the letters of now.
    private struct Page: Hashable { let screen: Int, type: DynamicTypeSize }
    private var page: Page { Page(screen: screen, type: type) }
    /// A height goes with its page: as tall as the one before it is still another, and SwiftUI tells only what changes.
    private struct Tall: Equatable { let page: Page, height: CGFloat }

    var body: some View {
        GeometryReader { geo in
            let l = layout(geo)
            ZStack(alignment: .topLeading) {
                world(l)
                SkyShade(safeTop: l.safeTop, u: l.u)
                meadow(l)
                entrance(l)
                interface(l)
            }
            .frame(width: l.size.width, height: l.size.height, alignment: .topLeading)
            .clipped()
            .ignoresSafeArea()
        }
        .ignoresSafeArea(.keyboard)
        .environment(\.slo, c)
        .onReceive(NotificationCenter.default.publisher(for: UIResponder.keyboardWillChangeFrameNotification)) { note in
            guard let end = note.userInfo?[UIResponder.keyboardFrameEndUserInfoKey] as? CGRect else { return }
            // the curve and the time of the keyboard
            withAnimation(still ? nil : .interpolatingSpring(mass: 3, stiffness: 1000, damping: 500, initialVelocity: 0)) {
                keyboard = max(0, UIScreen.main.bounds.height - end.minY)
            }
        }
        .dynamicTypeSize(...DynamicTypeSize.accessibility1)
        .onChange(of: launching, initial: true) { _, now in launched = !now }
        .task {
            guard !loaded else { return }
            loaded = true
            name = store.userName ?? ""
            address = store.hasAddress ? store.address : nil
            minutes = store.reminderMinutes
            open()
            if healthAsked { walked = await store.stepsSoFar() ?? 0 }
            #if DEBUG
            // opened here by `debugOnboarding 5`: as after the question about Health
            if screen == 5, let found = await store.usualSteps() { average = found; goal = suggested(found) }
            #endif
        }
        // iCloud may answer while the introduction is on screen
        .onChange(of: store.reminderMinutes) { _, now in minutes = now }
        .onChange(of: store.goal) { _, now in if screen <= 5, goal != now { restoredGoal() } }
        .onChange(of: goal) { _, _ in if screen == 5, !busy { remote.gesture(.nods) } }
        .onChange(of: home.isNight) { _, night in scene.set(night: night) }
        .onChange(of: still) { _, now in if now { endEntrance() } }
        .onReceive(NotificationCenter.default.publisher(for: UIAccessibility.voiceOverStatusDidChangeNotification)) { _ in
            if UIAccessibility.isVoiceOverRunning { endEntrance() }
        }
        // told by the app itself: `phase` may change only on return, when the app was already stopped
        .onReceive(NotificationCenter.default.publisher(for: UIApplication.willResignActiveNotification)) { _ in covered() }
        .onReceive(NotificationCenter.default.publisher(for: UIApplication.didEnterBackgroundNotification)) { _ in left() }
        .onReceive(NotificationCenter.default.publisher(for: UIApplication.didBecomeActiveNotification)) { _ in back() }
        .onDisappear { opening?.cancel(); beats?.cancel(); talking?.cancel(); scene.drop() }
    }

    // MARK: where things are

    /// From the bottom up (M4-5 §3): button, controls, meadow, her feet, the bubble. Points of the screen.
    private struct Layout {
        let size: CGSize, safeTop: CGFloat
        /// Top of the button; the controls; the white edge of the meadow on the left; her feet.
        var button: CGFloat = 0, controls: CGFloat = 0, edge: CGFloat = 0
        /// How large she is, and how far over the edge she stands.
        var k: CGFloat = 1, foot: CGFloat = 44
        /// Nothing over the bubble above this.
        var roof: CGFloat = 0

        var u: CGFloat { size.width / 393 }
        var short: Bool { safeTop < 30 }
        var base: CGFloat { size.height - 852 * u + (short ? 5 : -6) * u }
        /// How much the signs at the top go down with the safe area.
        var up: CGFloat { max(safeTop - 59, -34) }
        /// Between controls and button, over the controls, between her head and the bubble.
        var near: CGFloat { short ? 8 : 14 }
        var grass: CGFloat { short ? 16 : 18 }
        var gap: CGFloat { short ? 14 : 20 }
        /// The meadow without controls, and her feet there: the world is laid here, and goes up.
        var restEdge: CGFloat { base + 694 * u }
        var restFeet: CGFloat { restEdge - 44 * u }
        var feet: CGFloat { edge - foot * u }
        var bubble: CGFloat { feet - 187 * u * k - gap }
    }

    private func layout(_ geo: GeometryProxy) -> Layout {
        var l = Layout(size: CGSize(width: geo.size.width, height: geo.size.height + geo.safeAreaInsets.top + geo.safeAreaInsets.bottom), safeTop: geo.safeAreaInsets.top)
        let u = l.u, usual: CGFloat = (screen == 6 ? 120 : 64) * u, panel = panels[page] ?? Self.usual[screen] ?? 0
        // a taller button grows upwards
        l.button = l.base + (screen == 6 ? 700 : 762) * u - max(0, (buttons[page] ?? usual) - usual)
        let written = screen == 1 && keyboard > 0
        if written {
            l.controls = l.size.height - keyboard - 12 - panel
            l.edge = l.controls - 18
        } else if screen == 1 || panel == 0 {
            l.edge = l.restEdge
            l.controls = l.edge + 18
        } else {
            l.controls = l.button - l.near - panel
            l.edge = l.controls - l.grass
        }
        l.roof = written ? max(l.safeTop, 20) + 4 : 72 + l.up + 17
        let k = (l.feet - l.gap - (bubbles[page] ?? 0) - l.roof) / (187 * u)
        l.k = min(1, max(0.62, k))
        // very large letters: smaller still, and lower, before the words have to scroll
        let less = min(1, max(0, (0.62 - k) * 187 / (0.22 * 187 + 28)))
        l.k -= 0.22 * less
        l.foot -= 28 * less
        return l
    }
    /// Until they are measured.
    private static let usual: [Int: CGFloat] = [1: 60, 2: 176, 3: 136, 4: 72, 5: 140, 6: 138, 8: 149]
    /// The eighth comes in on the meadow that slides, and in large letters it is far from its usual height: what is measured slides too.
    private func measured(_ keep: () -> Void) {
        if screen == 8, !still { withAnimation(.easeInOut(duration: 0.4), keep) } else { keep() }
    }

    // MARK: world

    private func world(_ l: Layout) -> some View {
        var s = RoadWorld.Scene()
        s.light = light
        s.stops = [0.25, 0.5, 0.75]
        s.feet = l.restFeet
        s.top = l.safeTop - 59 * l.u
        s.moon = false
        s.forward = Self.x - RoadWorld.sloX
        s.size = l.k
        s.hidden = !present
        s.appears = appears
        // as in the Home that comes after
        let feast = store.feast()
        s.falls = feast?.falls ?? .snow
        s.wear = feast?.wear ?? .nothing
        s.backdrop = feast?.backdrop(language: L10n.language)
        s.start = place
        s.end = place
        s.still = still
        return RoadWorldView(scene: s, active: phase == .active && !frozen, remote: remote, onAway: { _ in }, onTouch: {}, onArrive: {})
            .offset(y: l.feet - l.restFeet)
            .animation(still ? nil : .easeInOut(duration: 0.4), value: screen)
            .allowsHitTesting(false).accessibilityHidden(true)
    }

    private func meadow(_ l: Layout) -> some View {
        ZStack {
            grass(c.isNight ? .night : .day, l.u)
            grass(.evening, l.u).opacity(dusk && !c.isNight ? 1 : 0).animation(.easeInOut(duration: still ? 0.3 : 0.8), value: dusk)
        }
        .offset(y: l.edge - 669 * l.u)
        .animation(still ? nil : .easeInOut(duration: 0.4), value: screen)
    }
    private func grass(_ light: SloLight, _ u: CGFloat) -> some View {
        ComicCanvas(area: CGRect(x: 0, y: 622, width: 393, height: 700), u: u) { [contrast, large] cg in
            cg.meadow(light, top: nil, dots: contrast != .increased && !large, bottom: 1330)
        }
    }

    /// The close-up ends with her feet at (158, 626) and her head 175 higher: larger and lower, she is the Slo of the road.
    private func entrance(_ l: Layout) -> some View {
        let z = 187.0 / 175 * l.u
        return ZStack {
            if let closeUp = scene.closeUp {
                IntroStage(view: closeUp, paused: !scene.running || frozen || phase == .background).id(ObjectIdentifier(closeUp))
                    .frame(width: 393 * z, height: 852 * z)
                    .offset(x: Self.x * l.u - 158 * z, y: l.restFeet - 626 * z)
            }
        }
        .frame(width: l.size.width, height: l.size.height, alignment: .topLeading)
        .allowsHitTesting(false).accessibilityHidden(true)
    }

    // MARK: interface

    private func interface(_ l: Layout) -> some View {
        ZStack(alignment: .topLeading) {
            // the entrance: a touch anywhere takes it to its end
            Color.clear.contentShape(Rectangle()).onTapGesture { endEntrance() }.allowsHitTesting(entering)
                .accessibilityElement().accessibilityLabel("Slo").accessibilityAddTraits(.isButton)
                .accessibilityAction { endEntrance() }.accessibilityHidden(!entering)
            header(l).accessibilitySortPriority(4)
            // nobody speaks before Slo is there
            if !entering, present, !gone {
                Group {
                    bubble(l).accessibilitySortPriority(3)
                    panel(l)
                        .onGeometryChange(for: Tall.self) { [page] in Tall(page: page, height: $0.size.height) } action: { tall in measured { panels[tall.page] = tall.height } }
                        .padding(.horizontal, 24)
                        .offset(y: l.controls)
                        .opacity(beat >= 1 ? 1 : 0).allowsHitTesting(beat >= 1 && !busy).accessibilityHidden(beat < 1)
                        .accessibilitySortPriority(2)
                        .id(screen)
                        .transition(.opacity)
                }
                .dynamicTypeSize(...largest(l))
                bottom(l)
            }
        }
        .animation(still ? nil : .easeInOut(duration: 0.4), value: screen)
    }

    private func header(_ l: Layout) -> some View {
        let red = path.dash(screen), all = path.dashes, size = min(letters, 26), written = screen == 1 && keyboard > 0
        // eight, on the narrowest screen, leave room for a long «Salta»
        let step: CGFloat = all > 7 && l.size.width < 350 ? 23 : 25
        return ZStack(alignment: .topLeading) {
            ComicCanvas(area: CGRect(x: 10, y: 62, width: CGFloat(all) * step + 15, height: 28), u: 1) { cg in
                for i in 0..<all {
                    let x: CGFloat = 20 + CGFloat(i) * step, end: CGFloat = x + step - 5
                    cg.ink(.polygon([CGPoint(x: x, y: 72), CGPoint(x: end, y: 72), CGPoint(x: end - 3, y: 81), CGPoint(x: x - 3, y: 81)]), i < red ? Comic.red : Comic.white, 2.4)
                }
            }
            Color.clear.frame(width: CGFloat(all) * step + 5, height: 24).allowsHitTesting(false).offset(x: 14, y: 64)
                .accessibilityElement().accessibilityLabel(L10n.plain(Phrase("first.page.vo", .number(red), .number(all))))
        }
        .frame(maxWidth: .infinity, alignment: .topLeading)
        .opacity(entering || !present ? 0 : 1)
        .overlay(alignment: .topTrailing) {
            if screen <= 2 {
                let title = L10n.text("first.skip")
                Button { skip() } label: {
                    ComicCanvas(area: CGRect(x: 0, y: 0, width: ComicType.width(title, size, rounded: true) + 8, height: size * 1.5), u: 1) { cg in
                        cg.letters(title, 4, size * 1.1, size, edge: 4, rounded: true)
                    }
                    .padding(.vertical, 12).padding(.leading, 20).padding(.trailing, 16).contentShape(Rectangle())
                }
                .buttonStyle(.plain).accessibilityLabel(title)
                .offset(y: 83 - size * 1.1 - 12)
            }
        }
        .offset(y: l.up)
        .opacity(written || gone ? 0 : 1).allowsHitTesting(!written && !gone && !busy)
    }

    // MARK: bubble

    private var announcement: Int { screen == 0 ? min(beat, 3) : 0 }

    /// The letters of the screen, up to the largest its bubble and its controls take. Screens 2 and 6 are the fullest, then 8.
    private func largest(_ l: Layout) -> DynamicTypeSize {
        switch screen {
        case 2, 6: l.short ? .xLarge : .xxxLarge
        case 8 where l.short: .xxxLarge
        default: .accessibility1
        }
    }

    /// Over her head, it grows upwards; when it has no more room the question stays and what is under it scrolls, in smaller letters only
    /// if two of its lines would not be seen.
    private func bubble(_ l: Layout) -> some View {
        let words = words(short: l.short)
        // over the far side of her head; with the hood, between the two horns
        let tip: CGFloat = store.feast()?.wear == .hood ? 13 : 27
        return ZStack(alignment: .bottomLeading) {
            if let words {
                // its whole height, whatever room there is
                Color.clear.frame(height: 0).overlay(alignment: .bottom) {
                    Bubble(tight: l.short) { words }.frame(width: max(1, l.size.width - 32)).fixedSize()
                        .onGeometryChange(for: Tall.self) { [page] in Tall(page: page, height: $0.size.height) } action: { tall in measured { bubbles[tall.page] = max(bubbles[tall.page] ?? 0, tall.height) } }
                }
                .hidden().accessibilityHidden(true).allowsHitTesting(false)
                Bubble(tail: (Self.x + tip * l.k) * l.u - 22, tight: l.short) {
                    ViewThatFits(in: .vertical) {
                        words.reading($reading)
                        ForEach([DynamicTypeSize.accessibility1, .xxxLarge, .xxLarge, .xLarge, .large, .medium, .small, .xSmall].filter { $0 <= min(type, largest(l)) }, id: \.self) { size in
                            ReadOn(words: words.reading($reading), tight: l.short).dynamicTypeSize(size)
                        }
                    }
                }
                .id("\(screen)-\(announcement)")
                .transition(still ? .opacity : .asymmetric(insertion: .scale(scale: 0.94, anchor: .bottom).combined(with: .opacity), removal: .opacity))
            }
        }
        .padding(.horizontal, 16)
        .frame(height: max(60, l.bubble - l.roof), alignment: .bottom)
        .offset(y: min(l.roof, l.bubble - 60))
    }

    private func words(short: Bool) -> BubbleWords? {
        switch screen {
        case 0:
            // the app speaks of itself, then she does
            if beat == 1 { return say(Phrase("first.new"), nil, short) }
            if beat == 2 { return say(Phrase("first.new.name"), nil, short) }
            guard beat >= 3 else { return nil }
            return say(Phrase("first.hello"), Phrase("first.hello.guide"), short, foot: Phrase("first.hello.kept"))
        case 1:
            return say(Phrase(path == .existing ? "first.name" : "first.name.hello"), Phrase("first.name.why"), short)
        case 2:
            return say(SloVoice.named(name, Phrase("first.address")) { Phrase("first.address.name", $0) }, Phrase("first.address.why"), short)
        case 3:
            return say(Phrase("first.road"), Phrase("first.road.how"), short)
        case 4:
            return say(Phrase("first.health"), Phrase("first.health.why"), short)
        case 5:
            if let average {
                return say(Phrase("first.goal.usual", .number(average), .number(suggested(average))), Phrase("first.goal.usual.why"), short)
            }
            return say(Phrase("first.goal"), Phrase("first.goal.why"), short)
        case 6:
            return say(Phrase("first.reminder"), Phrase("first.reminder.why"), short)
        case 8:
            return say(Phrase("first.streak"), Phrase("first.streak.why"), short, names: true)
        default:
            return say(SloVoice.ready(name: name, address: address ?? .neutral), SloVoice.readyRoad(goal: store.goal, steps: walked), short)
        }
    }

    private func say(_ title: Phrase, _ sub: Phrase?, _ short: Bool, foot: Phrase? = nil, names: Bool = false) -> BubbleWords {
        BubbleWords(title: title, sub: sub, foot: foot, short: short, names: names)
    }

    // MARK: controls

    @ViewBuilder private func panel(_ l: Layout) -> some View {
        switch screen {
        case 1:
            HStack(spacing: 8) {
                TextField("", text: $name, prompt: Text(L10n.text("set.name.field")).foregroundColor(c.ink.opacity(0.62)))
                    .environment(\.colorScheme, c.colorScheme)       // the keyboard with the light of the page, not with the clock
                    .slo(24, .heavy, relativeTo: .title2).foregroundStyle(c.ink).tint(c.redText)
                    .textContentType(.givenName).textInputAutocapitalization(.words).autocorrectionDisabled()
                    .submitLabel(.done).focused($typing)
                    .onSubmit { answerName() }
                    .accessibilityLabel(L10n.plain("set.name.field"))
                if SloVoice.cleanName(name) != nil {
                    RoundButton(sign: Sign.next, label: L10n.text("first.next"), red: true) { answerName() }
                        .transition(still ? .opacity : .scale.combined(with: .opacity))
                }
            }
            .padding(.leading, 18).padding(.trailing, 5)
            .frame(minHeight: 57)
            .paperCard().padding(.bottom, 3)
            .animation(.spring(duration: 0.3), value: name.isEmpty)
        case 2:
            VStack(spacing: 0) {
                choice(.masculine, L10n.text("set.address.m"), L10n.text("first.address.m"), l)
                DashedLine()
                choice(.feminine, L10n.text("set.address.f"), L10n.text("first.address.f"), l)
                DashedLine()
                choice(.neutral, L10n.text("set.address.n"), L10n.text("first.address.n"), l)
            }
            .paperCard().padding(.bottom, 3)
        case 3: morning(l)
        case 4:
            HStack(spacing: 13) {
                Image(systemName: "heart.fill").font(.system(size: 23)).foregroundStyle(Comic.redLow)
                    .frame(width: 43, height: 43)
                    .background(RoundedRectangle(cornerRadius: 10, style: .continuous).fill(Comic.white)
                        .overlay(RoundedRectangle(cornerRadius: 10, style: .continuous).stroke(c.ink, lineWidth: 2.6)))
                    .accessibilityHidden(true)
                VStack(alignment: .leading, spacing: 0) {
                    Text(L10n.text("first.health.what")).slo(17, .heavy).foregroundStyle(c.ink)
                        .fixedSize(horizontal: false, vertical: true)
                    Text(L10n.text("first.health.only")).slo(14.5, .semibold, relativeTo: .footnote).foregroundStyle(c.muted)
                }
                Spacer(minLength: 0)
            }
            .padding(.horizontal, 14).padding(.vertical, 12).frame(minHeight: 69)
            .paperCard().padding(.bottom, 3)
            .accessibilityElement(children: .combine)
        case 5:
            VStack(spacing: 12) {
                SloStepper(minus: L10n.text("goal.minus.vo"), plus: L10n.text("goal.plus.vo"),
                           step: { goal = min(50_000, max(1_000, goal + $0 * 500)) }) {
                    VStack(spacing: 0) {
                        Text(number(goal)).anton(40).foregroundStyle(c.ink).lineLimit(1).minimumScaleFactor(0.7)
                            .contentTransition(.numericText())
                        Text(L10n.text("first.goal.unit")).slo(14, .bold, relativeTo: .footnote).foregroundStyle(c.muted)
                    }
                    .accessibilityElement(children: .combine)
                }
                .paperCard()
                if let average {
                    Text(L10n.text(Phrase("first.goal.average", .number(average)))).slo(14.5, .semibold, relativeTo: .footnote)
                        .foregroundStyle(c.onSky).multilineTextAlignment(.center).fixedSize(horizontal: false, vertical: true)
                } else {
                    HStack(spacing: 10) { ForEach([5_000, 7_000, 10_000], id: \.self) { n in NumberChip(title: number(n), on: goal == n) { goal = n } } }
                        .padding(.bottom, 3)
                }
            }
            .animation(.snappy(duration: 0.2), value: goal)
        case 6:
            VStack(spacing: l.short ? 12 : 13) {
                HStack {
                    Text(L10n.text("first.reminder.at")).slo(17, .heavy).foregroundStyle(c.ink).accessibilityHidden(true)
                    Spacer()
                    DatePicker(L10n.text("first.reminder.at"), selection: .reminderTime($minutes), displayedComponents: .hourAndMinute)
                        .labelsHidden().tint(c.redText).environment(\.colorScheme, .light)
                        .background(RoundedRectangle(cornerRadius: 8, style: .continuous).fill(c.empty))
                }
                .padding(.leading, 16).padding(.trailing, 13).padding(.vertical, 6).frame(minHeight: 46).paperCard()
                preview(l).padding(.bottom, 3)
            }
        case 8:
            let every: Phrase = Phrase("first.streak.jolly.what", .number(StreakEngine.jollyEvery))
            VStack(spacing: 0) {
                signRow(L10n.text("first.streak.days"), L10n.text("first.streak.days.what"), there: beat >= 1, l) {
                    FlameSign(lit: beat >= 1, still: still, u: l.short ? 0.9 : 1.08)
                }
                DashedLine().padding(.horizontal, 11)
                signRow(L10n.text("first.streak.jolly"), L10n.text(every), there: beat >= 2, l) {
                    TurningCard(shown: beat >= 2, still: still, u: l.short ? 1 : 1.12)
                }
            }
            .paperCard().padding(.bottom, 3)
            .compositingGroup()          // it fades in whole: its shadow does not show through the paper
        default: EmptyView()
        }
    }

    /// A sign of the Home and what it says; it comes in from its side, in a place already its own.
    private func signRow(_ title: String, _ what: String, there: Bool, _ l: Layout, @ViewBuilder sign: () -> some View) -> some View {
        HStack(spacing: 12) {
            sign().frame(width: 46, height: l.short ? 50 : 58)
            VStack(alignment: .leading, spacing: 1) {
                Text(title).slo(17, .heavy).foregroundStyle(c.ink)
                Text(what).slo(l.short ? 13.5 : 14.5, .semibold, relativeTo: .footnote).foregroundStyle(c.muted)
                    .accessibilityLabel(LineRule.spoken(what).replacingOccurrences(of: "\n", with: " "))
            }
            .fixedSize(horizontal: false, vertical: true).frame(maxWidth: .infinity, alignment: .leading)
        }
        .padding(.horizontal, 14).padding(.vertical, l.short ? 5 : 7)
        .opacity(there ? 1 : 0).offset(x: there || still ? 0 : -14)
        .accessibilityElement(children: .combine)
    }

    private func choice(_ value: Address, _ title: String, _ example: String, _ l: Layout) -> some View {
        ChoiceRow(title: title, detail: example, least: l.short ? 55 : 56, on: address == value) { address = value; remote.gesture(.nods) }
    }

    /// The pieces of the Home, a quarter of the way: the goal's ribbon, and under it the hours of a morning that is nobody's.
    private func morning(_ l: Layout) -> some View {
        let u = l.u, scale: CGFloat = min(1.2, max(1, letters / 17)), size: CGFloat = (l.short ? 18 : 20) * scale
        let tall: CGFloat = (l.short ? 130 : 136) + (scale - 1) * 50
        let hours = HourStrip.Look(light: light, still: still, large: large, strong: contrast == .increased, u: u)
        // the hours stay low, clear of the ribbon; in very large letters `HourStrip` draws them a little higher
        let top: CGFloat = tall - 92, down: CGFloat = large ? 6 : 0
        return Color.clear.frame(height: tall * u)
            .overlay(alignment: .topLeading) {
                ZStack(alignment: .topLeading) {
                    HourStripView(look: hours, hours: Self.example, waits: !strolled && !still, remote: remote)
                        .frame(width: HourStrip.area.width * u, height: HourStrip.area.height * u)
                        .offset(y: (top - 16 + down) * u)
                    GoalRibbon(text: L10n.text("first.road.goal").uppercased(), size: size, middle: CGPoint(x: 196.5, y: l.short ? 14 : 17), u: u,
                               still: still, count: remote.count)
                }
                .offset(x: -24)          // the panel starts 24 from the edge of the screen
            }
            .allowsHitTesting(false)
            .accessibilityElement(children: .ignore).accessibilityLabel(L10n.plain("first.road.goal"))
    }
    /// Half past eleven of a day of its own, 2.500 steps: a quarter of the usual 10.000.
    private static let example: DayHours = {
        var calendar = Calendar(identifier: .gregorian)
        calendar.timeZone = .gmt
        let day = Date(timeIntervalSince1970: 0), now = day.addingTimeInterval(11.5 * 3_600)
        let walked: [Int: Double] = [7: 240, 8: 980, 9: 180, 10: 620, 11: 480]
        var steps: [Date: Double] = [:]
        for (hour, n) in walked { steps[day.addingTimeInterval(Double(hour) * 3_600)] = n }
        return DayHours(DayHours.Reading(steps: steps, at: now), now: now, calendar: calendar)
    }()

    /// How the notification will look: the very words of the evening, with 1.800 steps to go.
    private func preview(_ l: Layout) -> some View {
        let evening = ReminderPlanner.message(for: Plan(goal: 10_000, steps: 8_200, speed: store.speed, model: store.model)) ?? .generic
        let notice = L10n.text(SloVoice.reminder(evening))
        return HStack(alignment: .top, spacing: 11) {
            Image(uiImage: WorldArt.image("icona.webp") ?? UIImage()).resizable().frame(width: 38, height: 38)
                .clipShape(RoundedRectangle(cornerRadius: 9, style: .continuous)).padding(.top, 1).accessibilityHidden(true)
            VStack(alignment: .leading, spacing: 2) {
                HStack(alignment: .firstTextBaseline) {
                    Text(notice.title).slo(14.5, .heavy, relativeTo: .footnote).foregroundStyle(c.ink).fixedSize(horizontal: false, vertical: true)
                    Spacer()
                    Text(LocalFormat.time(minutes)).slo(13, .heavy, relativeTo: .caption).foregroundStyle(c.muted)
                }
                Text(notice.body)
                    .slo(14.5, .semibold, relativeTo: .footnote).foregroundStyle(c.ink).fixedSize(horizontal: false, vertical: true)
            }
        }
        .padding(.horizontal, 13).padding(.vertical, l.short ? 9 : 11).paperCard()
        .accessibilityElement(children: .combine)
    }

    // MARK: buttons

    private func bottom(_ l: Layout) -> some View {
        Group {
            switch screen {
            case 0 where beat >= 3: RedButton(L10n.text("first.meet"), u: l.u) { next() }
            case 2 where beat >= 1: RedButton(L10n.text("first.next"), u: l.u) { answerAddress() }.disabled(address == nil)
            case 3 where beat >= 1: RedButton(L10n.text("first.understood"), u: l.u) { next() }
            case 4 where beat >= 1: RedButton(L10n.text("first.fine"), u: l.u) { askHealth() }
            case 5 where beat >= 1: RedButton(L10n.text(average == nil ? Phrase("first.goal.fine") : Phrase("first.goal.start", .number(goal))), u: l.u) { store.goal = goal; next() }
            case 6 where beat >= 1:
                VStack(spacing: 8 * l.u) {
                    RedButton(L10n.text("first.reminder.yes"), u: l.u) { answerReminder(true) }
                    RedButton(L10n.text("first.reminder.no"), height: 42, u: l.u, secondary: true) { answerReminder(false) }
                }
            // its place from the start: it comes in last, and nothing moves for it
            case 8: RedButton(L10n.text("first.understood"), u: l.u) { next() }.opacity(beat >= 3 ? 1 : 0).allowsHitTesting(beat >= 3).accessibilityHidden(beat < 3)
            case 7 where beat >= 1: RedButton(L10n.text("first.go"), u: l.u) { finish() }
            default: EmptyView()
            }
        }
        .allowsHitTesting(!busy)          // not disabled: the plate would turn grey under the finger
        .onGeometryChange(for: Tall.self) { [page] in Tall(page: page, height: $0.size.height) } action: { tall in if tall.height > 0 { measured { buttons[tall.page] = tall.height } } }
        .padding(.horizontal, 24 * l.u)
        .offset(y: l.button)
        .transition(.opacity)
    }

    // MARK: story

    /// When the pieces of each screen come in, in seconds. After a cut the first are already there.
    private static let entries: [Int: [Double]] = [0: [0.1, 2.35, 4.55], 1: [0.1], 2: [0.15], 3: [0], 4: [0.15], 5: [0.15], 8: [0.15, 0.45, 0.95]]

    private func play(cut: Bool = false) {
        beats?.cancel()
        let times = Self.entries[screen] ?? [0]
        if !cut { beat = 0 }
        if !present { appears = 0.3; present = true }
        if screen == 3 { remote.stroll(to: place, for: Self.stroll); strolled = true }
        if screen == 7 { remote.gesture(.waves) }
        beats = Task {
            if cut { speak(); reading = true }
            var last = 0.0
            for (i, t) in times.enumerated() where !cut || i > 0 {
                // the announcements are to be read, also without movement
                let wait = still && screen != 0 ? 0.1 : t - last
                last = t
                try? await Task.sleep(for: .seconds(max(0.02, wait)))
                if Task.isCancelled { return }
                withAnimation(.easeOut(duration: 0.3)) { beat = i + 1 }
                if screen == 0 {
                    speak()
                    if i == 2 { remote.gesture(.waves) }
                    if i != 1 { reading = true }
                } else if i == 0 { speak(); reading = true }
                if screen == 8, i == 1 { remote.gesture(.nods) }
            }
            guard screen == 6, !c.isNight else { return }
            try? await Task.sleep(for: .seconds(still ? 0.1 : 0.4))
            if !Task.isCancelled { dusk = true }
        }
    }

    /// Her mouth moves for as long as one reads.
    private func speak() {
        talking?.cancel()
        talking = Task {
            try? await Task.sleep(for: .seconds(0.2))
            if !Task.isCancelled { remote.talk(true) }
            try? await Task.sleep(for: .seconds(2.6))
            if !Task.isCancelled { remote.talk(false) }
        }
    }

    // MARK: entrance

    /// Loads the close-up and starts it, with the app on screen; without an entrance the story starts at once.
    private func open() {
        opening?.cancel()
        opening = Task {
            if entering {
                // woken up in the background: nothing is loaded for nobody
                while UIApplication.shared.applicationState == .background {
                    try? await Task.sleep(for: .milliseconds(100))
                    if Task.isCancelled { return }
                }
                scene.load(night: c.isNight, wear: store.feast()?.wear ?? .nothing)
                // ten seconds on screen without an answer from the engine: the story starts without it
                var waited = 0
                while scene.state == .loading, waited < 200 {
                    try? await Task.sleep(for: .milliseconds(50))
                    if Task.isCancelled { return }
                    if UIApplication.shared.applicationState == .active { waited += 1 }
                }
            }
            // on a slow launch all is ready before the app is on screen: nobody would see her come in
            while !launched || UIApplication.shared.applicationState != .active {
                try? await Task.sleep(for: .milliseconds(50))
                if Task.isCancelled { return }
            }
            guard entering else { play(); return }
            // she cannot come in: not a reason to try again and again
            guard scene.state == .ready, !UIAccessibility.isVoiceOverRunning, !still else { endEntrance(); return }
            scene.go()
            enter()
        }
    }
    /// Slo's entrance, once on this phone, for who installs and for who updates; not with Reduce Motion, not in the replay.
    private func enter() {
        beats?.cancel()
        beats = Task {
            // the Slo of the road is under the other, still, some frames before the exchange
            try? await Task.sleep(for: .seconds(max(0, IntroScene.under - scene.elapsed)))
            if Task.isCancelled { return }
            appears = 0
            present = true
            try? await Task.sleep(for: .seconds(max(0.05, IntroScene.swap - scene.elapsed)))
            if Task.isCancelled { return }
            UIView.animate(withDuration: 0.12) { scene.closeUp?.alpha = 0 }
            try? await Task.sleep(for: .seconds(max(0.12, IntroScene.entrance - scene.elapsed)))
            if !Task.isCancelled { endEntrance(early: false) }
        }
    }

    /// She has been seen, or whoever reads has skipped her: only now it is written.
    private func endEntrance(early: Bool = true) {
        guard entering else { return }
        opening?.cancel()
        UserDefaults.standard.set(true, forKey: Onboarding.enteredKey)
        if early { appears = still ? 0.3 : 0.15; scene.fade(0.15) } else { scene.drop() }
        frozen = false
        away = false
        present = true
        withAnimation(.easeOut(duration: 0.3)) { entering = false }
        play()
    }

    /// Only covered: the entrance stops where it is, at any moment, and goes on from there.
    private func covered() {
        guard entering, scene.running else { return }
        beats?.cancel()
        scene.hold(true)
        frozen = true
    }

    /// Left before its end: it has not been seen. The empty world is what iOS takes for the app switcher, and what is there on return.
    private func left() {
        guard entering else { return }
        away = true
        opening?.cancel()
        beats?.cancel()
        scene.closeUp?.isHidden = true
        remote.hide()
        present = false
    }

    private func back() {
        guard entering else { return }
        if away {
            away = false
            frozen = false
            scene.drop()
            open()
        } else if frozen {
            frozen = false
            scene.hold(false)
            enter()
        }
    }

    // MARK: from a screen to the next

    private func next() {
        guard !busy, let i = path.screens.firstIndex(of: screen) else { return }
        guard i + 1 < path.screens.count else { finish(); return }
        go(to: path.screens[i + 1])
    }

    /// In the same place the world slides to its new height; to another place, a new panel.
    private func go(to target: Int) {
        busy = true
        typing = false
        beats?.cancel()
        guard (Self.places[target] ?? 0) != place else {
            withAnimation(.easeInOut(duration: still ? 0.3 : 0.4)) { screen = target; beat = 0 }
            play()
            // the touches of the old screen are over
            Task { try? await Task.sleep(for: .seconds(0.4)); busy = false }
            return
        }
        Task {
            let cut = PanelCut()
            var now = Transaction()
            now.disablesAnimations = true
            withTransaction(now) { screen = target; beat = 1; dusk = false }
            // SwiftUI tells the world of the new screen, then everything is where it goes, with its measures
            try? await Task.sleep(for: .milliseconds(50))
            remote.stand(at: target == 3 && !still ? remote.before(place, Self.stroll) : place)
            try? await Task.sleep(for: .milliseconds(70))
            play(cut: true)
            await cut?.run(still: still)
            busy = false
        }
    }

    private func skip() {
        // two close touches are one, as for the red button
        guard !busy, Date().timeIntervalSince(skipped) > 0.6 else { return }
        skipped = Date()
        if entering { endEntrance(); return }        // the entrance only: the screen after it is still to be read
        // who already uses NEAT may leave it all for later: name and gender are also in Settings (D-059)
        if path == .existing, screen == 0 { finish(); return }
        next()
    }

    private func answerName() {
        guard screen == 1, !busy else { return }
        let clean = SloVoice.cleanName(name)
        store.userName = clean
        if clean != nil { remote.gesture(.nods) }
        next()
    }

    private func answerAddress() {
        if let address { store.address = address }
        next()
    }

    private func askHealth() {
        guard !busy else { return }
        busy = true
        Task {
            await store.requestHealthAccess()
            healthAsked = true
            let found = await store.usualSteps()
            average = found
            goal = found.map(suggested) ?? 7_000
            if store.hasGoal { restoredGoal() }
            walked = await store.stepsSoFar() ?? 0
            busy = false
            next()
        }
    }

    /// The goal came back from iCloud (reinstalled, new phone): it is the one to start from, not a suggestion.
    private func restoredGoal() {
        average = nil
        goal = store.goal
    }

    private func answerReminder(_ yes: Bool) {
        guard !busy else { return }
        busy = true
        Task {
            UserDefaults.standard.set(!yes, forKey: Onboarding.declinedKey)
            if store.reminderMinutes != minutes { store.reminderMinutes = minutes }
            if yes { await store.requestReminderPermission() } else { await store.declineNotifications() }
            if store.reminderEnabled != yes { store.reminderEnabled = yes }
            busy = false
            next()
        }
    }

    /// Everything goes but her: she runs off, and the next panel is the Home.
    private func finish() {
        guard !busy else { return }
        busy = true
        beats?.cancel()
        talking?.cancel()
        remote.talk(false)
        withAnimation(.easeOut(duration: 0.2)) { gone = true }
        Task {
            if !still, phase == .active {
                try? await Task.sleep(for: .seconds(0.15))
                remote.runOff(in: 1.1)
                try? await Task.sleep(for: .seconds(1.1))
            }
            onFinish()
        }
    }

    /// A little more than now, to the next 500.
    private func suggested(_ average: Int) -> Int { max(2_000, Int((Double(average) * 1.1 / 500).rounded(.up)) * 500) }
    private func number(_ n: Int) -> String { LocalFormat.integer(n) }
}

/// The goal's ribbon of the Home, that fills up to a quarter while Slo walks. On its own: only this is drawn again at each step.
private struct GoalRibbon: View {
    let text: String
    let size: CGFloat, middle: CGPoint, u: CGFloat
    let still: Bool
    let count: DayCount
    var body: some View {
        let way: CGFloat = still ? 1 : CGFloat(count.steps) / CGFloat(WorldRemote.strollSteps)
        ComicCanvas(area: CGRect(x: 0, y: middle.y - 40, width: 393, height: 80), u: u) { [text, size, middle] cg in
            // it turns around its corner, as in the Home: from there to its middle
            let wide: CGFloat = ComicType.width(text, size) + 24, tall: CGFloat = size * 1.55, turn: CGFloat = 4 * .pi / 180
            let right: CGFloat = wide / 2 * cos(turn) + tall / 2 * sin(turn), down: CGFloat = tall / 2 * cos(turn) - wide / 2 * sin(turn)
            cg.ribbon(text, middle.x - right, middle.y - down, size: size, turn: -4, filled: 0.25 * way)
        }
    }
}

/// The words of a bubble. The focus of VoiceOver is only on the one that is read: on two at once the title would have no height.
private struct BubbleWords: View {
    let title: Phrase, sub: Phrase?, foot: Phrase?, short: Bool
    /// What is marked under the question is a name, red as in the questions.
    let names: Bool
    private var focus: AccessibilityFocusState<Bool>.Binding?
    @Environment(\.slo) private var c

    init(title: Phrase, sub: Phrase?, foot: Phrase?, short: Bool, names: Bool) {
        self.title = title; self.sub = sub; self.foot = foot; self.short = short; self.names = names
    }
    func reading(_ focus: AccessibilityFocusState<Bool>.Binding) -> BubbleWords {
        var new = self
        new.focus = focus
        return new
    }

    var body: some View {
        VStack(alignment: .leading, spacing: 4) { heading; more }.frame(maxWidth: .infinity, alignment: .leading)
    }
    @ViewBuilder var heading: some View {
        let text = SloWords(title).slo(short ? 22 : 24, .black, relativeTo: .title2).fixedSize(horizontal: false, vertical: true)
        if let focus { text.accessibilityAddTraits(.isHeader).accessibilityFocused(focus) } else { text }
    }
    /// Under the question.
    @ViewBuilder var more: some View {
        if let sub {
            // «*…*» in the small text is only bolder, where it is not a name
            let marked: SwiftUI.Color = names ? c.redText : c.ink
            small(MarkedText(L10n.text(sub)).runs.reduce(Text("")) { text, run in
                text + (run.red ? Text(run.text).foregroundColor(marked).fontWeight(.heavy) : Text(run.text))
            })
        }
        if let foot {
            DashedLine().padding(.top, 5)
            Text(L10n.text(foot)).slo(short ? 13.5 : 14.5, .semibold, relativeTo: .footnote).foregroundStyle(SloPalette.small)
                .fixedSize(horizontal: false, vertical: true)
        }
    }
    func small(_ text: Text) -> some View {
        text.slo(short ? 14 : 16, .semibold, relativeTo: .callout).foregroundStyle(SloPalette.words).fixedSize(horizontal: false, vertical: true)
    }
    /// One line of the small text, or two: to know how tall a line is, in the letters of this language.
    func lines(_ n: Int) -> some View {
        let sign = sub.map { L10n.text($0).first { $0.isLetter }.map(String.init) ?? "A" } ?? "A"
        return small(Text(Array(repeating: sign, count: n).joined(separator: "\n"))).hidden().accessibilityHidden(true)
    }
}

/// The flame of the Home: there grey, then it lights up from its foot.
private struct FlameSign: View {
    let lit, still: Bool
    let u: CGFloat
    private static let area = CGRect(x: -3, y: -2, width: 46, height: 55)
    /// Its foot, in the area.
    private static let foot = UnitPoint(x: 0.5, y: 0.89)
    var body: some View {
        let lights: Animation = still ? .easeOut(duration: 0.3) : .spring(duration: 0.4, bounce: 0.55).delay(0.2)
        ZStack {
            sign(false)
            sign(true).scaleEffect(lit || still ? 1 : 0.2, anchor: Self.foot).opacity(lit ? 1 : 0)
        }
        .animation(lights, value: lit)
        .accessibilityHidden(true)
    }
    private func sign(_ on: Bool) -> some View {
        ComicCanvas(area: Self.area, u: u) { cg in cg.flameSign(lit: on) }.offset(x: -Self.area.minX * u, y: -Self.area.minY * u)
    }
}

/// The Jolly card of the Home: it turns from its back and shows the star.
private struct TurningCard: View {
    let shown, still: Bool
    let u: CGFloat
    private static let area = CGRect(x: -6, y: 3, width: 36, height: 48)
    var body: some View {
        let turn: Double = shown || still ? 180 : 0
        let turns: Animation? = still ? nil : .spring(duration: 0.4, bounce: 0.3).delay(0.12)
        ZStack {
            sign(star: false).modifier(CardSide(turn: turn, front: false))
            sign(star: true).modifier(CardSide(turn: turn, front: true))
        }
        .animation(turns, value: shown)
        .accessibilityHidden(true)
    }
    private func sign(star: Bool) -> some View {
        ComicCanvas(area: Self.area, u: u) { cg in cg.cardSign(full: true, star: star) }.offset(x: -Self.area.minX * u, y: -Self.area.minY * u)
    }
}

/// One of the two sides of a card that turns from 0 to 180 degrees: only what faces the reader is seen.
private struct CardSide: ViewModifier, Animatable {
    var turn: Double
    let front: Bool
    var animatableData: Double {
        get { turn }
        set { turn = newValue }
    }
    func body(content: Content) -> some View {
        let seen: Bool = (turn >= 90) == front
        let angle: Double = front ? turn - 180 : turn
        content
            .rotation3DEffect(.degrees(angle), axis: (x: 0, y: 1, z: 0), anchor: UnitPoint(x: 0.45, y: 0.5), perspective: 0.5)
            .opacity(seen ? 1 : 0)
    }
}

/// The question whole, and under it the rest that scrolls by whole lines: no line is ever cut, and an arrow on the edge says there is more.
private struct ReadOn: View {
    let words: BubbleWords
    let tight: Bool
    /// The height of a line; how much of the rest is seen, and where it ends.
    @State private var line: CGFloat = 0
    @State private var seen: CGFloat = 0
    @State private var bottom: CGFloat = 0
    @Environment(\.slo) private var c

    var body: some View {
        WholeLines {
            words.heading.frame(maxWidth: .infinity, alignment: .leading)
            ScrollView {
                VStack(alignment: .leading, spacing: 4) { words.more }.frame(maxWidth: .infinity, alignment: .leading)
                    .onGeometryChange(for: CGFloat.self) { $0.frame(in: .scrollView).maxY } action: { bottom = $0 }
            }
            .scrollIndicators(.hidden).scrollTargetBehavior(ByLines(line: line))
            .onGeometryChange(for: CGFloat.self) { $0.size.height } action: { seen = $0 }
            words.lines(1).onGeometryChange(for: CGFloat.self) { $0.size.height } action: { line = $0 }
            words.lines(2)
        }
        .overlay(alignment: .bottomTrailing) {
            if bottom - seen > 2 {
                Sign(drawing: Sign.down).ink(3).frame(width: 27, height: 27)
                    .background(Circle().fill(Comic.white).overlay(Circle().stroke(c.ink, lineWidth: 2.5)))
                    .offset(x: 12, y: tight ? 27 : 30)          // on the edge of the bubble, past the words
                    .allowsHitTesting(false).accessibilityHidden(true).transition(.opacity)
            }
        }
        .animation(.easeOut(duration: 0.2), value: bottom - seen > 2)
    }

    /// It stops where a line begins.
    private struct ByLines: ScrollTargetBehavior {
        let line: CGFloat
        func updateTarget(_ target: inout ScrollTarget, context: TargetContext) {
            guard line > 0 else { return }
            let most = max(0, context.contentSize.height - context.containerSize.height)
            target.rect.origin.y = min(most, max(0, (target.rect.minY / line).rounded() * line))
        }
    }

    /// The question, then as many whole lines as there is room for; at least two, or it does not fit.
    private struct WholeLines: SwiftUI.Layout {
        private static let gap: CGFloat = 4
        private func heights(_ proposal: ProposedViewSize, _ subviews: Subviews) -> (question: CGFloat, rest: CGFloat) {
            let free = ProposedViewSize(width: proposal.width, height: nil)
            let question = subviews[0].sizeThatFits(free).height, all = subviews[1].sizeThatFits(free).height
            let one = subviews[2].sizeThatFits(.unspecified).height, line = max(1, subviews[3].sizeThatFits(.unspecified).height - one)
            guard let room = proposal.height, room.isFinite else { return (question, min(all, one + line)) }
            let left = room - question - Self.gap
            return (question, left >= all ? all : max(0, one + ((left - one) / line + 0.01).rounded(.down) * line))
        }
        func sizeThatFits(proposal: ProposedViewSize, subviews: Subviews, cache: inout ()) -> CGSize {
            let h = heights(proposal, subviews)
            return CGSize(width: proposal.width ?? 0, height: h.question + Self.gap + h.rest)
        }
        func placeSubviews(in bounds: CGRect, proposal: ProposedViewSize, subviews: Subviews, cache: inout ()) {
            let h = heights(ProposedViewSize(bounds.size), subviews)
            subviews[0].place(at: bounds.origin, proposal: ProposedViewSize(width: bounds.width, height: h.question))
            subviews[1].place(at: CGPoint(x: bounds.minX, y: bounds.minY + h.question + Self.gap), proposal: ProposedViewSize(width: bounds.width, height: h.rest))
            for hidden in subviews.dropFirst(2) { hidden.place(at: bounds.origin, proposal: .unspecified) }
        }
    }
}
