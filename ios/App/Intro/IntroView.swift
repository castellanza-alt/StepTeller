import RiveRuntime
import StepTellerCore
import SwiftUI

/// First launch with Slo (T-037, T-039): seven screens for a new user, five for who already uses NEAT (D-059). The scene
/// is Rive's, everything one reads or touches is native. The system prompts come from here, at their moment.
struct IntroView: View {
    let path: Onboarding.Path
    let onFinish: () -> Void

    @Environment(StepsStore.self) private var store
    @Environment(\.slo) private var c
    @Environment(\.accessibilityReduceMotion) private var still
    @Environment(\.scenePhase) private var phase
    @Environment(\.dynamicTypeSize) private var type
    @AppStorage(Onboarding.healthAskedKey) private var healthAsked = false

    @State private var scene = IntroScene()
    @State private var screen: Int
    /// Steps of the screen that have come in (note, card, button…).
    @State private var beat = 0
    @State private var beats: Task<Void, Never>?
    /// From the loading of the scene to its start.
    @State private var opening: Task<Void, Never>?
    @State private var patience: Task<Void, Never>?
    /// The app was covered before her head came up: the entrance is still. `away`: it also went to the background.
    @State private var frozen = false
    @State private var away = false
    @State private var name = ""
    @State private var address: Address?
    @State private var goal = 7_000
    @State private var average: Int?
    @State private var minutes = 20 * 60 + 30
    @State private var busy = false
    @State private var loaded = false
    /// Slo's entrance in close-up is on screen (T-040): nothing over it but «Salta»; a touch takes it to its end.
    @State private var entering: Bool
    /// Heights of the bubble and of the controls of each screen: from them comes how much the scene goes up.
    @State private var bubbles: [Int: CGFloat] = [:]
    @State private var panels: [Int: CGFloat] = [:]
    /// And of the button, with «No, grazie» where it is.
    @State private var buttons: [Int: CGFloat] = [:]
    @State private var keyboard: CGFloat = 0
    /// How much the scene is up: a screen starts from the one before until its controls are measured.
    @State private var held: CGFloat = 0
    /// Her animation is going: the bubble follows her face.
    @State private var following = false
    @State private var dusk = 0.0
    /// She runs off the road at the last touch: her bubble goes with her.
    @State private var gone = false
    @State private var skipped = Date.distantPast
    @FocusState private var typing: Bool
    @AccessibilityFocusState private var reading: Bool

    init(path: Onboarding.Path, startAt: Int? = nil, onFinish: @escaping () -> Void) {
        self.path = path
        self.onFinish = onFinish
        let first = startAt.flatMap { path.screens.contains($0) ? $0 : nil } ?? path.screens[0]
        _screen = State(initialValue: first)
        // known before the first frame, so that no bubble shows before the entrance
        _entering = State(initialValue: path != .replay && first == path.screens[0] && Onboarding.entranceDue)
    }

    var body: some View {
        GeometryReader { geo in
            let full = CGSize(width: geo.size.width, height: geo.size.height + geo.safeAreaInsets.top + geo.safeAreaInsets.bottom)
            // until it is there, the height it will have
            let button = buttons[screen] ?? (type.isAccessibilitySize ? 84 : 64) * full.width / 393 + (screen == 6 ? 36 : 0)
            let f = Frame(k: max(full.width / 393, full.height / 852), size: full, top: geo.safeAreaInsets.top, bottom: geo.safeAreaInsets.bottom, button: button)
            let up = lift(f)
            ZStack(alignment: .topLeading) {
                c.sky
                if !scene.failed { waitingWorld(f) }
                stage(f, up: up)
                ui(f, up: up)
            }
            .frame(width: full.width, height: full.height)
            .ignoresSafeArea()
            .onChange(of: up) { _, now in held = now }
        }
        .ignoresSafeArea(.keyboard)
        .onReceive(NotificationCenter.default.publisher(for: UIResponder.keyboardWillChangeFrameNotification)) { note in
            guard let end = note.userInfo?[UIResponder.keyboardFrameEndUserInfoKey] as? CGRect else { return }
            keyboard = max(0, UIScreen.main.bounds.height - end.minY)
        }
        .dynamicTypeSize(...DynamicTypeSize.accessibility1)
        .task {
            guard !loaded else { return }
            loaded = true
            name = store.userName ?? ""
            address = store.hasAddress ? store.address : nil
            minutes = store.reminderMinutes
            scene.calm = still
            scene.existing = path != .new
            scene.night = c.isNight
            open()
        }
        // iCloud may answer while the introduction is on screen
        .onChange(of: store.reminderMinutes) { _, now in minutes = now }
        .onChange(of: store.goal) { _, now in if screen <= 5, goal != now { restoredGoal() } }
        .onChange(of: c.isNight) { _, night in scene.set(night: night) }
        .onChange(of: still) { _, now in
            scene.calm = now
            let unheard = entering || beats == nil          // the screen has yet to speak
            opening?.cancel()
            if entering {
                beats?.cancel()
                beats = nil
                UserDefaults.standard.set(true, forKey: Onboarding.enteredKey)
                entering = false
            }
            opening = Task {
                await scene.start(from: screen)
                await scene.drawn()
                guard !Task.isCancelled else { return }
                scene.go()
                if unheard { play() }
            }
        }
        .onReceive(NotificationCenter.default.publisher(for: UIAccessibility.voiceOverStatusDidChangeNotification)) { _ in
            if UIAccessibility.isVoiceOverRunning { endEntrance() }
        }
        .onChange(of: phase != .active && !entering) { _, away in scene.hold(away) }
        // told by the app itself: `phase` may change only on return, when the app was already stopped
        .onReceive(NotificationCenter.default.publisher(for: UIApplication.willResignActiveNotification)) { _ in covered() }
        .onReceive(NotificationCenter.default.publisher(for: UIApplication.didEnterBackgroundNotification)) { _ in left() }
        .onReceive(NotificationCenter.default.publisher(for: UIApplication.didBecomeActiveNotification)) { _ in back() }
        .onDisappear { opening?.cancel(); patience?.cancel(); beats?.cancel(); scene.dropCloseUp() }
    }

