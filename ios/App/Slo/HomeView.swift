import StepTellerCore
import SwiftUI

/// Home (T-039 §5): Slo on today's road, what she says, the day's card.
struct HomeView: View {
    /// Settings, History or a celebration over it.
    let covered: Bool
    let party: PartyItem?
    let remote: WorldRemote
    let onHistory: () -> Void
    let onSettings: () -> Void

    @Environment(StepsStore.self) private var store
    @Environment(\.slo) private var c
    @Environment(\.scenePhase) private var phase
    @Environment(\.accessibilityReduceMotion) private var still
    @Environment(\.dynamicTypeSize) private var type
    @Environment(\.openURL) private var openURL
    @State private var away = false
    @State private var cardHeight: CGFloat = 136
    @State private var greeted = false
    /// Said hello at this opening: only once today's number is known.
    @State private var welcomed = false
    /// A stop reached under a Jolly card: Slo cheers when it closes.
    @State private var owesCheer = false
    @State private var walkedTo: Double?
    @State private var minute = 0
    @State private var jumping = false

    private var ready: Bool { phase == .active && !covered }

    var body: some View {
        GeometryReader { geo in
            let H = geo.size.height + geo.safeAreaInsets.top + geo.safeAreaInsets.bottom
            let W = geo.size.width, k = W / 393, S = geo.safeAreaInsets.top
            let G = max(geo.safeAreaInsets.bottom, 12)
            let usual = min(H - G - 178 * k, H - G - cardHeight - 42 * k)
            // in a celebration with very large text the card is tall: Slo stands lower, right above the button
            let feet = party != nil && type.isAccessibilitySize ? max(usual, H - G - 124) : usual
            let head = feet - 176 * k
            ZStack(alignment: .topLeading) {
                RoadWorldView(scene: world(feet: feet, top: S + 62 * k, short: H < 700), active: phase == .active && (!covered || party != nil), remote: remote,
                              onAway: { now in withAnimation(.easeOut(duration: 0.15)) { away = now } },
                              onTouch: touch, onArrive: arrived)
                    .accessibilityHidden(true)
                if party == nil {
                    Group {
                        // bubble, its bottom 20 above her head
                        if !away, let line = store.sloLine {
                            bubble(line, k: k)
                                .frame(maxWidth: W - 32, maxHeight: max(80, head - 20 - (S + 60)), alignment: .bottomLeading)
                                .frame(height: max(80, head - 20 - (S + 60)), alignment: .bottomLeading)
                                .offset(x: 16, y: S + 60 - (jumping || store.isSloAsleep() ? 16 * k : 0))
                                .allowsHitTesting(false)
                                .accessibilitySortPriority(10)
                                .transition(.opacity)
                        }
                        // Slo for VoiceOver: a touch on the drawing speaks to the world itself
                        if !away {
                        Color.clear.frame(width: 120 * k, height: 176 * k).offset(x: 71 * k, y: head)
                            .allowsHitTesting(false)
                            .accessibilityElement().accessibilityLabel("Slo").accessibilityHint("Tocca per farla parlare")
                            .accessibilityAddTraits(.isButton).accessibilityAction { touch() }
                            .accessibilitySortPriority(8)
                        }
                        topBar.padding(.horizontal, 16).offset(y: S + 8)
                        card
                            .onGeometryChange(for: CGFloat.self) { $0.size.height } action: { cardHeight = $0 }
                            .padding(.horizontal, 16)
                            .frame(maxHeight: .infinity, alignment: .bottom)
                            .padding(.bottom, G)
                    }
                    .transition(.opacity)
                }
            }
            .frame(width: W, height: H)
            .ignoresSafeArea()
        }
        .dynamicTypeSize(...DynamicTypeSize.accessibility2)
        .onAppear { if ready { opened() } }
        .onChange(of: ready) { _, now in if now { opened() } else { leave() } }
        .onChange(of: store.roadPosition) { _, _ in if ready { walk() } }
        .onChange(of: store.knowsToday) { _, now in if now, ready { walk(); welcome() } }
        .onChange(of: store.steps) { _, _ in store.updateSloLine() }
        .onChange(of: store.goal) { _, _ in store.updateSloLine() }
        .onChange(of: store.lastUpdate) { _, _ in store.updateSloLine() }
        .onChange(of: store.history.refreshedAt) { _, _ in store.updateSloLine() }
        .onChange(of: store.sloLine) { old, new in
            guard let new, old != nil, ready, old?.id != new.id else { return }
            speak()
            UIAccessibility.post(notification: .announcement, argument: new.plain)
        }
        .task(id: ready) {
            // the hour changes the situation (evening, night) with the app open
            while ready, !Task.isCancelled { try? await Task.sleep(for: .seconds(60)); minute += 1; store.updateSloLine() }
        }
    }

