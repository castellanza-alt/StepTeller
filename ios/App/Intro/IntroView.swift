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
    @State private var name = ""
    @State private var address: Address?
    @State private var goal = 7_000
    @State private var average: Int?
    @State private var minutes = 20 * 60 + 30
    @State private var busy = false
    @State private var loaded = false
    @FocusState private var typing: Bool
    @AccessibilityFocusState private var reading: Bool

    init(path: Onboarding.Path, startAt: Int? = nil, onFinish: @escaping () -> Void) {
        self.path = path
        self.onFinish = onFinish
        _screen = State(initialValue: startAt.flatMap { path.screens.contains($0) ? $0 : nil } ?? path.screens[0])
    }

    var body: some View {
        GeometryReader { geo in
            let full = CGSize(width: geo.size.width, height: geo.size.height + geo.safeAreaInsets.top + geo.safeAreaInsets.bottom)
            let k = max(full.width / 393, full.height / 852)
            ZStack(alignment: .topLeading) {
                c.sky
                stage(k: k, full: full)
                // asking the name, the scene is drawn higher (room for the keyboard) and shows its own sky under the
                // meadow; the scene has day and night only, in the evening its meadow is the day's
                (c.isNight ? SloPalette.night : .day).meadow
                    .frame(height: max(0, full.height / 2 - 256 * k)).frame(maxHeight: .infinity, alignment: .bottom)
                    .opacity(screen <= 1 && !scene.failed ? 1 : 0).allowsHitTesting(false).accessibilityHidden(true)
                ui(Frame(k: k, size: full, top: geo.safeAreaInsets.top, bottom: geo.safeAreaInsets.bottom))
            }
            .frame(width: full.width, height: full.height)
            .ignoresSafeArea()
        }
        .ignoresSafeArea(.keyboard)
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
            await scene.start(from: screen)
            play()
        }
        // iCloud may answer while the introduction is on screen
        .onChange(of: store.reminderMinutes) { _, now in minutes = now }
        .onChange(of: store.goal) { _, now in if screen <= 5, goal != now { restoredGoal() } }
        .onChange(of: c.isNight) { _, night in scene.set(night: night) }
        .onChange(of: still) { _, now in scene.calm = now; Task { await scene.start(from: screen) } }
        .onDisappear { beats?.cancel() }
    }

    // MARK: scene

    @ViewBuilder private func stage(k: CGFloat, full: CGSize) -> some View {
        Group {
            if let rive = scene.rive {
                RiveUIViewRepresentable(rive: rive).frameRate(.fps(60)).paused(scene.stopped || phase != .active)
            } else if scene.failed {
                // without the scene the introduction still works, with a still Slo
                VStack { Spacer(); SloStill(pose: .waving).padding(.bottom, 150) }.frame(maxWidth: .infinity)
            }
        }
        .frame(width: full.width, height: full.height)
        .scaleEffect(lowered ? 1.1 : 1, anchor: .top)       // lower without uncovering the sky above
        .offset(y: typing ? -46 * k : 0)
        .animation(.easeOut(duration: 0.3), value: typing)
        .accessibilityHidden(true)
    }

    /// With very large text the bubble and the cards are tall: Slo stands lower, right above the button.
    private var lowered: Bool { type.isAccessibilitySize && !scene.failed && [2, 4, 5, 6].contains(screen) }

    /// Where the Designer's 393 × 852 falls on this screen: the scene covers it, centred.
    private struct Frame {
        let k: CGFloat, size: CGSize, top, bottom: CGFloat
        func x(_ v: CGFloat) -> CGFloat { size.width / 2 + (v - 196.5) * k }
        func y(_ v: CGFloat) -> CGFloat { size.height / 2 + (v - 426) * k }
        /// Dashes, bubble and buttons stay clear of the edges on a short screen.
        var dashes: CGFloat { max(top + 6, y(66)) }
        var bubble: CGFloat { dashes + 24 }
        var button: CGFloat { min(y(734), size.height - max(bottom, 12) - 66) }
        var lifted: CGFloat { min(y(722), size.height - max(bottom, 12) - 108) }
    }

    // MARK: interface

    private func ui(_ f: Frame) -> some View {
        ZStack(alignment: .topLeading) {
            Color.clear
            header(f)
            VStack(spacing: 15) {
                bubble
                panel(f)
            }
            .padding(.horizontal, 18)
            .padding(.top, f.bubble)
            .dynamicTypeSize(...(screen == 2 || screen == 6 ? .xxxLarge : .accessibility1))     // the two fullest screens
            .id("\(screen)-\(announcement)")
            .transition(still ? .opacity : .asymmetric(insertion: .scale(scale: 0.94, anchor: .bottom).combined(with: .opacity), removal: .opacity))
            notes(f)
            bottom(f)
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
            Spacer()
            if screen <= 2 {
                Button("Salta") { skip() }
                    .slo(15, .semibold, relativeTo: .subheadline).foregroundStyle(c.onSkyMuted)
                    .padding(.vertical, 12).padding(.leading, 20).contentShape(Rectangle()).padding(.vertical, -12)
                    .buttonStyle(.plain)
                    .disabled(scene.rive == nil && !scene.failed)      // too early: the scene would stay a screen behind
            }
        }
        .padding(.horizontal, 22)
        .padding(.top, f.dashes - 6)
    }

    // MARK: bubble

    @ViewBuilder private var bubble: some View {
        switch screen {
        case 0:
            if beat == 1 { announce("Dalla versione 2.0\nNEAT cambia faccia.") }
            else if beat == 2 { announce("La nuova faccia\nsi chiama *Slo*.") }
            else if beat >= 3 {
                Bubble(radius: 26, tail: 150) {
                    VStack(alignment: .leading, spacing: 8) {
                        heading("Ciao, sono *Slo*!")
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
                "Ti chiamo così quando camminiamo insieme.", tail: 150)
        case 2:
            say(SloVoice.cleanName(name).map { "Piacere, *\($0)*!\nCome preferisci che ti parli?" } ?? "Piacere!\nCome preferisci che ti parli?",
                "Così so come dirti le cose.", tail: 150)
        case 3:
            say("Tu cammini, io vado avanti.",
                "Ogni giorno una strada nuova: con i tuoi passi arrivo alle tappe e alla bandierina.", tail: 70)
        case 4:
            say("Mi fai vedere\ni tuoi passi?",
                "Li leggo da Salute per sapere quanta strada fare. *Leggo e basta*: non scrivo niente e i dati restano nel tuo account Apple.", tail: 130)
        case 5:
            if let average {
                say("Di solito fai *\(number(average))* passi.\nPartiamo da *\(number(suggested(average)))*?",
                    "Un po' più di adesso: la strada si allunga piano piano.", tail: 130)
            } else {
                say("Quanti passi al giorno\nproviamo a fare?", "Scegli tu da dove partire. Lo cambi quando vuoi.", tail: 130)
            }
        case 6:
            say("La sera ti dico\nquanto manca?",
                "Una notifica sola, all'ora che vuoi tu. Se hai già fatto, festeggiamo. Se no, ti dico quanto manca.", tail: 130)
        default:
            let stop = Road(goal: goalInForce).stops.first?.steps ?? 0
            say(SloVoice.ready(name: name, address: address ?? .neutral),
                "La prima tappa è a \(number(stop)) passi. Io sono già sulla strada.", tail: 130)
        }
    }

    private func announce(_ text: String) -> some View {
        SloWords(text).slo(28, .heavy, relativeTo: .title).multilineTextAlignment(.center)
            .frame(maxWidth: .infinity).padding(.horizontal, 18).padding(.vertical, 22)
            .paperCard(26)
            .accessibilityFocused($reading)
    }

    private func heading(_ text: String) -> some View {
        SloWords(text).slo(25, .heavy, relativeTo: .title2)
            .fixedSize(horizontal: false, vertical: true)
            .accessibilityAddTraits(.isHeader).accessibilityFocused($reading)
    }

    private func say(_ title: String, _ sub: String, tail: CGFloat) -> some View {
        Bubble(radius: 26, tail: tail) {
            VStack(alignment: .leading, spacing: 8) {
                heading(title)
                // «*…*» in the small text is only bolder
                sub.split(separator: "*", omittingEmptySubsequences: false).enumerated().reduce(Text("")) { text, part in
                    text + (part.offset % 2 == 1 ? Text(String(part.element)).foregroundColor(c.ink).bold() : Text(String(part.element)))
                }
                .slo(15.5, .medium, relativeTo: .subheadline).foregroundStyle(c.muted)
                .fixedSize(horizontal: false, vertical: true)
            }
            .frame(maxWidth: .infinity, alignment: .leading)
        }
    }

    // MARK: cards

    @ViewBuilder private func panel(_ f: Frame) -> some View {
        switch screen {
        case 1 where beat >= 1:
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
            .transition(.opacity)
        case 2 where beat >= 1:
            VStack(spacing: 0) {
                choice(.masculine, "Al maschile", "Slo: «Sei arrivato!»")
                DashedLine()
                choice(.feminine, "Al femminile", "Slo: «Sei arrivata!»")
                DashedLine()
                choice(.neutral, "Senza genere", "Slo: «Ce l'hai fatta!»")
            }
            .paperCard()
            .transition(.opacity)
        case 4 where beat >= 1:
            VStack(alignment: .trailing, spacing: 6) {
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
            .padding(14).paperCard().padding(.top, type.isAccessibilitySize ? 0 : 18)
            .accessibilityElement(children: .combine)
            // very large text: the card is taller and lower, the note goes under it
            if type.isAccessibilitySize, beat >= 2 { handwriting("poi te lo\nchiede l'iPhone", 17 * f.k, tilt: -4) }
            }
            .transition(.opacity)
        case 5 where beat >= 1:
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
            .transition(.opacity)
        case 6 where beat >= 1:
            VStack(spacing: 8) {
                HStack {
                    Text("Ogni sera alle").slo(17, .heavy).foregroundStyle(c.ink).accessibilityHidden(true)
                    Spacer()
                    DatePicker("Ogni sera alle", selection: .reminderTime($minutes), displayedComponents: .hourAndMinute)
                        .labelsHidden().tint(c.redText).environment(\.colorScheme, .light)
                }
                .padding(.horizontal, 18).padding(.vertical, 13).paperCard()
                if beat >= 2 { preview.transition(still ? .opacity : .move(edge: .top).combined(with: .opacity)) }
            }
            .transition(.opacity)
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

    @ViewBuilder private func notes(_ f: Frame) -> some View {
        if screen == 3 {
            if beat >= 2 {
                note("una tappa\na \(number(Road(goal: goalInForce).stops.first?.steps ?? 2_500)) passi", 20, tilt: -4, x: 206, y: 402, f)
                NoteArrow(down: true).stroke(c.isNight ? c.selection : c.redText, style: StrokeStyle(lineWidth: 2.8, lineCap: .round))
                    .frame(width: 60 * f.k, height: 100 * f.k).offset(x: f.x(206), y: f.y(446)).transition(.opacity).accessibilityHidden(true)
            }
            if beat >= 3 {
                // on a short screen the button is right under the road: the note goes beside its arrow
                let low = f.y(676) + 50 * f.k > f.button
                note("la bandierina:\nil tuo obiettivo", 20, tilt: 3, x: low ? 168 : 218, y: low ? 676 - (f.y(676) + 52 * f.k - f.button) / f.k : 676, f)
                NoteArrow(down: false).stroke(c.isNight ? c.selection : c.redText, style: StrokeStyle(lineWidth: 2.8, lineCap: .round))
                    .frame(width: 40 * f.k, height: 58 * f.k).offset(x: f.x(316), y: f.y(612)).transition(.opacity).accessibilityHidden(true)
            }
        } else if screen == 4, beat >= 2, !type.isAccessibilitySize {
            note("poi te lo\nchiede l'iPhone", 19, tilt: -4, x: 250, y: 404, f)
        }
    }

    private func note(_ text: String, _ size: CGFloat, tilt: Double, x: CGFloat, y: CGFloat, _ f: Frame) -> some View {
        handwriting(text, size * f.k, tilt: tilt)
            .offset(x: f.x(x), y: f.y(y))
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
            func pt(_ x: CGFloat, _ y: CGFloat) -> CGPoint { CGPoint(x: x * r.width / (down ? 60 : 40), y: y * r.height / (down ? 100 : 58)) }
            if down {
                p.move(to: pt(42, 2)); p.addCurve(to: pt(20, 86), control1: pt(46, 34), control2: pt(36, 60))
                p.move(to: pt(20, 71)); p.addLine(to: pt(20, 86)); p.addLine(to: pt(34, 80))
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
            case 0 where beat >= 4: RedButton("Conosciamoci") { next() }
            case 2 where beat >= 2: RedButton("Avanti") { answerAddress() }.disabled(address == nil)
            case 3 where beat >= 1: RedButton("Ho capito") { next() }
            case 4 where beat >= 1: RedButton("Va bene") { askHealth() }
            case 5 where beat >= 1: RedButton(average == nil ? "Va bene così" : "Partiamo da \(number(goal))") { store.goal = goal; scene.cheer(); next() }
            case 6 where beat >= 1:
                VStack(spacing: 12) {
                    RedButton("Sì, avvisami") { answerReminder(true) }
                    Button("No, grazie") { answerReminder(false) }
                        .slo(16, .heavy).foregroundStyle(c.isNight ? c.ink : c.muted).buttonStyle(.plain)
                        .frame(minHeight: 32).contentShape(Rectangle())
                }
            case 7 where beat >= 1: RedButton("Andiamo!") { finish() }
            default: EmptyView()
            }
        }
        .disabled(busy)
        .padding(.horizontal, 24)
        .offset(y: screen == 6 ? f.lifted : f.button)
        .transition(.opacity)
    }

    // MARK: story

    /// When the pieces of each screen come in, in seconds.
    private static let entries: [Int: [Double]] = [
        0: [0.35, 4.1, 9.5, 10.7], 1: [0.3], 2: [0.15, 0.35], 3: [0.5, 4.4, 5.3], 4: [0.2, 2.1], 5: [0.15], 6: [0.15, 0.9], 7: [0.6],
    ]

    private func play() {
        beats?.cancel()
        beat = 0
        let times = Self.entries[screen] ?? [0.2]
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
        }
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
        guard !busy else { return }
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