    // MARK: scene

    private func stage(_ f: Frame, up: CGFloat) -> some View {
        ZStack(alignment: .bottom) {
            Group {
                if let view = scene.view {
                    let paused = scene.stopped || scene.waiting || frozen || (entering ? phase == .background : phase != .active)
                    ZStack {
                        // the same world is already there, still: drawn, not seen, until then
                        IntroStage(view: view, paused: paused).id(ObjectIdentifier(view)).opacity(scene.seen ? 1 : 0.01)
                            .animation(.easeOut(duration: 0.3), value: scene.seen)
                        if let closeUp = scene.closeUp { IntroStage(view: closeUp, paused: paused).id(ObjectIdentifier(closeUp)) }
                    }
                } else if scene.failed {
                    // without the scene the introduction still works, with a still Slo
                    VStack { Spacer(); SloStill(pose: .waving).padding(.bottom, 150) }.frame(maxWidth: .infinity)
                }
            }
            .frame(width: f.size.width, height: f.size.height)
            .offset(y: -up)
            if !scene.failed {
                // the scene moved up: its meadow goes on down to the edge
                ground.frame(height: up)
                    .overlay(alignment: .top) { ground.mask(LinearGradient(colors: [.clear, .black], startPoint: .top, endPoint: .bottom)).frame(height: 30).offset(y: -30) }
                    .opacity(up > 0 ? 1 : 0)
            }
        }
        .frame(width: f.size.width, height: f.size.height, alignment: .bottom)
        .animation(still ? nil : .easeInOut(duration: 0.4), value: up)
        .allowsHitTesting(false)
        .accessibilityHidden(true)
    }

    /// The scene's own first frame, still empty, there from the opening: when Rive has drawn, nothing changes under the eyes.
    /// Taken from the scene, `entrata` on (iPhone Pro Max, 3x); to be taken again if the world of `primo-avvio.riv` changes.
    private func waitingWorld(_ f: Frame) -> some View {
        Image(c.isNight ? "IntroWorldNight" : "IntroWorldDay").resizable().scaledToFill()
            .frame(width: f.size.width, height: f.size.height).clipped()
            .allowsHitTesting(false).accessibilityHidden(true)
    }

    /// The scene has day and night only; on the reminder's screen the evening falls, here as in the drawing.
    private var ground: some View {
        ZStack {
            (c.isNight ? SloPalette.night : .day).meadow
            SloPalette.evening.meadow.opacity(c.isNight ? 0 : dusk)
        }
    }

    // MARK: where Slo is

    /// Slo at each screen once she is still, in the Designer's 393 × 852 (T-040 §3): x, feet, size, lower edge of the road.
    /// Bubble and controls follow these numbers: when the scene changes, only they change.
    private struct Stand {
        var x: CGFloat
        var feet: CGFloat = 626
        var size: CGFloat = 1
        var road: CGFloat = 644
        /// She jumps for joy here: the bubble goes up with her head. Not while she walks: words that bounce are hard to read.
        var jumps = false

        var top: CGFloat { feet - 175 * size }
        var mouth: CGFloat { x + 25 * size }
    }
    private static let stands: [Int: Stand] = [
        0: Stand(x: 158, jumps: true),
        1: Stand(x: 158),
        2: Stand(x: 158, jumps: true),
        3: Stand(x: 96),
        4: Stand(x: 178, feet: 650, size: 1.14, road: 658),
        5: Stand(x: 178, feet: 650, size: 1.14, road: 658),
        6: Stand(x: 178, feet: 650, size: 1.14, road: 658),
        7: Stand(x: 131, jumps: true),
    ]
    private var stand: Stand { Self.stands[screen] ?? Stand(x: 158) }

