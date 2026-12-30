import StepTellerCore
import SwiftUI

/// Whether a celebration is about to come: `maybe`, the goal is taken and waits for its reading; `unread`, the cards are still being
/// checked, and iOS may take long to answer: hardly ever there is one. It usually answers at once: a sky dark for long, with Slo pointing
/// at it, is worse than fireworks that go out when the celebration comes.
enum PartyDue {
    case no, unread, maybe, sure
    /// Seconds the fireworks wait for it.
    var wait: Double { switch self { case .no: 0.2; case .unread: 2; case .maybe: 4; case .sure: 30 } }
}

/// Home (T-042): Slo in the illustrated world, what she says, and the comic interface around her.
struct HomeView: View {
    /// Settings, History or a celebration over it.
    let covered: Bool
    /// The launch screen is still fading, or Slo's big face is over her: she waits.
    var launching = false
    /// Slo's big face, at a launch from nothing (T-059).
    var face: OpeningFace?
    let party: PartyItem?
    let show: PartyShow
    let remote: WorldRemote
    /// Slo takes the flag now: true if the celebration starts from here, with her shout.
    let onFlag: () -> Bool
    /// It is about to: her shout waits for the last reading.
    let flagWaits: Bool
    /// The fireworks wait for the celebrations of this opening.
    var partyDue = PartyDue.no
    let onHistory: () -> Void
    let onSettings: () -> Void
    /// The year just walked (T-086).
    let onRecap: () -> Void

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
    /// The Home has been on screen: under the last panel of the introduction Slo has not walked yet, her words would come and go.
    @State private var met = false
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
    /// The steps already told by the number while she slept.
    @State private var numbered: Int?
    @State private var minute = 0
    @State private var jumping = false
    /// Slo is on her way: her words tell where she has arrived, so they wait for the number.
    @State private var walking = false
    /// The line changed on the way: VoiceOver says it when she arrives.
    @State private var untold = false
    /// The meadow under the new one, while the light changes.
    @State private var oldLight: SloLight?

    /// The fireworks on screen (T-086): one show for each opening, counted.
    @State private var fires: Int?
    @State private var shows = 0

    private var ready: Bool { phase == .active && !covered && face?.covers != true }

    private var bed: SloBed { store.bed }
    /// She is not yet as this hour wants her, or she is in a scene of her sleep: her words come after.
    private var unsettled: Bool { bed.isMoving || (bed.napDue && !store.lacksData) || bed.isDown != store.isSloAsleep() }
    /// Touched while she sleeps.
    @State private var nudges = 0
    /// How high she is in her shell, and the «z» over it.
    private static let lying: CGFloat = 95, zeds: CGFloat = 28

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
    var body: some View { sleep(sky(minutes(numbers(celebrations(scene))))) }

