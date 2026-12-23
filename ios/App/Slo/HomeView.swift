import StepTellerCore
import SwiftUI

/// Home (T-042): Slo in the illustrated world, what she says, and the comic interface around her.
struct HomeView: View {
    /// Settings, History or a celebration over it.
    let covered: Bool
    /// The launch screen is still fading: she waits for it.
    var launching = false
    let party: PartyItem?
    let show: PartyShow
    let remote: WorldRemote
    /// Slo takes the flag now: true if the celebration starts from here, with her shout.
    let onFlag: () -> Bool
    /// It is about to: her shout waits for the last reading.
    let flagWaits: Bool
    let onHistory: () -> Void
    let onSettings: () -> Void

    @Environment(StepsStore.self) private var store
    @Environment(\.slo) private var c
    @Environment(\.scenePhase) private var phase
    @Environment(\.accessibilityReduceMotion) private var still
    @Environment(\.dynamicTypeSize) private var type
    @Environment(\.colorSchemeContrast) private var contrast
    @Environment(\.openURL) private var openURL
    @State private var away = false
    @State private var cardHeight: CGFloat = 125
    @ScaledMetric private var textScale: CGFloat = 1
    @State private var greeted = false
    /// Said hello at this opening: only once today's number is known.
    @State private var welcomed = false
    /// A stop reached under a Jolly card: Slo cheers when it closes.
    @State private var owesCheer = false
    /// She has taken the flag now: she shouts it.
    @State private var shouting = false
    /// A celebration is open or has just closed: its writing fades, then the Home comes back and Slo walks to her place.
    @State private var closing = false
    @State private var backing = false
    @State private var fromGoal = false
    @State private var short = false
    @State private var closed: Task<Void, Never>?
    /// The streak has just gone up, at the flag.
    @State private var streakJumps = 0
    /// And the Jolly earned with it.
    @State private var jollyJumps = 0
    @State private var walkedTo: (place: Double, steps: Int)?
    @State private var minute = 0
    @State private var jumping = false
    /// Slo is on her way: her words tell where she has arrived, so they wait for the number.
    @State private var walking = false
    /// The line changed on the way: VoiceOver says it when she arrives.
    @State private var untold = false
    /// The meadow under the new one, while the light changes.
    @State private var oldLight: SloLight?

    private var ready: Bool { phase == .active && !covered }

    /// Height of the «z» over her head.
    private static let zeds: CGFloat = 46

    private var large: Bool { type.isAccessibilitySize }
    private var halftone: Bool { contrast != .increased && !large }

    /// Where the card of the missing data ends: over the strip, or, with very large text, in its place (it has nothing to say).
    private var cardFoot: CGFloat { large ? 820 : 724 }

    private func layout(_ geo: GeometryProxy) -> HomeLayout {
        var l = HomeLayout(geo, party: open ? party : nil, large: large)
        if !open, store.lacksData { l.raised = cardFoot - cardHeight / l.u - 14 }
        return l
    }

    /// The celebration has the screen: before, during her shout, the Home is still the one of the walk.
    private var open: Bool { party != nil && show.past(show.score.open) }
    /// The flag is taken but the title still tells the day before: it changes while it is hidden.
    private var untoldFlag: Bool { flagWaits || (party?.isGoal == true && !open) || (store.plan.isDone && store.walkedSteps < store.goal) }

    // in pieces: Xcode 26.3 does not get through it as one expression
    var body: some View { minutes(numbers(celebrations(scene))) }

    private var scene: some View {
        GeometryReader { geo in
            let l = layout(geo), u = l.u
            ZStack(alignment: .topLeading) {
                RoadWorldView(scene: world(l), active: phase == .active && (!covered || party != nil), held: launching, remote: remote,
                              onAway: { now in withAnimation(.easeOut(duration: 0.15)) { away = now } },
                              onTouch: touch, onArrive: arrived)
                    .accessibilityHidden(true)
                shade(l)
                meadow(oldLight ?? c.light, l)
                // a new light comes in over the old one, as in the world
                meadow(c.light, l).id(c.light).transition(.asymmetric(insertion: .opacity, removal: .identity))
                if party == nil ? !closing : !open { interface(l).transition(.opacity) }
                // the number stays through the celebration of the goal
                if party == nil ? !closing || (fromGoal && !large) : !open || (party?.isGoal == true && !large) { number(l).transition(.opacity) }
            }
            .frame(width: l.size.width, height: l.size.height)
            .ignoresSafeArea()
            .animation(still ? .easeInOut(duration: 0.3) : .easeInOut(duration: !open ? 0.35 : party?.isGoal != true ? 0.45 : large ? 0.4 : 0.2), value: open)
        }
        .allowsHitTesting(party == nil)
        .dynamicTypeSize(...DynamicTypeSize.accessibility2)
    }