    /// Her mouth now, and how much her head is above its place.
    private func face() -> (mouth: CGFloat, up: CGFloat) {
        guard !still, !scene.failed, let track = FaceTrack.of(screen, existing: path != .new) else { return (stand.mouth, 0) }
        let now = scene.elapsed
        var up = stand.jumps ? max(0, track.top(at: track.duration) - track.top(at: now)) : 0
        if screen == 6 {
            // the joy for the goal just chosen, not in the track: 0.2 s up, 0.2 s down
            func ease(_ t: Double) -> CGFloat { let t = min(max(t, 0), 1); return t * t * (3 - 2 * t) }
            up = 18 * (ease(now / 0.2) - ease((now - 0.5) / 0.2))
        }
        return (track.mouth(at: now), up)
    }

    /// How much the scene goes up so that the controls stay under the road, as long as the bubble has room above her head.
    private func lift(_ f: Frame) -> CGFloat {
        let road = f.y(stand.road)
        let wanted: CGFloat
        if screen == 3 { wanted = road + 65 - f.slot(screen) }          // «la bandierina» is written there
        else if screen == 1, !typing { wanted = 0 }
        else if let panel = panels[screen], panel > 0 { wanted = road + f.near + panel - panelEnd(f) }
        else { return screen == 0 || screen == 7 ? 0 : held }
        return max(0, min(wanted, f.y(stand.top) - f.gap - (bubbles[screen] ?? 0) - f.bubble))
    }

    /// Lower edge of the controls: above the button, or above the keyboard; the name, with no button, right under the road.
    private func panelEnd(_ f: Frame) -> CGFloat {
        if screen == 1 {
            return typing && keyboard > 0 ? f.size.height - keyboard - f.near : f.y(stand.road) + f.near + (panels[1] ?? 60)
        }
        return f.slot(screen) - f.near
    }

    /// Where the Designer's 393 × 852 falls on this screen: the scene covers it, centred.
    private struct Frame {
        let k: CGFloat, size: CGSize, top, bottom, button: CGFloat
        func x(_ v: CGFloat) -> CGFloat { size.width / 2 + (v - 196.5) * k }
        func y(_ v: CGFloat) -> CGFloat { size.height / 2 + (v - 426) * k }
        /// A short screen: smaller words and tighter gaps.
        var short: Bool { size.height < 700 }
        /// Between the bubble and her head, and between road, controls and button.
        var gap: CGFloat { short ? 14 : 20 }
        var near: CGFloat { short ? 8 : 12 }
        var side: CGFloat { short ? 14 : 18 }
        /// Dashes and bubble stay clear of the top edge.
        var dashes: CGFloat { max(top + 6, y(66)) }
        var bubble: CGFloat { dashes + (short ? 13 : 15) }
        /// The button's measures are of a 393-wide screen; its shadow ends `foot` above the edge.
        var u: CGFloat { size.width / 393 }
        var foot: CGFloat { (bottom > 0 ? 32 : 20) * u }
        /// Top of the place of the button, `slotHeight` tall: the same on every screen, higher only where «No, grazie» is under it
        /// or the button is taller (very large text, two lines).
        var slotHeight: CGFloat { short ? 76 : 96 }
        func slot(_ screen: Int) -> CGFloat {
            min(size.height - (short ? max(8, bottom) : 20) - slotHeight - (screen == 6 ? 32 : 0), size.height - foot - button)
        }
    }

    // MARK: interface

    private func ui(_ f: Frame, up: CGFloat) -> some View {
        ZStack(alignment: .topLeading) {
            // the entrance: a touch anywhere takes it to its end
            Color.clear.contentShape(Rectangle()).onTapGesture { endEntrance() }.allowsHitTesting(entering)
                .accessibilityElement().accessibilityLabel("Slo").accessibilityAddTraits(.isButton)
                .accessibilityAction { endEntrance() }.accessibilityHidden(!entering)
            header(f).dynamicTypeSize(...(f.short ? .xLarge : .accessibility1)).accessibilitySortPriority(4)
            // nobody speaks before Slo can be seen
            if !entering, scene.seen {
                Group {
                    TimelineView(.animation(paused: !following)) { _ in
                        let face = face()
                        bubble(tail: f.x(face.mouth) - f.side - 2, short: f.short)       // the tip over her mouth
                            .offset(y: -face.up * f.k)
                    }
                        .onGeometryChange(for: CGFloat.self) { $0.size.height } action: { [screen] in bubbles[screen] = $0 }
                        .padding(.horizontal, f.side)
                        .frame(height: max(0, f.y(stand.top) - up - f.gap - f.bubble), alignment: .bottom)
                        .offset(y: f.bubble)
                        .opacity(gone ? 0 : 1)
                        .accessibilitySortPriority(3)
                        .id("\(screen)-\(announcement)")
                        .transition(still ? .opacity : .asymmetric(insertion: .scale(scale: 0.94, anchor: .bottom).combined(with: .opacity), removal: .opacity))
                    panel(f)
                        .onGeometryChange(for: CGFloat.self) { $0.size.height } action: { [screen] in panels[screen] = $0 }
                        .padding(.horizontal, f.side)
                        .frame(height: panelEnd(f), alignment: .bottom)
                        .opacity(beat >= 1 ? 1 : 0).allowsHitTesting(beat >= 1).accessibilityHidden(beat < 1)
                        .accessibilitySortPriority(2)
                        .id(screen)
                        .transition(.opacity)
                }
                .dynamicTypeSize(...(screen == 2 || screen == 6 ? (f.short ? .xLarge : .xxxLarge) : .accessibility1))     // the two fullest screens
                .animation(still ? nil : .easeInOut(duration: 0.4), value: up)
                notes(f, up: up)
                bottom(f)
            }
        }
        .environment(\.slo, c)
    }