    private var scene: some View {
        GeometryReader { geo in
            let l = layout(geo), u = l.u
            ZStack(alignment: .topLeading) {
                RoadWorldView(scene: world(l), active: phase == .active && (!covered || party != nil), held: launching, behind: face?.hidesSlo == true, remote: remote,
                              onAway: { now in withAnimation(.easeOut(duration: 0.15)) { away = now } },
                              onTouch: touch, onArrive: arrived, onCheer: { if ready, speaking, !remote.isWalking { cheer() } })
                    .accessibilityHidden(true)
                SkyShade(safeTop: l.safeTop, u: u)
                meadow(oldLight ?? c.light, l)
                // a new light comes in over the old one, as in the world
                meadow(c.light, l).id(c.light).transition(.asymmetric(insertion: .opacity, removal: .identity))
                Group {
                    if party == nil ? !closing : !open { interface(l).transition(.opacity) }
                    // the number stays through the celebration of the goal
                    if party == nil ? !closing || (fromGoal && !large) : !open || (party?.isGoal == true && !large) { number(l).transition(.opacity) }
                }
                .opacity(face?.showsSigns == false ? 0.01 : 1)          // drawn, not seen: nothing left to prepare while she moves
                if let face, !face.isGone { OpeningFaceView(face: face, l: l, x: RoadWorld.sloX, light: c.light) }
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
        .onChange(of: store.plan) { _, _ in store.updateSloLine(); remote.count.show(remote.count.steps, share: nil) }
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
            // VoiceOver says it when it is seen, also as the first of the day
            if new.isNews { untold = false; if !walking, !flagWaits, !remote.isWalking { speak() }; return }
            if walking || flagWaits || remote.isWalking || unsettled { untold = true; return }
            speak()
            UIAccessibility.post(notification: .announcement, argument: L10n.plain(new.phrase))
        }
        .onChange(of: streak) { old, new in
            // today's day in a row, just taken: never at the first read, nor with Reduce Motion
            if ready, !still, new == old + 1, store.history.streak.todayReached, store.walkedSteps >= store.goal { streakJumps += 1 }
        }
        .onChange(of: jolly) { old, new in
            let s = store.history.streak
            if ready, !still, new == old + 1, s.todayReached, s.jollyEarnedDays.last == s.day, store.walkedSteps >= store.goal { jollyJumps += 1 }
        }
        .task(id: telling) {
            // seen, not only there: under the face or a card it does not count
            guard telling != nil, let line = store.sloLine else { return }
            // after what VoiceOver says of a screen just opened
            try? await Task.sleep(for: .seconds(0.6))
            guard !Task.isCancelled else { return }
            UIAccessibility.post(notification: .announcement, argument: L10n.plain(line.phrase))
            try? await Task.sleep(for: .seconds(2.4))
            if !Task.isCancelled { store.toldNews() }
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
                if store.hoursAreOld() { store.refreshHours() }
            }
        }
    }

    /// The night of the fireworks (T-086), or «Anteprima».
    private func sky(_ view: some View) -> some View {
        view
        .task(id: lighting) {
            guard let lighting else { return }
            // the celebration first; but if what it waits for does not come, not for ever
            try? await Task.sleep(for: .seconds(lighting.party.wait))
            guard !Task.isCancelled else { return }
            shows += 1
            fires = shows
        }
        .onChange(of: party) { _, now in if now != nil { fires = nil } }
        .onChange(of: isLit) { _, now in if !now { fires = nil } }
        .onChange(of: store.newsTurn) { _, _ in fires = nil }
        .onChange(of: phase) { _, now in
            // the next opening has a show and a greeting of its own
            if now == .background { fires = nil; store.greeted = nil }
        }
    }
    private var isLit: Bool { store.newYearNight() != nil }
    private struct Lighting: Equatable { let party: PartyDue }
    /// Lit and not begun yet, with the Home in sight.
    private var lighting: Lighting? {
        guard ready, !launching, party == nil, !closing, fires == nil, isLit else { return nil }
        return Lighting(party: flagWaits ? .sure : partyDue == .no && !store.knowsToday && !store.lacksData ? .maybe : partyDue)
    }

    // MARK: her sleep (T-085)

    private struct Turn: Equatable { let call: SloBed.Call; let wait: Double }
    /// Something to do, with her in sight and nothing else going on: never in the middle of a walk or of a celebration.
    private var turning: Turn? {
        _ = minute          // on the minute she may have to go to bed, or to get up
        guard ready, !launching, met, !away, !walking, !shouting, !jumping, party == nil, !closing, !backing, !flagWaits, let call = store.bedCall() else { return nil }
        let naps = store.naps()
        switch call {
        case .stand: return Turn(call: call, wait: 0)
        // a card may be coming, and she would have to get up again
        case .lie: return Turn(call: call, wait: max(naps ? 1 : 0.6, partyDue.wait))
        // in the morning the flag comes after, with her walk
        case .rise: return Turn(call: call, wait: naps ? 15 : min(2, max(0.6, partyDue.wait)))
        }
    }