    private func world(feet: CGFloat, top: CGFloat, short: Bool) -> RoadWorld.Scene {
        var s = RoadWorld.Scene()
        s.light = c.light
        s.stops = store.road.stops.map(\.fraction)
        s.feet = feet
        s.top = top
        s.asleep = store.isSloAsleep() && party == nil
        s.party = party != nil
        s.partyAtFlag = party?.isGoal == true
        s.partyScale = short ? 1 : 1.25
        s.still = still
        let left = store.road.position(steps: store.walkedSteps)
        s.end = store.knowsToday ? store.roadPosition : left
        s.start = min(left, s.end)
        return s
    }

    // MARK: story

    private func opened() {
        // a stop reached under a celebration has not been told yet
        store.openedHome(keepingStop: owesCheer)
        store.updateSloLine()
        walkedTo = nil
        walk()
        welcomed = false
        welcome()
        if owesCheer {
            owesCheer = false
            Task { try? await Task.sleep(for: .seconds(0.5)); if ready { cheer() } }
        }
    }

    private func welcome() {
        guard store.knowsToday, !welcomed else { return }
        welcomed = true
        if !greeted, store.roadPosition < 0.01, !store.isSloAsleep() {
            greeted = true
            Task { try? await Task.sleep(for: .seconds(0.5)); remote.gesture(.waves) }
        }
        speak(after: 0.4)
    }

    private func leave() { remote.talk(false) }

    /// From where she was left (0 on a new day) to now.
    private func walk() {
        let to = store.roadPosition
        guard store.knowsToday, walkedTo != to else { return }
        let from = walkedTo ?? store.road.position(steps: store.walkedSteps)
        walkedTo = to
        remote.go(from: min(from, to), to: to)
    }

    private func arrived() {
        let before = store.walkedSteps
        if store.steps != before { store.walkedSteps = store.steps }
        guard before < store.steps else { return }
        let road = store.road
        guard ready else {
            // interrupted before arriving (a celebration, another page, the app left): told at the next opening
            owesCheer = !road.isDone(steps: store.steps) && road.stops.contains { $0.steps > before && $0.steps <= store.steps }
            return
        }
        if road.isDone(steps: store.steps), !road.isDone(steps: before) {
            cheer()          // the confetti fall with the celebration, right after
        } else if road.stops.contains(where: { $0.steps > before && $0.steps <= store.steps }) {
            cheer()
        }
    }

    /// The bubble makes room for the jump.
    private func cheer() {
        remote.gesture(.cheers)
        withAnimation(.easeOut(duration: 0.2)) { jumping = true }
        Task {
            try? await Task.sleep(for: .seconds(2.1))
            withAnimation(.easeInOut(duration: 0.2)) { jumping = false }
        }
    }

    private func touch() {
        Haptic.light()
        if away { remote.back() }
        remote.gesture(.touched)
        store.touchSlo()
    }

    /// Her mouth moves for as long as one reads.
    private func speak(after delay: Double = 0) {
        Task {
            try? await Task.sleep(for: .seconds(delay))
            remote.talk(true)
            try? await Task.sleep(for: .seconds(min(3, 0.6 + Double(store.sloLine?.plain.count ?? 0) * 0.035)))
            remote.talk(false)
        }
    }

    // MARK: pieces

    private func bubble(_ line: SloLine, k: CGFloat) -> some View {
        Bubble(tail: 131 * k - 16) {
            SloWords(line).slo(20, .bold, relativeTo: .title3).lineLimit(4).minimumScaleFactor(0.8)
                .fixedSize(horizontal: false, vertical: !type.isAccessibilitySize)
                .frame(minWidth: 131 * k)
        }
        .dynamicTypeSize(...DynamicTypeSize.accessibility1)
        .id(line.id)
        .transition(still ? .opacity : .scale(scale: 0.9, anchor: .bottomLeading).combined(with: .opacity))
        .animation(.spring(duration: 0.35, bounce: 0.25), value: line.id)
    }

    private var topBar: some View {
        let s = store.history.streak
        return HStack(spacing: 8) {
            // without Health, or before it is read for the first time, the streak is not known: no «0 days»
            if store.knowsStreak {
            Plate(text: type.isAccessibilitySize ? "\(s.streak)" : SloVoice.days(s.streak)) { WorldObject(name: "gagliardetto_rosso", height: 22) }
                .accessibilityElement(children: .ignore)
                .accessibilityLabel("Serie: \(SloVoice.days(s.streak)) di fila").accessibilitySortPriority(6)
            Plate(text: type.isAccessibilitySize ? "\(s.jolly)" : "Jolly \(s.jolly)") { WorldObject(name: "jolly", height: 22, light: c.isNight ? .day : nil) }
                .accessibilityElement(children: .ignore)
                .accessibilityLabel("Jolly pronti: \(s.jolly)").accessibilitySortPriority(5)
            }
            Spacer(minLength: 0)
            RoundButton(drawing: .bars, label: "Storico", action: onHistory).accessibilitySortPriority(4)
            RoundButton(drawing: .sliders, label: "Impostazioni", action: onSettings).accessibilitySortPriority(3)
        }
        .frame(minHeight: 44)
    }