    private var announcement: Int { screen == 0 ? min(beat, 3) : 0 }

    private func header(_ f: Frame) -> some View {
        HStack {
            HStack(spacing: 6) {
                ForEach(1...path.dashes, id: \.self) { i in
                    let on = i <= path.dash(screen)
                    RoundedRectangle(cornerRadius: 3.5)
                        .fill(on ? AnyShapeStyle(LinearGradient(colors: [SloPalette.barTop, SloPalette.barLow], startPoint: .top, endPoint: .bottom)) : AnyShapeStyle(c.empty))
                        .overlay(RoundedRectangle(cornerRadius: 3.5).strokeBorder(c.ink, lineWidth: 1.6))
                        .frame(width: 19, height: 7)
                }
            }
            .accessibilityElement(children: .ignore)
            .accessibilityLabel("Schermata \(path.dash(screen)) di \(path.dashes)")
            .opacity(entering ? 0 : 1)
            Spacer()
            if screen <= 2 {
                Button("Salta") { skip() }
                    .slo(15, .semibold, relativeTo: .subheadline).foregroundStyle(c.onSkyMuted)
                    .padding(.vertical, 12).padding(.leading, 20).contentShape(Rectangle()).padding(.vertical, -12)
                    .buttonStyle(.plain)
                    .disabled((scene.rive == nil || scene.waiting) && !scene.failed)      // too early: the scene would stay a screen behind
            }
        }
        .padding(.horizontal, 22)
        .padding(.top, f.dashes - 6)
    }

    // MARK: bubble

    @ViewBuilder private func bubble(tail: CGFloat, short: Bool) -> some View {
        switch screen {
        case 0:
            if beat == 1 { announce("Dalla versione 2.0\nNEAT cambia faccia.") }
            else if beat == 2 { announce("La nuova faccia\nsi chiama *Slo*.") }
            else if beat >= 3 {
                Bubble(radius: 26, tail: tail, tight: short) {
                    VStack(alignment: .leading, spacing: 8) {
                        heading("Ciao, sono *Slo*!", short: short)
                        Text("Ti guido io, solo per questa prima volta: poche schermate per conoscerci.")
                            .slo(17, .medium).foregroundStyle(c.ink)
                        DashedLine().padding(.horizontal, -3)
                        Text("Obiettivo, serie e storico restano come sono.").slo(14, .medium, relativeTo: .footnote).foregroundStyle(c.muted)
                    }
                    .frame(maxWidth: .infinity, alignment: .leading)
                }
            }
        case 1:
            say(path == .existing ? "E tu, come ti chiami?" : "Ciao, sono *Slo*.\nE tu come ti chiami?",
                "Ti chiamo così quando camminiamo insieme.", tail: tail, short: short)
        case 2:
            say(SloVoice.cleanName(name).map { "Piacere, *\($0)*!\nCome preferisci che ti parli?" } ?? "Piacere!\nCome preferisci che ti parli?",
                "Così so come dirti le cose.", tail: tail, short: short)
        case 3:
            say("Tu cammini, io vado avanti.",
                "Ogni giorno una strada nuova: con i tuoi passi arrivo alle tappe e alla bandierina.", tail: tail, short: short)
        case 4:
            say("Mi fai vedere\ni tuoi passi?",
                "Li leggo da Salute per sapere quanta strada fare. *Leggo e basta*: non scrivo niente e i dati restano nel tuo account Apple.", tail: tail, short: short)
        case 5:
            if let average {
                say("Di solito fai *\(number(average))* passi.\nPartiamo da *\(number(suggested(average)))*?",
                    "Un po' più di adesso: la strada si allunga piano piano.", tail: tail, short: short)
            } else {
                say("Quanti passi al giorno\nproviamo a fare?", "Scegli tu da dove partire. Lo cambi quando vuoi.", tail: tail, short: short)
            }
        case 6:
            say("La sera ti dico\nquanto manca?",
                "Una notifica sola, all'ora che vuoi tu. Se hai già fatto, festeggiamo. Se no, ti dico quanto manca.", tail: tail, short: short)
        default:
            let stop = Road(goal: goalInForce).stops.first?.steps ?? 0
            say(SloVoice.ready(name: name, address: address ?? .neutral),
                "La prima tappa è a \(number(stop)) passi. Io sono già sulla strada.", tail: tail, short: short)
        }
    }