    private func celebrations(_ view: some View) -> some View {
        view
        .onChange(of: open) { _, now in if now { closed?.cancel(); closing = true; backing = false; fromGoal = party?.isGoal == true } else if party != nil { closing = false } }
        .onChange(of: party) { _, now in if let now { fromGoal = now.isGoal } }
        .onGeometryChange(for: Bool.self) { $0.safeAreaInsets.top < 30 } action: { short = $0 }
        .onChange(of: party) { old, now in if let old, now == nil { comeBack(from: old) } }
        .onAppear { startCount(); if ready { opened() } }
        .onChange(of: ready) { _, now in if now { opened() } else { leave() } }
    }

    private func numbers(_ view: some View) -> some View {
        view
        .onChange(of: store.roadPosition) { _, _ in if ready { walk() } }
        .onChange(of: store.plan) { _, _ in remote.count.show(remote.count.steps, share: nil) }
        .onChange(of: store.knowsToday) { _, now in if now, ready { walk(); welcome() } }
        .onChange(of: store.steps) { _, _ in store.updateSloLine(); if ready { walk() } }
        .onChange(of: store.goal) { _, _ in store.updateSloLine() }
        .onChange(of: store.lastUpdate) { _, _ in store.updateSloLine() }
        .onChange(of: store.history.refreshedAt) { _, _ in store.updateSloLine() }
    }

    private func minutes(_ view: some View) -> some View {
        view
        .onChange(of: store.sloLine) { old, new in
            guard let new, old != nil, ready, old?.id != new.id else { return }
            if walking || flagWaits || remote.isWalking { untold = true; return }
            speak()
            UIAccessibility.post(notification: .announcement, argument: new.plain)
        }
        .onChange(of: streak) { old, new in
            // today's day in a row, just taken: never at the first read, nor with Reduce Motion
            if ready, !still, new == old + 1, store.history.streak.todayReached, store.walkedSteps >= store.goal { streakJumps += 1 }
        }
        .onChange(of: jolly) { old, new in
            let s = store.history.streak
            if ready, !still, new == old + 1, s.todayReached, s.jollyEarnedDays.last == s.day, store.walkedSteps >= store.goal { jollyJumps += 1 }
        }
        .task(id: c.light) {
            try? await Task.sleep(for: .seconds(1))
            if !Task.isCancelled { oldLight = c.light }
        }
        .task(id: ready) {
            // the hour changes the situation (evening, night) with the app open
            // on the minute, as the light and her sleep
            while ready, !Task.isCancelled {
                let gone = AppClock.now().timeIntervalSinceReferenceDate.truncatingRemainder(dividingBy: 60)
                try? await Task.sleep(for: .seconds(60.05 - gone))
                minute += 1
                store.updateSloLine()
            }
        }
    }

    /// Until Slo gets to the flag today does not count: it would tell the ending.
    private var streak: Int {
        store.history.streak.shownStreak(arrived: store.walkedSteps >= store.goal && !untoldFlag, today: Calendar.current.startOfDay(for: Date()))
    }

    private var jolly: Int {
        store.history.streak.shownJolly(arrived: store.walkedSteps >= store.goal && !untoldFlag, today: Calendar.current.startOfDay(for: Date()))
    }