    private func sleep(_ view: some View) -> some View {
        view
        .task(id: turning) {
            guard let turning else { return }
            try? await Task.sleep(for: .seconds(turning.wait))
            // a scene is seen from its beginning
            while remote.isLoading, !Task.isCancelled { try? await Task.sleep(for: .seconds(0.05)) }
            guard !Task.isCancelled else { return }
            // she has been seen waking up: she does not wave too
            if turning.call == .rise { greeted = true }
            withAnimation(.easeOut(duration: 0.2)) { store.answerBed(turning.call, still: still) }
            // without a scene nothing says that it has ended
            if still { settled() }
        }
        .onChange(of: bed.isMoving) { _, now in if !now { settled() } }
        .onChange(of: ready, initial: true) { _, now in bed.paused = !now }
        .onReceive(NotificationCenter.default.publisher(for: UIApplication.willEnterForegroundNotification)) { _ in
            store.dropYesterday()
            // a celebration was left open: she is still up in it, and goes to bed when it closes. Yesterday's goal goes away now (`RootView`)
            let kept = party != nil && !(party?.isGoal == true && store.isNewRoad)
            if kept { bed.set(.upAtOnce) } else { store.openBed() }
            // under a card only a new day moves her
            if !kept || store.isNewRoad { takePlace() }
        }
    }

    /// Her place and her number too, before she is seen: on a new day the road begins again, even if Health has not answered yet.
    private func takePlace() {
        let there = stays || still, place = place(there: there)
        if abs((remote.place ?? -1) - place) > 1e-6 { remote.stand(at: place) }
        // what is new since she was left is still to be told
        remote.count.show(there && store.knowsToday ? store.steps : store.walkedSteps, share: self.place(there: false))
    }
    private func place(there: Bool) -> Double {
        Road.place(now: store.knowsToday ? store.roadPosition : nil, left: store.road.position(steps: store.walkedSteps), there: there)
    }

    /// She sleeps where the steps of now want her: this is not the morning, nor has the goal been reached meanwhile.
    private var stays: Bool { bed.isDown && !reaches && store.isSloAsleep() }
    /// The steps of now are the first at the flag.
    private var reaches: Bool { store.knowsToday && store.road.isDone(steps: store.steps) && !store.road.isDone(steps: store.walkedSteps) }

    /// New steps in her sleep: only the numbers know. She changes place at an opening, or with the fade of a new day.
    private func sleepOn(opening: Bool) {
        let to = store.roadPosition, steps = store.steps
        // the last place told, not where she was left: at midnight that is home already
        let was = walkedTo?.place
        remote.count.show(steps, share: nil)
        numbered = steps
        // the morning, or already getting up: she walks when she stands
        guard stays, !bed.isMoving || bed.shell == .liesDown else { return }
        walkedTo = (to, steps)
        if opening || was.map({ to < $0 }) ?? true { remote.go(from: to, to: to, steps: steps, steps) }
        store.walkedSteps = steps
    }

    /// The end of a scene of her sleep.
    private func settled() {
        guard ready else { return }
        store.updateSloLine()
        walk()
        if !bed.isDown, !walking { speak(after: 0.2) }
        tell()
    }

    /// Her words are there: not on her way, nor with the road moved or a celebration.
    private var speaking: Bool { met && !away && !shouting && !walking && party == nil && !backing && !flagWaits && !unsettled }

    /// What she says by herself is on screen (T-078): which one, so that the time starts again when another takes its place (T-084).
    private var telling: String? {
        guard ready, speaking, let line = store.sloLine, line.isNews else { return nil }
        // the greeting comes back under the fireworks: it is told already
        if let night = store.newYearNight(), store.greeted == night, line == SloVoice.greeting(night) { return nil }
        return "\(line.id) \(store.newsTurn)"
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
        s.shell = bed.shell
        s.fires = fires
        s.top = l.top
        let feast = store.feast()
        s.falls = feast?.falls ?? .snow
        s.wear = feast?.wear ?? .nothing
        s.backdrop = feast?.backdrop(language: L10n.language)
        s.hidden = face?.hidesSlo == true
        s.appears = face?.cut == true && !still ? 0.15 : 0
        let card = TopSigns.Places(streak: streak, jolly: jolly, large: large).middle
        s.ticket = CGPoint(x: card.x * l.u, y: l.top + card.y * l.u)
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
        s.end = place(there: true)
        s.start = place(there: stays)
        return s
    }