    /// The app speaks, not Slo yet: no tail.
    private func announce(_ text: String) -> some View {
        SloWords(text).slo(28, .heavy, relativeTo: .title).multilineTextAlignment(.center)
            .frame(maxWidth: .infinity).padding(.horizontal, 18).padding(.vertical, 22)
            .paperCard(26)
            .accessibilityFocused($reading)
    }

    private func heading(_ text: String, short: Bool) -> some View {
        SloWords(text).slo(short ? 22 : 25, .heavy, relativeTo: .title2)
            .fixedSize(horizontal: false, vertical: true)
            .accessibilityAddTraits(.isHeader).accessibilityFocused($reading)
    }

    private func say(_ title: String, _ sub: String, tail: CGFloat, short: Bool) -> some View {
        Bubble(radius: 26, tail: tail, tight: short) {
            VStack(alignment: .leading, spacing: short ? 5 : 8) {
                heading(title, short: short)
                // «*…*» in the small text is only bolder
                sub.split(separator: "*", omittingEmptySubsequences: false).enumerated().reduce(Text("")) { text, part in
                    text + (part.offset % 2 == 1 ? Text(String(part.element)).foregroundColor(c.ink).bold() : Text(String(part.element)))
                }
                .slo(short ? 14 : 15.5, .medium, relativeTo: .subheadline).foregroundStyle(c.muted)
                .fixedSize(horizontal: false, vertical: true)
            }
            .frame(maxWidth: .infinity, alignment: .leading)
        }
    }

    // MARK: cards

    @ViewBuilder private func panel(_ f: Frame) -> some View {
        switch screen {
        case 1:
            HStack(spacing: 8) {
                TextField("", text: $name, prompt: Text("Il tuo nome").foregroundColor(c.muted))
                    .slo(24, .heavy, relativeTo: .title2).foregroundStyle(c.ink).tint(c.redText)
                    .textContentType(.givenName).textInputAutocapitalization(.words).autocorrectionDisabled()
                    .submitLabel(.done).focused($typing)
                    .onSubmit { answerName() }
                    .accessibilityLabel("Il tuo nome")
                if SloVoice.cleanName(name) != nil {
                    Button { answerName() } label: {
                        Image(systemName: "arrow.right").font(.system(size: 20, weight: .heavy)).foregroundStyle(SloPalette.onRed)
                            .frame(width: 48, height: 48)
                    }
                    .buttonStyle(GlossStyle(shape: Circle()))
                    .accessibilityLabel("Avanti")
                    .transition(.scale.combined(with: .opacity))
                }
            }
            .padding(.leading, 20).padding(.trailing, 6)
            .frame(minHeight: 60)
            .paperCard(30)
            .animation(.spring(duration: 0.3), value: name.isEmpty)
        case 2:
            VStack(spacing: 0) {
                choice(.masculine, "Al maschile", "Slo: «Sei arrivato!»")
                DashedLine()
                choice(.feminine, "Al femminile", "Slo: «Sei arrivata!»")
                DashedLine()
                choice(.neutral, "Senza genere", "Slo: «Ce l'hai fatta!»")
            }
            .paperCard()
        case 4:
            HStack(spacing: 14) {
                Image(systemName: "heart.fill").font(.system(size: 20)).foregroundStyle(c.redText)
                    .frame(width: 44, height: 44)
                    .background(RoundedRectangle(cornerRadius: 11, style: .continuous).fill(c.paperLight)
                        .overlay(RoundedRectangle(cornerRadius: 11, style: .continuous).strokeBorder(c.ink, lineWidth: 2)))
                    .accessibilityHidden(true)
                VStack(alignment: .leading, spacing: 2) {
                    Text("Passi, distanza e allenamenti").slo(17, .heavy).foregroundStyle(c.ink)
                        .fixedSize(horizontal: false, vertical: true)
                    Text("solo lettura · niente in rete").slo(14.5, .medium, relativeTo: .footnote).foregroundStyle(c.muted)
                }
                Spacer(minLength: 0)
            }
            .padding(14).paperCard()
            .accessibilityElement(children: .combine)
        case 5:
            VStack(spacing: 4) {
                SloStepper(minus: L10n.text("goal.minus.vo"), plus: L10n.text("goal.plus.vo"),
                           step: { goal = min(50_000, max(1_000, goal + $0 * 500)) }) {
                    VStack(spacing: 0) {
                        Text(number(goal)).slo(38, .heavy, relativeTo: .largeTitle).monospacedDigit().foregroundStyle(c.ink)
                            .contentTransition(.numericText())
                        Text("passi al giorno").slo(14, .bold, relativeTo: .footnote).foregroundStyle(c.muted)
                    }
                    .accessibilityElement(children: .combine)
                }
                if let average {
                    Text("la tua media degli ultimi 30 giorni: \(number(average))").slo(14.5, .medium, relativeTo: .footnote)
                        .foregroundStyle(c.muted).multilineTextAlignment(.center).padding(.horizontal, 12).padding(.bottom, 14)
                } else {
                    HStack(spacing: 10) {
                        ForEach([5_000, 7_000, 10_000], id: \.self) { n in
                            SmallButton(title: number(n)) { goal = n }
                                .accessibilityAddTraits(goal == n ? [.isSelected] : [])
                        }
                    }
                    .padding(.bottom, 16)
                }
            }
            .paperCard()
            .animation(.snappy(duration: 0.2), value: goal)
        case 6:
            VStack(spacing: 8) {
                HStack {
                    Text("Ogni sera alle").slo(17, .heavy).foregroundStyle(c.ink).accessibilityHidden(true)
                    Spacer()
                    DatePicker("Ogni sera alle", selection: .reminderTime($minutes), displayedComponents: .hourAndMinute)
                        .labelsHidden().tint(c.redText).environment(\.colorScheme, .light)
                }
                .padding(.horizontal, 18).padding(.vertical, 13).paperCard()
                preview.offset(y: beat >= 2 || still ? 0 : -20).opacity(beat >= 2 ? 1 : 0)
            }
        default: EmptyView()
        }
    }