    private func world(_ l: HomeLayout) -> RoadWorld.Scene {
        var s = RoadWorld.Scene()
        s.light = c.light
        s.stops = store.road.stops.map(\.fraction)
        s.feet = l.feet
        // where Slo stands higher the mountain goes up with her
        s.moon = l.raised == nil && !l.short && !open
        s.asleep = store.isSloAsleep() && party == nil && !flagWaits
        s.ticket = CGPoint(x: 80 * l.u, y: l.top + 163 * l.u)
        if let party {
            let score = show.score, still = large || (l.short && !party.isGoal), zoom: CGFloat = still ? 1 : l.short ? 1.08 : 1.18
            if party.isGoal {
                s.forward = show.past(score.leap) ? 70 : 0
                if open { s.focus = .init(anchor: 182, x: large ? 182 : l.short ? 166 : 150, zoom: zoom) }
                s.rays = open && contrast != .increased
            } else if case .jolly(let j) = party {
                // right after the goal she stays near the pole, as far as the painted world allows
                s.forward = show.afterGoal ? jollyForward : 0
                s.focus = .init(anchor: 112 + s.forward, x: still ? 112 : 128, zoom: zoom)
                s.rays = j.kind != .used && contrast != .increased
                s.flagHidden = true
                if show.past(score.card) { s.card = j.kind == .used ? .used : j.kind == .gift ? .gift : .earned }
            }
        }
        s.still = still
        let left = store.road.position(steps: store.walkedSteps)
        s.end = store.knowsToday ? store.roadPosition : left
        s.start = min(left, s.end)
        return s
    }

    // MARK: story

    /// The numbers start from where Slo was left, even while something covers the Home and she cannot walk yet.
    private func startCount() {
        remote.count.read = { [store] n in
            let plan = Plan(goal: store.goal, steps: n, speed: store.speed, model: store.model)
            return DayCount.Words(place: store.road.whereNow(steps: n), left: plan.isDone ? HomeTexts.done : HomeTexts.left(LocalFormat.integer(plan.minutes)), done: plan.isDone)
        }
        remote.count.show(store.walkedSteps, share: nil)
    }

    private func opened() {
        // a stop reached under a celebration has not been told yet
        store.openedHome(keepingStop: owesCheer)
        store.updateSloLine()
        walkedTo = nil
        // a new day not read yet: the road is not yesterday's any more
        let left = store.road.position(steps: store.walkedSteps)
        if !store.knowsToday, let share = remote.count.share, share > left { remote.go(from: left, to: left, steps: store.walkedSteps, store.walkedSteps) }
        walk()
        tell()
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
        if !remote.isWalking, !backing { speak(after: 0.4) }          // else when she arrives
    }

    /// How far she stays from her place under a Jolly that comes right after the goal: only where the world is enlarged.
    private var jollyForward: CGFloat { large || short ? 0 : 56 }

    /// The celebration is over: the Home comes back with today's day in a row, and last her words.
    private func comeBack(from old: PartyItem) {
        closed?.cancel()
        guard !still else { closing = false; return }
        let forward: CGFloat = old.isGoal ? 70 : show.afterGoal ? jollyForward : 0
        backing = forward > 0
        closed = Task {
            try? await Task.sleep(for: .seconds(0.35))
            guard !Task.isCancelled else { return }
            withAnimation(.easeOut(duration: 0.2)) { closing = false }
            try? await Task.sleep(for: .seconds(0.1))
            guard !Task.isCancelled else { return }
            if case .jolly(let j) = old { if j.kind != .used { jollyJumps += 1 } } else { streakJumps += 1 }
            guard forward > 0 else { return }
            try? await Task.sleep(for: .seconds(RoadWorld.backTime(forward)))
            guard !Task.isCancelled else { return }
            withAnimation(.spring(duration: 0.35, bounce: 0.25)) { backing = false }
            if ready { speak(after: 0.2) }
        }
    }

    private func leave() { remote.talk(false) }

    /// From where she was left (0 on a new day) to now.
    private func walk() {
        let to = store.roadPosition, steps = store.steps
        guard store.knowsToday, walkedTo?.place != to || walkedTo?.steps != steps else { return }
        let from = walkedTo?.place ?? store.road.position(steps: store.walkedSteps), before = walkedTo?.steps ?? store.walkedSteps
        walkedTo = (to, steps)
        remote.go(from: min(from, to), to: to, steps: min(before, steps), steps)
        if remote.isWalking { walking = true }          // `arrived` ends it, also when she is there at once
    }