    // MARK: story

    /// The numbers start from where Slo was left, even while something covers the Home and she cannot walk yet.
    private func startCount() {
        remote.count.read = { [store] n in
            let plan = Plan(goal: store.goal, steps: n, speed: store.speed, model: store.model)
            return DayCount.Words(left: L10n.text(HomeTexts.walk(plan)), short: L10n.text(HomeTexts.left(plan)), done: plan.isDone)
        }
        remote.count.show(store.walkedSteps, share: nil)
    }

    private func opened() {
        // a stop reached under a celebration has not been told yet
        store.openedHome(keepingStop: owesCheer)
        store.updateSloLine()
        walkedTo = nil
        numbered = nil
        // at each return a nap of its own
        if store.naps() { bed.set(.upAtOnce); bed.napDue = true } else { bed.napDue = false }
        // a new day not read yet: the road is not yesterday's any more
        let left = store.road.position(steps: store.walkedSteps)
        if !store.knowsToday, let share = remote.count.share, share > left { remote.go(from: left, to: left, steps: store.walkedSteps, store.walkedSteps) }
        walk(opening: true)
        if !met { withAnimation(.easeOut(duration: 0.2)) { met = true } }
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
        // she has just been seen waking up, or she sleeps
        if bed.isDown { greeted = true; return }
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
        // not in sight: it was yesterday's
        guard !still, phase == .active else { closing = false; return }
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
    private func walk(opening: Bool = false) {
        let to = store.roadPosition, steps = store.steps
        guard store.knowsToday, walkedTo?.place != to || walkedTo?.steps != steps else { return }
        if bed.isDown {
            // the flag is worth waking up for: she walks as soon as she is up
            guard reaches, store.isSloAsleep() else { return sleepOn(opening: opening) }
            store.standUp(still: still)
        }
        guard !bed.isMoving else { return }
        let from = walkedTo?.place ?? store.road.position(steps: store.walkedSteps), before = numbered ?? walkedTo?.steps ?? store.walkedSteps
        numbered = nil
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
        } else if !bed.isDown, road.stops.contains(where: { $0.steps > before && $0.steps <= store.steps }) {
            cheer()
        }
    }

    /// The line VoiceOver has not said yet; interrupted, at the next opening.
    private func tell() {
        guard untold, ready, !remote.isWalking, !unsettled, let line = store.sloLine else { return }
        untold = false
        UIAccessibility.post(notification: .announcement, argument: L10n.plain(line.phrase))
    }

    /// The bubble makes room for the jump.
    private func cheer() {
        guard !bed.isDown, !bed.isMoving else { return }
        remote.gesture(.cheers)
        withAnimation(.easeOut(duration: 0.2)) { jumping = true }
        Task {
            try? await Task.sleep(for: .seconds(2.1))
            withAnimation(.easeInOut(duration: 0.2)) { jumping = false }
        }
    }

    private func touch() {
        guard !unsettled || away else { return }
        Haptic.light()
        if bed.isDown, !still { nudges += 1 }
        if away { remote.back() }
        remote.gesture(.touched)
        store.touchSlo()
        // asleep her words stay the same: VoiceOver says them again
        if bed.isDown, let line = store.sloLine { UIAccessibility.post(notification: .announcement, argument: L10n.plain(line.phrase)) }
    }

    /// Her mouth moves for as long as one reads.
    private func speak(after delay: Double = 0) {
        Task {
            try? await Task.sleep(for: .seconds(delay))
            guard !bed.isDown, !unsettled else { return }
            remote.talk(true)
            try? await Task.sleep(for: .seconds(min(3, 0.6 + Double(store.sloLine.map { L10n.plain($0.phrase).count } ?? 0) * 0.035)))
            remote.talk(false)
        }
    }

    // MARK: pieces

    private func meadow(_ light: SloLight, _ l: HomeLayout) -> some View {
        ComicCanvas(area: CGRect(x: 0, y: (l.raised ?? 632) - 10, width: 393, height: 960 - (l.raised ?? 632)), u: l.u) { [halftone] cg in
            cg.field(light, top: l.raised, dots: halftone, bottom: 960)
        }
        .offset(y: l.base + l.drop * l.u)
    }