    private func choice(_ value: Address, _ title: String, _ example: String) -> some View {
        ChoiceRow(title: title, detail: example, on: address == value) { address = value; scene.nod() }
    }

    /// How the notification will look.
    private var preview: some View {
        let who = SloVoice.cleanName(name).map { ", \($0)" } ?? ""
        return HStack(alignment: .top, spacing: 12) {
            Image(uiImage: WorldArt.image("icona.webp") ?? UIImage()).resizable().frame(width: 38, height: 38)
                .clipShape(RoundedRectangle(cornerRadius: 9, style: .continuous)).accessibilityHidden(true)
            VStack(alignment: .leading, spacing: 2) {
                HStack {
                    Text("NEAT").slo(13, .heavy, relativeTo: .caption).foregroundStyle(c.ink)
                    Spacer()
                    Text(String(format: "%d:%02d", minutes / 60, minutes % 60)).slo(13, .semibold, relativeTo: .caption).foregroundStyle(c.muted)
                }
                Text("Slo: mancano 1.800 passi\(who). Un giretto dopo cena e ci siamo!")
                    .slo(14.5, .medium, relativeTo: .footnote).foregroundStyle(c.ink).fixedSize(horizontal: false, vertical: true)
            }
        }
        .padding(.horizontal, 14).padding(.vertical, 11).paperCard(20, line: 2)
        .accessibilityElement(children: .combine)
    }

    // MARK: notes by hand

    /// Beside her head, 12 under the bubble; the arrows are fixed to the drawing and go up with it.
    @ViewBuilder private func notes(_ f: Frame, up: CGFloat) -> some View {
        let high = f.y(stand.top) - up - f.gap + 12
        let red = c.isNight ? c.selection : c.redText, line = StrokeStyle(lineWidth: 2.8, lineCap: .round)
        if screen == 3 {
            if beat >= 2 {
                handwriting("una tappa\na \(number(Road(goal: goalInForce).stops.first?.steps ?? 2_500)) passi", 18 * f.k, tilt: -4)
                    .offset(x: f.x(207), y: f.y(478) - up)        // under the line of the hill, over the bench
                NoteArrow(down: true).stroke(red, style: line).frame(width: 26 * f.k, height: 22 * f.k)
                    .offset(x: f.x(176), y: f.y(510) - up).transition(.opacity).accessibilityHidden(true)
            }
            if beat >= 3 {
                // between the road and the button
                handwriting("la bandierina:\nil tuo obiettivo", 20 * f.k, tilt: 3).offset(x: f.x(188), y: f.y(664) - up)
                NoteArrow(down: false).stroke(red, style: line).frame(width: 40 * f.k, height: 58 * f.k)
                    .offset(x: f.x(316), y: f.y(622) - up).transition(.opacity).accessibilityHidden(true)
            }
        } else if screen == 4, beat >= 2 {
            handwriting("poi te lo\nchiede l'iPhone", (f.short ? 16 : 17) * f.k, tilt: -4).offset(x: f.x(248), y: high)
        }
    }