    private func arrived() {
        guard !remote.isWalking else { return }          // off again meanwhile
        let last = store.walkedSteps
        if ready, store.road.isDone(steps: store.steps), !store.road.isDone(steps: last) {
            store.walkedSteps = store.steps
            if onFlag() { walking = false; return }
            store.walkedSteps = last
        }
        if walking {
            withAnimation(still ? .easeOut(duration: 0.2) : .spring(duration: 0.35, bounce: 0.25)) { walking = false }
            if ready { speak(after: 0.2) }
            tell()
        }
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
            // already celebrated today, or not a day of Health: only her shout
            if !still { withAnimation(.spring(duration: 0.3, bounce: 0.4)) { shouting = true } }
            Task { try? await Task.sleep(for: .seconds(2.1)); withAnimation(.easeOut(duration: 0.2)) { shouting = false } }
            cheer()          // the confetti fall with the celebration, right after
        } else if road.stops.contains(where: { $0.steps > before && $0.steps <= store.steps }) {
            cheer()
        }
    }

    /// The line VoiceOver has not said yet; interrupted, at the next opening.
    private func tell() {
        guard untold, ready, !remote.isWalking, let line = store.sloLine else { return }
        untold = false
        UIAccessibility.post(notification: .announcement, argument: line.plain)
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
        // asleep her words stay the same: VoiceOver says them again
        if store.isSloAsleep(), !remote.isWalking, let line = store.sloLine { UIAccessibility.post(notification: .announcement, argument: line.plain) }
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

    private func meadow(_ light: SloLight, _ l: HomeLayout) -> some View {
        ComicCanvas(area: CGRect(x: 0, y: (l.raised ?? 632) - 10, width: 393, height: 960 - (l.raised ?? 632)), u: l.u) { [halftone] cg in
            cg.meadow(light, top: l.raised, dots: halftone, bottom: 960)
        }
        .offset(y: l.base + l.drop * l.u)
    }

    /// Dark behind the clock and the battery, over any cloud.
    private func shade(_ l: HomeLayout) -> some View {
        let full = max(20, l.safeTop - 12), all = full + 46 * l.u
        return LinearGradient(stops: [.init(color: Comic.shade.opacity(0.58), location: 0), .init(color: Comic.shade.opacity(0.58), location: full / all),
                                      .init(color: Comic.shade.opacity(0), location: 1)], startPoint: .top, endPoint: .bottom)
            .frame(height: all).allowsHitTesting(false).accessibilityHidden(true)
    }

    @ViewBuilder private func interface(_ l: HomeLayout) -> some View {
        let u = l.u, known = store.knowsToday, asleep = store.isSloAsleep()
        // what is over the bubble: the plates, the ticket or the two buttons
        let over = l.top + (large || !store.knowsStreak ? 122 : 186) * u, room = max(70, l.head - 20 - over)
        if away {
            backButton(l).transition(.opacity).accessibilitySortPriority(10)
        } else {
            if shouting {
                ComicCanvas(area: CGRect(x: 0, y: 320, width: 270, height: 130), u: u) { [halftone] in $0.shout(SloVoice.flagShout.uppercased(), dots: halftone) }
                    .offset(y: l.base).transition(still ? .opacity : .scale(scale: 0.7, anchor: UnitPoint(x: 0.3, y: 0.5)).combined(with: .opacity))
            } else if let line = store.sloLine, !walking, party == nil, !backing, !flagWaits {
                // asleep, her «z» go up from her head (they are in her drawing): the bubble stays over them
                let tiny = asleep && large && l.short, over = tiny ? over - 6 : over
                let room = asleep ? max(76, room - Self.zeds * u + (tiny ? 6 : 0)) : room
                bubble(line, u: u, short: l.short, largest: tiny ? .xLarge : .accessibility1)
                    .frame(maxWidth: l.size.width - 32, maxHeight: room, alignment: .bottomLeading)
                    .frame(height: room, alignment: .bottomLeading)
                    .offset(x: 16, y: over - (jumping ? 16 * u : 0))
                    .allowsHitTesting(false)
                    .accessibilitySortPriority(10)
                    .transition(.opacity)
            }
            // Slo for VoiceOver: a touch on the drawing speaks to the world itself
            Color.clear.frame(width: 120 * u, height: 187 * u)
                .allowsHitTesting(false)
                .accessibilityElement().accessibilityLabel("Slo").accessibilityHint("Tocca per farla parlare")
                .accessibilityAddTraits(.isButton).accessibilityAction { touch() }
                .accessibilityAction(named: Text(verbatim: HomeTexts.ahead)) { lookAhead() }
                .accessibilitySortPriority(8)
                .offset(x: 52 * u, y: l.head)
        }
        // without Health, or before it is read for the first time, the streak is not known: no «0 days»
        if store.knowsStreak { TopSigns(streak: streak, jumps: streakJumps, jolly: jolly, jollyJumps: jollyJumps, large: large, halftone: halftone, known: known, hold: untoldFlag ? store.road.whereNow(steps: max(0, store.goal - 1)) : nil, u: u, count: remote.count).offset(y: l.top) }
        SignButton(sign: .bars, label: "Storico", center: CGPoint(x: 303, y: 82), u: u, action: onHistory).offset(y: l.top).accessibilitySortPriority(4)
        SignButton(sign: .sliders, label: "Impostazioni", center: CGPoint(x: 355, y: 78), u: u, action: onSettings).offset(y: l.top).accessibilitySortPriority(3)

        DayStripView(look: DayStrip.Look(light: c.light, unknown: store.lacksData, still: still, u: u), start: min(store.road.position(steps: store.walkedSteps), 1), remote: remote)
            .frame(width: DayStrip.area.width * u, height: DayStrip.area.height * u)
            .opacity(large && store.lacksData ? 0 : 1)
            .offset(y: l.base + (DayStrip.area.minY + (large && !store.lacksData ? 12 : 0)) * u)
            .allowsHitTesting(false).accessibilityHidden(true)
        if store.lacksData {
            healthCard(u)
                .onGeometryChange(for: CGFloat.self) { $0.size.height } action: { cardHeight = $0 }
                .padding(.horizontal, 16)
                .frame(height: l.base + cardFoot * u, alignment: .bottom)
        }
    }

    @ViewBuilder private func number(_ l: HomeLayout) -> some View {
        let u = l.u, known = store.knowsToday
        if !store.lacksData {
            DayNumber(goal: HomeTexts.goal(LocalFormat.integer(store.goal)), large: large, halftone: halftone, ribbonScale: min(1.2, max(1, textScale)), left: party == nil ? !closing && !untoldFlag : !open && !untoldFlag, u: u, count: remote.count)
                .offset(y: l.base)
                .opacity(known ? 1 : 0)          // its place stays empty: never a 0 that is not true
            Color.clear.frame(width: l.size.width - 32, height: (large ? 230 : 160) * u).allowsHitTesting(false)
                .accessibilityElement()
                .accessibilityLabel(summary(store.plan)).accessibilitySortPriority(9).accessibilityHidden(!known)
                .offset(x: 16, y: l.base + (large ? 560 : 665) * u)
        }
    }

    /// `largest`: how far the words follow «Larger Text»; less where they would not fit whole.
    private func bubble(_ line: SloLine, u: CGFloat, short: Bool, largest: DynamicTypeSize) -> some View {
        Bubble(tail: 112 * u - 16 - 6, tight: short) {
            SloWords(line).slo(short ? 19 : 20, .bold, relativeTo: .title3).lineLimit(short ? 3 : 4).minimumScaleFactor(0.7)
                .fixedSize(horizontal: false, vertical: !large)
                .frame(minWidth: 112 * u)
        }
        .dynamicTypeSize(...largest)
        .id(line.id)
        .transition(still ? .opacity : .scale(scale: 0.9, anchor: .bottomLeading).combined(with: .opacity))
        .animation(.spring(duration: 0.35, bounce: 0.25), value: line.id)
    }

    private func lookAhead() { remote.ahead(to: store.plan.isDone ? nil : store.road.next(steps: store.steps)?.fraction ?? 1) }

    /// Only when the finger has gone away from Slo, where she and her bubble were.
    private func backButton(_ l: HomeLayout) -> some View {
        Button { Haptic.light(); remote.back() } label: {
            Color.clear.frame(width: 184 * l.u, height: 50 * l.u).contentShape(Capsule())
        }
        .buttonStyle(BackStyle(u: l.u, large: large))
        .accessibilityLabel(HomeTexts.back)
        .offset(x: 16 * l.u, y: l.feet - 64 * l.u)
    }

    private func healthCard(_ u: CGFloat) -> some View {
        VStack(spacing: 10) {
            // tried on iOS 27: from here the permission comes back; the Health app does not list NEAT (simulator)
            Text("Impostazioni → Privacy e sicurezza → Salute → NEAT").slo(16, .bold, relativeTo: .callout).foregroundStyle(c.ink)
                .multilineTextAlignment(.center)
                .fixedSize(horizontal: false, vertical: true)
            RedButton("Apri Impostazioni", height: 52, u: u) {
                if let url = URL(string: UIApplication.openSettingsURLString) { openURL(url) }
            }
        }
        .padding(EdgeInsets(top: 14, leading: 16, bottom: 18, trailing: 16))
        .paperCard(24)
        .accessibilitySortPriority(9)
    }

    private func summary(_ p: Plan) -> String {
        let stops = store.road.stops, taken = stops.filter { p.steps >= $0.steps }.count
        let words = ["nessuna", "una", "due", "tre"]
        return "\(LocalFormat.integer(p.steps)) \(HomeTexts.word(p.steps)) su \(LocalFormat.integer(p.goal)), "
            + (p.isDone ? "obiettivo raggiunto" : "\(p.minutes) \(p.minutes == 1 ? "minuto" : "minuti") alla bandierina")
            + ", \(words[min(3, taken)]) \(taken == 1 ? "tappa" : "tappe") su \(words[min(3, stops.count)])"
    }
}