    @ViewBuilder private func interface(_ l: HomeLayout) -> some View {
        let u = l.u, down = bed.shell.isDown
        // what is over the bubble: the signs and the two buttons
        let over = l.top + 122 * u, head = down ? l.feet - Self.lying * u : l.head
        // asleep, her «z» go up from her head (they are in her drawing): the bubble stays over them
        let room = max(70, head - 20 - over - (down ? Self.zeds * u : 0))
        if away {
            backButton(l).transition(.opacity).accessibilitySortPriority(10)
        } else {
            if shouting {
                ComicCanvas(area: CGRect(x: 0, y: 320, width: 270, height: 130), u: u) { [halftone] in $0.shout(L10n.text(SloVoice.flagShout).uppercased(), dots: halftone) }
                    .offset(y: l.base).transition(still ? .opacity : .scale(scale: 0.7, anchor: UnitPoint(x: 0.3, y: 0.5)).combined(with: .opacity))
            } else if let line = store.sloLine, speaking {
                bubble(line, u: u, short: l.short)
                    .modifier(Jump(times: nudges, anchor: .bottomLeading, much: 1.05))
                    // her offer is a button, also for VoiceOver; before the frames, or it would be touched where it is not
                    .contentShape(Rectangle())
                    .onTapGesture { if line.id == SloVoice.offerId { openRecap() } }
                    .allowsHitTesting(line.id == SloVoice.offerId)
                    .accessibilityAddTraits(line.id == SloVoice.offerId ? .isButton : [])
                    .frame(maxWidth: l.size.width - 32, maxHeight: room, alignment: .bottomLeading)
                    .frame(height: room, alignment: .bottomLeading)
                    .offset(x: 16, y: over - (jumping ? 16 * u : 0))
                    .accessibilitySortPriority(10)
                    .transition(.opacity)
            }
            if let recap = store.recapPlate { plate(recap, l).transition(.opacity) }
            // Slo for VoiceOver: a touch on the drawing speaks to the world itself
            Color.clear.frame(width: (down ? 140 : 120) * u, height: (down ? Self.lying : 187) * u)
                .allowsHitTesting(false)
                .accessibilityElement().accessibilityLabel("Slo").accessibilityHint(L10n.plain("home.touch.vo"))
                .accessibilityAddTraits(.isButton).accessibilityAction { touch() }
                .accessibilityAction(named: Text(verbatim: L10n.text(HomeTexts.ahead))) { lookAhead() }
                .accessibilitySortPriority(8)
                .offset(x: (down ? 33 : 52) * u, y: head)
        }
        // without Health, or before it is read for the first time, the streak is not known: no «0 days»
        if store.knowsStreak { TopSigns(streak: streak, jumps: streakJumps, jolly: jolly, jollyJumps: jollyJumps, large: large, u: u).offset(y: l.top) }
        SignButton(sign: .bars, label: L10n.text("top.storico.vo"), center: CGPoint(x: 303, y: 82), u: u, action: onHistory).offset(y: l.top).accessibilitySortPriority(4)
        SignButton(sign: .sliders, label: L10n.text("set.title"), center: CGPoint(x: 355, y: 78), u: u, action: onSettings).offset(y: l.top).accessibilitySortPriority(3)

        HourStripView(look: HourStrip.Look(light: c.light, still: still, large: large, strong: contrast == .increased, u: u), hours: store.dayHours(),
                      waits: !ready || launching, remote: remote)
            .frame(width: HourStrip.area.width * u, height: HourStrip.area.height * u)
            .opacity(large && store.lacksData ? 0 : 1)
            .offset(y: l.base + HourStrip.area.minY * u)
            .allowsHitTesting(false).accessibilityHidden(true)
        if store.lacksData {
            healthCard(u)
                .onGeometryChange(for: CGFloat.self) { $0.size.height } action: { cardHeight = $0 }
                .padding(.horizontal, 16)
                .frame(height: l.base + cardFoot * u, alignment: .bottom)
        }
    }