    private func handwriting(_ text: String, _ size: CGFloat, tilt: Double) -> some View {
        Text(text).font(.custom("BradleyHandITCTT-Bold", fixedSize: size)).foregroundStyle(c.isNight ? c.selection : c.redText)
            .shadow(color: c.isNight ? c.skyBottom : c.paperLight, radius: 3).shadow(color: c.isNight ? c.skyBottom : c.paperLight, radius: 3)
            .fixedSize().rotationEffect(.degrees(tilt))
            .accessibilityLabel(text.replacingOccurrences(of: "\n", with: " "))
            .transition(.opacity)
    }

    private struct NoteArrow: Shape {
        let down: Bool
        func path(in r: CGRect) -> Path {
            var p = Path()
            func pt(_ x: CGFloat, _ y: CGFloat) -> CGPoint { CGPoint(x: x * r.width / (down ? 26 : 40), y: y * r.height / (down ? 22 : 58)) }
            if down {
                p.move(to: pt(26, 0)); p.addQuadCurve(to: pt(7, 22), control: pt(11, 3))
                p.move(to: pt(0, 14)); p.addLine(to: pt(7, 22)); p.addLine(to: pt(15, 15))
            } else {
                p.move(to: pt(10, 56)); p.addCurve(to: pt(24, 4), control1: pt(22, 40), control2: pt(26, 22))
                p.move(to: pt(15, 13)); p.addLine(to: pt(24, 4)); p.addLine(to: pt(33, 12))
            }
            return p
        }
    }

    // MARK: buttons

    @ViewBuilder private func bottom(_ f: Frame) -> some View {
        Group {
            switch screen {
            case 0 where beat >= 4: RedButton("Conosciamoci", u: f.u) { next() }
            case 2 where beat >= 2: RedButton("Avanti", u: f.u) { answerAddress() }.disabled(address == nil)
            case 3 where beat >= 1: RedButton("Ho capito", u: f.u) { next() }
            case 4 where beat >= 1: RedButton("Va bene", u: f.u) { askHealth() }
            case 5 where beat >= 1: RedButton(average == nil ? "Va bene così" : "Partiamo da \(number(goal))", u: f.u) { store.goal = goal; scene.cheer(); next() }
            case 6 where beat >= 1:
                VStack(spacing: 4) {
                    RedButton("Sì, avvisami", u: f.u) { answerReminder(true) }
                    Button("No, grazie") { answerReminder(false) }
                        .slo(16, .heavy).foregroundStyle(c.isNight ? c.ink : c.muted).buttonStyle(.plain)
                        .frame(minHeight: 32).contentShape(Rectangle())
                }
            case 7 where beat >= 1: RedButton("Andiamo!", u: f.u) { finish() }
            default: EmptyView()
            }
        }
        .allowsHitTesting(!busy)          // not disabled: the plate would turn grey under the finger
        .onGeometryChange(for: CGFloat.self) { $0.size.height } action: { [screen] in if $0 > 0 { buttons[screen] = $0 } }
        .padding(.horizontal, 24 * f.u)
        .frame(height: f.size.height - f.foot, alignment: .bottom)
        .transition(.opacity)
    }

    // MARK: story

    /// When the pieces of each screen come in, in seconds.
    private static let entries: [Int: [Double]] = [
        0: [0.1, 2.35, 4.55, 5.7], 1: [0.3], 2: [0.15, 0.35], 3: [0.5, 4.4, 5.3], 4: [0.2, 2.1], 5: [0.15], 6: [0.15, 0.9], 7: [0.6],
    ]

    private func play() {
        beats?.cancel()
        beat = 0
        let times = Self.entries[screen] ?? [0.2]
        if screen == 6, !still { withAnimation(.easeInOut(duration: 3.2).delay(0.5)) { dusk = 1 } } else { dusk = screen >= 6 ? 1 : 0 }
        following = !still
        beats = Task {
            var last = 0.0
            for (i, t) in times.enumerated() {
                let wait = still ? 0.1 : t - last
                last = t
                try? await Task.sleep(for: .seconds(max(0.05, wait)))
                if Task.isCancelled { return }
                withAnimation(.easeOut(duration: 0.3)) { beat = i + 1 }
                if i == 0 { reading = true }
            }
            // her animation over, the bubble stops following
            let end = (FaceTrack.of(screen, existing: path != .new)?.duration ?? 0) + 0.3
            while scene.elapsed < end, !Task.isCancelled { try? await Task.sleep(for: .seconds(min(1, max(0.05, end - scene.elapsed)))) }
            if !Task.isCancelled { following = false }
        }
    }