/// Where things are: the panel holds to the bottom, the title to the safe area, all in the Designer's measures (points of a
/// 393 × 852 screen) times `u`; the landscape grows in between.
struct HomeLayout {
    let size: CGSize, safeTop: CGFloat
    /// The meadow starts higher, and straight (very large text, no Health); how much lower than there it is in a celebration.
    var raised: CGFloat?, drop: CGFloat = 0
    var u: CGFloat { size.width / 393 }
    /// An iPhone with the Home button: less height.
    var short: Bool { safeTop < 30 }
    var base: CGFloat { size.height - 852 * u + (short ? 11 * u : 0) }
    var top: CGFloat { safeTop - 59 * u }
    var feet: CGFloat { base + ((raised.map { $0 - 16 } ?? 631) + drop) * u }
    var head: CGFloat { feet - 187 * u }

    init(_ geo: GeometryProxy, party: PartyItem?, large: Bool) {
        size = CGSize(width: geo.size.width, height: geo.size.height + geo.safeAreaInsets.top + geo.safeAreaInsets.bottom)
        safeTop = geo.safeAreaInsets.top
        if large { raised = 542 }
        guard let party else { return }
        // very large text: just over the button; the words of a Jolly take the place of the number
        drop = large ? (short ? 707 : 692) - 542 : party.isGoal ? 0 : -65
    }
}