    /// The way back to the year, for as long as it can be read.
    private func plate(_ title: Phrase, _ l: HomeLayout) -> some View {
        let u = l.u, text = L10n.text(title)
        return Button(action: openRecap) { Color.clear.frame(width: 150 * u, height: 50 * u).contentShape(Rectangle()) }
            .buttonStyle(PlateStyle(title: text, u: u))
            .accessibilityLabel(text)
            .accessibilitySortPriority(7)
            // low: beside her head it would cover the flag of a day at the goal
            .offset(x: 237 * u, y: l.feet - 80 * u)
    }
    private func openRecap() {
        Haptic.light()
        if store.sloLine?.id == SloVoice.offerId { store.toldNews() }
        onRecap()
    }

    @ViewBuilder private func number(_ l: HomeLayout) -> some View {
        let u = l.u, known = store.knowsToday
        if !store.lacksData {
            DayNumber(goal: L10n.text(HomeTexts.goal(store.goal)), aim: store.goal, truth: store.steps, large: large, halftone: halftone, ribbonScale: min(1.2, max(1, textScale)), left: party == nil ? !closing && !untoldFlag : !open && !untoldFlag, told: speaking && store.sloLine?.tellsGoalMinutes == true, u: u, count: remote.count)
                .offset(y: l.base)
                .opacity(known ? 1 : 0)          // its place stays empty: never a 0 that is not true
                .animation(nil, value: known)    // nor for as long as the light of the morning comes in
            Color.clear.frame(width: l.size.width - 32, height: (large ? 230 : 160) * u).allowsHitTesting(false)
                .accessibilityElement()
                .accessibilityLabel(L10n.plain(HomeTexts.spoken(store.plan))).accessibilitySortPriority(9).accessibilityHidden(!known)
                .offset(x: 16, y: l.base + (large ? 560 : 665) * u)
        }
    }

    private func bubble(_ line: SloLine, u: CGFloat, short: Bool) -> some View {
        Group {
            if large {
                // the largest letters with which the sentence is whole
                ViewThatFits(in: .vertical) {
                    ForEach([DynamicTypeSize.accessibility1, .xxxLarge, .xxLarge, .xLarge, .large, .medium, .small], id: \.self) { size in
                        said(line, u: u, short: short).fixedSize(horizontal: false, vertical: true).dynamicTypeSize(size)
                    }
                }
            } else {
                said(line, u: u, short: short).dynamicTypeSize(...DynamicTypeSize.accessibility1)
            }
        }
        .id(line.id)
        .transition(still ? .opacity : .scale(scale: 0.9, anchor: .bottomLeading).combined(with: .opacity))
        .animation(.spring(duration: 0.35, bounce: 0.25), value: line.id)
    }

    private func said(_ line: SloLine, u: CGFloat, short: Bool) -> some View {
        Bubble(tail: 112 * u - 16 - 6, tight: short) {
            SloWords(line.phrase).slo(short ? 19 : 20, .bold, relativeTo: .title3).lineLimit(large ? nil : short ? 3 : 4).minimumScaleFactor(0.7)
                .fixedSize(horizontal: false, vertical: true)
                .frame(minWidth: 112 * u)
        }
    }

    private func lookAhead() { remote.ahead(to: store.plan.isDone ? nil : store.road.next(steps: store.steps)?.fraction ?? 1) }

    /// Only when the finger has gone away from Slo, where she and her bubble were.
    private func backButton(_ l: HomeLayout) -> some View {
        Button { Haptic.light(); remote.back() } label: {
            Color.clear.frame(width: 184 * l.u, height: 50 * l.u).contentShape(Capsule())
        }
        .buttonStyle(BackStyle(u: l.u, large: large))
        .accessibilityLabel(L10n.plain(HomeTexts.back))
        .offset(x: 16 * l.u, y: l.feet - 64 * l.u)
    }