    /// Loads the scene and starts it once it has drawn, with the app on screen.
    private func open() {
        opening?.cancel()
        patience?.cancel()
        let patience = Task { await losePatience() }
        self.patience = patience
        opening = Task {
            let enters = await scene.start(from: screen, entrance: entering)
            patience.cancel()
            guard !Task.isCancelled else { return }
            if entering, !enters {                      // she cannot come in: not a reason to show the path again and again
                UserDefaults.standard.set(true, forKey: Onboarding.enteredKey)
                entering = false
            }
            await scene.drawn()
            // on a slow launch the scene is ready before the app is on screen: nobody would see her come in
            while UIApplication.shared.applicationState != .active, !Task.isCancelled { try? await Task.sleep(for: .seconds(0.05)) }
            guard !Task.isCancelled else { return }
            scene.go()
            if entering { enter() } else { play() }
            if UIAccessibility.isVoiceOverRunning { endEntrance() }
        }
    }

    /// Ten seconds on screen without an answer from the engine: the story starts without the scene.
    private func losePatience() async {
        var waited = 0
        while waited < 100 {
            try? await Task.sleep(for: .milliseconds(100))
            if Task.isCancelled { return }
            if UIApplication.shared.applicationState == .active { waited += 1 }
        }
        guard scene.rive == nil, !scene.failed else { return }
        opening?.cancel()
        scene.giveUp()
        if entering { UserDefaults.standard.set(true, forKey: Onboarding.enteredKey); entering = false }
        scene.go()
        play()
    }

    private func covered() {
        guard entering, scene.rive != nil, !scene.waiting, scene.elapsed < IntroScene.head else { return }
        beats?.cancel()
        scene.hold(true)
        frozen = true
        scene.view?.isPaused = true                     // at once: the views may not be updated before the app stops
        scene.closeUp?.isPaused = true
    }

    /// Left during the entrance: on return she is already in her place. Before it, she has yet to come in.
    private func left() {
        guard entering, !scene.failed else { return }
        // also while it loads: iOS may refuse the graphics' work of an app in the background
        if scene.rive == nil || frozen || scene.waiting { away = true } else { endEntrance() }
    }

    private func back() {
        defer { frozen = false; away = false }
        guard entering else { return }
        if away { scene.reset(); open() }
        else if frozen { scene.hold(false); enter() }
    }

    /// Slo's entrance, once on this phone, for who installs and for who updates; not with Reduce Motion, not in the replay.
    private func enter() {
        beats?.cancel()
        beats = Task {
            try? await Task.sleep(for: .seconds(IntroScene.swap - scene.elapsed))
            if Task.isCancelled { return }
            scene.dropCloseUp()
            try? await Task.sleep(for: .seconds(IntroScene.entrance - scene.elapsed))
            if !Task.isCancelled { endEntrance(early: false) }
        }
    }

    private func endEntrance(early: Bool = true) {
        guard entering, scene.rive != nil, !scene.waiting else { return }           // while it loads a touch comes too early
        UserDefaults.standard.set(true, forKey: Onboarding.enteredKey)
        if early { scene.endEntrance() } else { scene.entranceEnded() }
        withAnimation(.easeOut(duration: 0.3)) { entering = false }
        play()
    }

    private func next() {
        guard !busy, let i = path.screens.firstIndex(of: screen) else { return }
        guard i + 1 < path.screens.count else { finish(); return }
        go(to: path.screens[i + 1])
    }

    private func go(to target: Int) {
        busy = true
        typing = false
        Task {
            beats?.cancel()
            await scene.advance(to: target)
            withAnimation(.easeInOut(duration: 0.3)) { screen = target; beat = 0 }
            play()
            busy = false
        }
    }

    private func skip() {
        // two close touches are one, as for the red button
        guard !busy, Date().timeIntervalSince(skipped) > 0.6 else { return }
        skipped = Date()
        if entering { endEntrance(); return }        // the entrance only: the screen after it is still to be read
        if screen == 1 { typing = false }
        next()
    }

    private func answerName() {
        guard screen == 1 else { return }
        let clean = SloVoice.cleanName(name)
        store.userName = clean
        if clean != nil { scene.nod() }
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
            scene.set(noData: found == nil)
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
            if yes { await store.requestReminderPermission(); scene.cheer() } else { await store.declineNotifications() }
            if store.reminderEnabled != yes { store.reminderEnabled = yes }
            busy = false
            next()
        }
    }

    private func finish() {
        guard !busy else { return }
        busy = true
        beats?.cancel()
        withAnimation(.easeOut(duration: 0.25)) { gone = true }
        Task {
            await scene.leave()
            onFinish()
        }
    }

    private var goalInForce: Int { path == .new && screen < 5 ? 10_000 : store.goal }
    /// A little more than now, to the next 500.
    private func suggested(_ average: Int) -> Int { max(2_000, Int((Double(average) * 1.1 / 500).rounded(.up)) * 500) }
    private func number(_ n: Int) -> String { ItalianFormat.integer(n) }
}