// MARK: pieces

/// The days with how much of the road is done, and the Jolly days.
private struct TopSigns: View {
    let streak, jumps, jolly, jollyJumps: Int
    let large, halftone, known: Bool
    /// Her shout is on: the line of before.
    let hold: String?
    let u: CGFloat
    let count: DayCount
    var body: some View {
        let place = !known ? "" : count.words.done ? hold ?? count.words.place : count.words.place
        ZStack(alignment: .topLeading) {
            if large {
                let a = LocalFormat.integer(streak), b = LocalFormat.integer(jolly)
                let w = [a, b].map { 60 + ComicType.width($0, 32, rounded: true) }
                ComicCanvas(area: CGRect(x: 0, y: 55, width: 281, height: 70), u: u) { cg in
                    cg.plate(a, x: 16, width: w[0], size: 32, jolly: false)
                    cg.plate(b, x: 26 + w[0], width: w[1], size: 32, jolly: true, full: jolly > 0)
                }
                .modifier(Jump(times: jumps, anchor: UnitPoint(x: 0.2, y: 0.5)))
            } else {
                ZStack(alignment: .topLeading) {
                    ComicCanvas(area: CGRect(x: 0, y: 25, width: 290, height: 125), u: u) { [halftone] cg in
                        cg.title(SloVoice.days(streak).uppercased(), place.uppercased(), dots: halftone)
                    }
                    .id(place).transition(.opacity)
                }
                .animation(.easeInOut(duration: 0.2), value: place)
                .modifier(Jump(times: jumps, anchor: UnitPoint(x: 0.35, y: 0.5)))
                ComicCanvas(area: CGRect(x: 0, y: 120, width: 240, height: 75), u: u) { cg in
                    cg.ticket("\(HomeTexts.jolly.uppercased()) \(LocalFormat.integer(jolly))", full: jolly > 0)
                }
                .modifier(Jump(times: jollyJumps, anchor: UnitPoint(x: 0.35, y: 0.5)))
            }
            Color.clear.frame(width: (large ? 104 : 200) * u, height: 60 * u).allowsHitTesting(false)
                .accessibilityElement().accessibilityLabel("Serie: \(SloVoice.days(streak)) di fila" + (place.isEmpty ? "" : ". \(place)")).accessibilitySortPriority(6)
                .offset(x: 16 * u, y: 60 * u)
            Color.clear.frame(width: 110 * u, height: (large ? 60 : 44) * u).allowsHitTesting(false)
                .accessibilityElement().accessibilityLabel("Jolly pronti: \(jolly)").accessibilitySortPriority(5)
                .offset(x: (large ? 130 : 20) * u, y: (large ? 60 : 138) * u)
        }
    }
}