    private func healthCard(_ u: CGFloat) -> some View {
        VStack(spacing: 10) {
            // tried on iOS 27: from here the permission comes back; the Health app does not list NEAT (simulator)
            Text(L10n.text("home.health.path")).slo(16, .bold, relativeTo: .callout).foregroundStyle(c.ink)
                .multilineTextAlignment(.center)
                .fixedSize(horizontal: false, vertical: true)
            RedButton(L10n.text("home.health.button"), height: 52, u: u) {
                if let url = URL(string: UIApplication.openSettingsURLString) { openURL(url) }
            }
        }
        .padding(EdgeInsets(top: 14, leading: 16, bottom: 18, trailing: 16))
        .paperCard()
        .accessibilitySortPriority(9)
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

/// The days in a row and the Jolly days: only signs and numbers. VoiceOver says the words.
private struct TopSigns: View {
    /// Where the two signs are, in the measures of the drawing.
    struct Places {
        let days, jolly: String
        let large: Bool
        /// Of the days, and where the card begins.
        let width, card: CGFloat, scale: CGFloat
        init(streak: Int, jolly n: Int, large: Bool) {
            self.large = large
            days = LocalFormat.integer(streak); jolly = LocalFormat.integer(n)
            width = ComicType.width(days, large ? 44 : 38)
            card = width + (large ? 70 : 64)
            // the buttons begin at 279
            scale = min(1, 255 / (card + (large ? 35.5 : 31) + ComicType.width(jolly, large ? 36 : 29)))
        }
        /// The middle of the Jolly card, where an earned one flies.
        var middle: CGPoint { large ? CGPoint(x: 18 + (84 + width) * scale, y: 60 + 28.5 * scale) : CGPoint(x: 20 + (73.5 + width) * scale, y: 60 + (20 - 0.07 * width) * scale) }
        func placed(_ cg: CGContext, _ draw: () -> Void) {
            if large { cg.placed(18, 60, scale: scale, draw) } else { cg.placed(20, 60, turn: -4, slant: -5, scale: scale, draw) }
        }
    }
    let streak, jumps, jolly, jollyJumps: Int
    let large: Bool
    let u: CGFloat
    private static let area = CGRect(x: 0, y: 25, width: 290, height: 125)

    var body: some View {
        let p = Places(streak: streak, jolly: jolly, large: large), card = p.middle
        ZStack(alignment: .topLeading) {
            ComicCanvas(area: Self.area, u: u) { cg in p.placed(cg) { cg.daysSign(p.days, lit: streak > 0, large: large) } }
                .modifier(Jump(times: jumps, anchor: anchor(CGPoint(x: 39, y: 106))))
            ComicCanvas(area: Self.area, u: u) { cg in p.placed(cg) { cg.jollySign(p.jolly, full: jolly > 0, x: p.card, large: large) } }
                .modifier(Jump(times: jollyJumps, anchor: anchor(card)))
            Color.clear.frame(width: (card.x - 43.5) * u, height: 50 * u).allowsHitTesting(false)
                .accessibilityElement().accessibilityLabel(L10n.plain(Phrase("st.streak.vo", .number(streak), plural: streak))).accessibilitySortPriority(6)
                .offset(x: 16 * u, y: 60 * u)
            Color.clear.frame(width: 64 * u, height: 50 * u).allowsHitTesting(false)
                .accessibilityElement().accessibilityLabel(L10n.plain(Phrase("st.jolly.vo", .number(jolly)))).accessibilitySortPriority(5)
                .offset(x: (card.x - 17) * u, y: 60 * u)
        }
    }
    private func anchor(_ p: CGPoint) -> UnitPoint { UnitPoint(x: p.x / Self.area.width, y: (p.y - Self.area.minY) / Self.area.height) }
}

/// A small jump, when the streak goes up.
private struct Jump: ViewModifier {
    let times: Int
    let anchor: UnitPoint
    var much = 1.12
    func body(content: Content) -> some View {
        content.keyframeAnimator(initialValue: 1.0, trigger: times) { view, scale in
            view.scaleEffect(scale, anchor: anchor)
        } keyframes: { _ in
            CubicKeyframe(much, duration: 0.12)
            SpringKeyframe(1, duration: 0.4, spring: .bouncy)
        }
    }
}

/// The number that counts with the road, the goal's ribbon that fills up with it, and the minutes.
private struct DayNumber: View {
    let goal: String
    let aim: Int
    /// Today's steps: the count starts from 0 with the walk, and before it that 0 is not true.
    let truth: Int
    let large, halftone: Bool
    let ribbonScale: CGFloat
    /// Whether the note with the minutes, or «Obiettivo raggiunto!», is there.
    let left: Bool
    /// Slo is saying the same minutes: they go, and nothing else moves.
    let told: Bool
    let u: CGFloat
    let count: DayCount
    var body: some View {
        let steps = LocalFormat.integer(count.steps), word = L10n.text(HomeTexts.word(count.steps)), words = count.words, untrue = count.steps == 0 && truth > 0
        let filled: CGFloat = aim > 0 ? CGFloat(count.steps) / CGFloat(aim) : 1
        ZStack(alignment: .topLeading) {
            ZStack(alignment: .topLeading) {
                ComicCanvas(area: CGRect(x: 0, y: large ? 540 : 630, width: 393, height: 140), u: u) { [large, halftone, goal, ribbonScale] cg in
                    if large { cg.largeNumber(steps, word) } else { cg.number(steps, word.uppercased(), goal: goal, filled: filled, dots: halftone, ribbonScale: ribbonScale) }
                }
                .opacity(untrue ? 0 : 1)          // here too: with Reduce Motion the old number fades away
                .id(count.fades ? steps : "").transition(.opacity)
            }
            .animation(count.fades ? .easeInOut(duration: 0.3) : nil, value: steps)
            if large {
                VStack(alignment: .leading, spacing: 4) { Text(goal); Text(words.short).opacity(told && !words.done ? 0 : 1) }
                    .slo(15, .heavy).lineLimit(1).minimumScaleFactor(0.6).foregroundStyle(Comic.ink)
                    .padding(.horizontal, 14).padding(.vertical, 6)
                    .frame(width: 361 * u, height: 88 * u, alignment: .leading)
                    .background { RoundedRectangle(cornerRadius: 16 * u).fill(Comic.paper).strokeBorder(Comic.ink, lineWidth: 2.6 * u) }
                    .offset(x: 16 * u, y: 631 * u)
                    .accessibilityHidden(true)
            } else {
                MinutesPaper(text: words.left, red: words.done, goal: goal, truth: truth, scale: ribbonScale, u: u)
                    .opacity(words.done ? (left ? 1 : 0) : told ? 0 : 1)
            }
        }
        .animation(.easeOut(duration: 0.2), value: told)
        .opacity(untrue ? 0 : 1)
    }
}

/// The minutes on their paper: on its own, so it is laid out when they change and not at every step counted.
private struct MinutesPaper: View {
    let text: String
    let red: Bool
    let goal: String
    let truth: Int
    let scale, u: CGFloat
    var body: some View {
        // where today's number leaves it room, also while a shorter one is counting
        let places = NumberPlaces(LocalFormat.integer(truth), goal: goal, ribbonScale: scale), note = MinutesNote(text, after: places.end, scale: scale)
        ComicCanvas(area: CGRect(x: 100, y: 660, width: 293, height: 100), u: u) { [red] cg in cg.minutes(note, red: red) }
    }
}

private struct PlateStyle: ButtonStyle {
    let title: String
    let u: CGFloat
    func makeBody(configuration: Configuration) -> some View {
        configuration.label.background(alignment: .topLeading) {
            ComicCanvas(area: CGRect(x: -80, y: -14, width: 236, height: 80), u: u) { [title] in $0.yearPlate(title, right: 144, 6) }
                .offset(y: configuration.isPressed ? 2 * u : 0)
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
                    let back = L10n.text(HomeTexts.back), size = min(large ? 20 : 18, 18 * 104 / ComicType.width(back, 18, rounded: large))
                    cg.letters(back, 70, 25 + size * 0.38, size, Comic.ink, rounded: large)
                }
            }
        }
    }
}