    @ViewBuilder private var card: some View {
        if store.lacksData {
            VStack(spacing: 10) {
                // tried on iOS 27: from here the permission comes back; the Health app does not list NEAT (simulator)
                Text("Impostazioni → Privacy e sicurezza → Salute → NEAT").slo(16, .bold, relativeTo: .callout).foregroundStyle(c.ink)
                    .multilineTextAlignment(.center)
                    .fixedSize(horizontal: false, vertical: true)
                RedButton("Apri Impostazioni", height: 52) {
                    if let url = URL(string: UIApplication.openSettingsURLString) { openURL(url) }
                }
            }
            .padding(EdgeInsets(top: 14, leading: 16, bottom: 18, trailing: 16))
            .paperCard(24)
            .accessibilitySortPriority(9)
        } else {
            let plan = store.plan, road = store.road, known = store.knowsToday
            VStack(alignment: .leading, spacing: 0) {
                let line = type.isAccessibilitySize ? AnyLayout(VStackLayout(alignment: .leading, spacing: 6)) : AnyLayout(HStackLayout(spacing: 6))
                line {
                    HStack(alignment: .firstTextBaseline, spacing: 5) {
                        Text(LocalFormat.integer(plan.steps)).slo(34, .heavy, relativeTo: .largeTitle).monospacedDigit()
                            .contentTransition(.numericText())
                        Text(plan.steps == 1 ? "passo" : "passi").slo(17, .semibold)
                    }
                    .foregroundStyle(c.ink).lineLimit(1).minimumScaleFactor(0.6)
                    .opacity(known ? 1 : 0).id(known)          // its place stays empty: never a 0 that is not true, nor a count from it
                    .accessibilityHidden(true)
                    if !type.isAccessibilitySize { Spacer(minLength: 4) }
                    lookButton.accessibilitySortPriority(7)
                }
                .frame(minHeight: 44)
                DayBar(progress: plan.progress, stops: road.stops.map { ($0.fraction, plan.steps >= $0.steps) }, done: plan.isDone)
                    .padding(.top, 4)
                ViewThatFits(in: .horizontal) {
                    HStack { goalText(plan); Spacer(); leftText(plan).opacity(known ? 1 : 0).id(known) }
                    VStack(alignment: .leading, spacing: 2) { goalText(plan); leftText(plan).opacity(known ? 1 : 0).id(known) }
                }
                .padding(.top, 9)
                .accessibilityHidden(true)
            }
            .padding(.horizontal, 16).padding(.vertical, 12)
            .paperCard(24)
            .overlay {
                Color.clear.allowsHitTesting(false).accessibilityElement()
                    .accessibilityLabel(summary(plan)).accessibilitySortPriority(9).accessibilityHidden(!known)
            }
            .animation(still || !known ? nil : .snappy, value: plan.steps)
        }
    }

    private func goalText(_ p: Plan) -> some View {
        Text("su \(LocalFormat.integer(p.goal))").slo(15, .semibold, relativeTo: .subheadline).monospacedDigit().foregroundStyle(c.muted)
    }
    private func leftText(_ p: Plan) -> some View {
        Text(p.isDone ? "Obiettivo raggiunto" : "\(LocalFormat.integer(p.minutes)) min alla bandierina")
            .slo(15, .semibold, relativeTo: .subheadline).monospacedDigit().foregroundStyle(c.ink)
    }

    private var lookButton: some View {
        Group {
            if away { SmallButton(title: "Torna da Slo", leading: "chevron.left") { remote.back() } }
            else {
                SmallButton(title: "Guarda avanti", trailing: "chevron.right") {
                    remote.ahead(stop: store.road.next(steps: store.steps)?.fraction, done: store.plan.isDone)
                }
            }
        }
        .fixedSize()
        .minimumScaleFactor(0.8)
    }

    private func summary(_ p: Plan) -> String {
        let stops = store.road.stops, taken = stops.filter { p.steps >= $0.steps }.count
        let words = ["nessuna", "una", "due", "tre"]
        return "\(LocalFormat.integer(p.steps)) passi su \(LocalFormat.integer(p.goal)), "
            + (p.isDone ? "obiettivo raggiunto" : "\(p.minutes) minuti alla bandierina")
            + ", \(words[min(3, taken)]) \(taken == 1 ? "tappa" : "tappe") su \(words[min(3, stops.count)])"
    }
}