/// A small jump, when the streak goes up.
private struct Jump: ViewModifier {
    let times: Int
    let anchor: UnitPoint
    func body(content: Content) -> some View {
        content.keyframeAnimator(initialValue: 1.0, trigger: times) { view, scale in
            view.scaleEffect(scale, anchor: anchor)
        } keyframes: { _ in
            CubicKeyframe(1.12, duration: 0.12)
            SpringKeyframe(1, duration: 0.4, spring: .bouncy)
        }
    }
}

/// The number that counts with the road, the goal and the minutes.
private struct DayNumber: View {
    let goal: String
    let large, halftone: Bool
    let ribbonScale: CGFloat
    /// Whether the ribbon with the minutes, or «Obiettivo raggiunto!», is there.
    let left: Bool
    let u: CGFloat
    let count: DayCount
    var body: some View {
        let steps = LocalFormat.integer(count.steps), word = HomeTexts.word(count.steps), words = count.words
        ZStack(alignment: .topLeading) {
            ZStack(alignment: .topLeading) {
                ComicCanvas(area: CGRect(x: 0, y: large ? 540 : 630, width: 393, height: 140), u: u) { [large, halftone, goal, ribbonScale] cg in
                    if large { cg.largeNumber(steps, word) } else { cg.number(steps, word.uppercased(), goal: goal, dots: halftone, ribbonScale: ribbonScale) }
                }
                .id(count.fades ? steps : "").transition(.opacity)
            }
            .animation(count.fades ? .easeInOut(duration: 0.3) : nil, value: steps)
            if large {
                VStack(alignment: .leading, spacing: 4) { Text(goal); Text(words.left) }
                    .slo(15, .heavy).lineLimit(1).minimumScaleFactor(0.6).foregroundStyle(Comic.ink)
                    .padding(.horizontal, 14).padding(.vertical, 6)
                    .frame(width: 361 * u, height: 88 * u, alignment: .leading)
                    .background { RoundedRectangle(cornerRadius: 16 * u).fill(Comic.paper).strokeBorder(Comic.ink, lineWidth: 2.6 * u) }
                    .offset(x: 16 * u, y: 631 * u)
                    .accessibilityHidden(true)
            } else {
                ComicCanvas(area: CGRect(x: 0, y: 795, width: 393, height: 57), u: u) { [ribbonScale] cg in
                    cg.ribbon(words.left, 24, 812, size: 12.5 * ribbonScale, turn: -1.5, red: words.done)
                }
                .opacity(left || !words.done ? 1 : 0)
            }
        }
    }
}

/// History and Settings: an ink blot with a white circle. Drawn smaller on small screens, never touched on less than 44 × 44.
private struct SignButton: View {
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

private struct BackStyle: ButtonStyle {
    let u: CGFloat
    let large: Bool
    func makeBody(configuration: Configuration) -> some View {
        let down = configuration.isPressed
        configuration.label.background(alignment: .topLeading) {
            ComicCanvas(area: CGRect(x: -4, y: -4, width: 192, height: 62), u: u) { [large] cg in
                let pill = CGPath(roundedRect: CGRect(x: 0, y: 0, width: 184, height: 50), cornerWidth: 25, cornerHeight: 25, transform: nil)
                cg.placed(0, 4) { cg.ink(pill, Comic.ink) }
                cg.placed(0, down ? 3 : 0) {
                    cg.ink(pill, Comic.paper, 2.8)
                    cg.ink(.drawing("M22,17 L14,25 L22,33"), nil, 3.4)
                    UIGraphicsPushContext(cg)
                    UIImage(named: "testina")?.draw(in: CGRect(x: 30, y: 9, width: 32, height: 32))
                    UIGraphicsPopContext()
                    let size = min(large ? 20 : 18, 18 * 104 / ComicType.width(HomeTexts.back, 18, rounded: large))
                    cg.letters(HomeTexts.back, 70, 25 + size * 0.38, size, Comic.ink, rounded: large)
                }
            }
        }
    }
}
