import StepTellerCore
import SwiftUI

enum AppPage { case history, settings, recap }

/// Root of the app: the light (day, evening, night), Slo's introduction or the Home with History and Settings over it,
/// the celebrations. At a cold launch the Home is there from the first frame, under Slo's big face when it comes (`OpeningFace`).
struct RootView: View {
    @Environment(StepsStore.self) private var store
    @Environment(\.scenePhase) private var scenePhase
    @Environment(\.accessibilityReduceMotion) private var still
    @Environment(\.colorSchemeContrast) private var contrast
    @AppStorage(ThemeMode.storageKey) private var themeModeRaw = ThemeMode.system.rawValue
    @State private var page: AppPage?
    /// The year as it was when it was opened (T-086).
    @State private var recap: YearRecap?
    /// Day (yyyy-MM-dd) of the last «Goal reached» celebration: one per day.
    @AppStorage("stepteller.celebratedDay") private var celebratedDay = ""
    /// The celebration going on, its clock, and the day it is of.
    @State private var onStage: PartyItem?
    @State private var show = PartyShow()
    @State private var stageDay = Date.distantPast
    /// One is due and waits for Slo to stop.
    @State private var partyComing = false
    /// Slo is at the flag and the reading of the Jolly days is not over: her shout waits for it.
    @State private var flagWaits = false
    /// Last launch (or return to the foreground): the celebration waits for a history reread since then,
    /// otherwise the streak would show today only («1 day in a row»).
    @State private var activeSince = Date()
    /// First launch not done yet; who used NEAT before meets Slo once (D-059); a replay only from Settings.
    @AppStorage(Onboarding.doneKey) private var onboardingDone = false
    @AppStorage(Onboarding.sloKey) private var sloMet = false
    @State private var replaying = false
    /// The introduction was done before Slo had an entrance: once more, once only. Decided at launch.
    @State private var meetingAgain = false
    /// This launch has decided already: a window that iOS makes again is not a new launch.
    private static var opened = false
    /// The introduction is over: the Home is already under it, drawn, while it fades.
    @State private var leavingIntro = false
    @State private var remote = WorldRemote()
    /// History or Settings have scrolled: the clock is on their own ground.
    @State private var clockOnPage = false
    /// The launch screen's blue, until the first frame is drawn: then it fades.
    @State private var launching = true
    /// The blue is gone, and Slo's big face with it: she may go.
    @State private var launched = false
    /// Slo's big face over the Home, from the second launch on (T-059).
    @State private var face: OpeningFace?
    /// Debug only: with fake steps (screenshots) the introduction does not show, unless `debugOnboarding`.
    private let skipIntro: Bool
    private let debugPath: Onboarding.Path?
    private let debugScreen: Int?

    init(_ store: StepsStore) {
        var first: AppPage?
        var skip = false, path: Onboarding.Path?, screen: Int?
        #if DEBUG
        let d = UserDefaults.standard
        if d.string(forKey: "stepteller.debugTab") != nil { first = .history }
        if d.object(forKey: "stepteller.debugSheet") != nil { first = .settings }
        // Screenshots: `-stepteller.debugOnboarding 0…8` opens the introduction on that screen; 0, or with
        // `-stepteller.debugExisting 1`, on the path of who already uses NEAT.
        if d.object(forKey: "stepteller.debugOnboarding") != nil {
            let n = min(max(d.integer(forKey: "stepteller.debugOnboarding"), 0), 8)
            screen = n
            path = n == 0 || d.bool(forKey: "stepteller.debugExisting") ? .existing : .new
        } else if ProcessInfo.processInfo.arguments.contains("-stepteller.debugSteps") {
            // also with `-1`, which UserDefaults does not read as a value. `-stepteller.debugLaunch 1`: the true launch, with those steps
            skip = !d.bool(forKey: "stepteller.debugLaunch")
        }
        #endif
        _page = State(initialValue: first)
        _replaying = State(initialValue: path != nil)
        let meets = !skip && path == nil && Onboarding.meetsAgain(), saved = UserDefaults.standard
        let launches = !skip && path == nil && !Self.opened, done = saved.bool(forKey: Onboarding.doneKey), met = saved.bool(forKey: Onboarding.sloKey)
        _meetingAgain = State(initialValue: meets)
        skipIntro = skip
        debugPath = path
        debugScreen = screen
        let meetsHer = path != nil || (!skip && (!done || !met || meets))
        if !Self.opened, !meetsHer { store.openBed() }
        // asleep, or about to be seen getting up: her face, awake, would make no sense (D-098)
        if launches, !store.bed.isDown, Opening.showsFace(introDone: done, sloMet: met, meetsAgain: meets), Onboarding.showsCloseUp {
            _face = State(initialValue: OpeningFace())
            IntroScene.prepare()
        }
        if introPath != nil, path != .replay, (screen ?? 0) <= 1, Onboarding.entranceDue { IntroScene.prepare() }
    }

    private var introPath: Onboarding.Path? {
        if replaying { return debugPath ?? .replay }
        if skipIntro { return nil }
        if !onboardingDone { return .new }
        return sloMet && !meetingAgain ? nil : .existing
    }
    private var showsIntro: Bool { introPath != nil }
    private var themeMode: ThemeMode { ThemeMode(rawValue: themeModeRaw) ?? .system }

    /// Celebration on screen, only where it can be seen.
    private var party: PartyItem? { page == nil && !showsIntro ? onStage : nil }

    var body: some View {
        TimelineView(.everyMinute) { _ in
            let light = light
            let palette = SloPalette.of(light, strong: contrast == .increased)
            // the pages over it keep the theme that was chosen, also on the night of the fireworks
            let ground = SloPalette.of(themeLight, strong: contrast == .increased)
            ZStack {
                palette.sky.ignoresSafeArea()
                if let introPath {
                    IntroView(path: introPath, startAt: debugScreen, launching: !launched) { introDone() }.transition(.opacity).zIndex(4)
                }
                if introPath == nil || leavingIntro {
                    HomeView(covered: page != nil || party != nil || leavingIntro, launching: !launched, face: face, party: party, show: show, remote: remote, onFlag: takeFlag, flagWaits: flagWaits,
                             partyDue: partyDue, onHistory: { show(.history) }, onSettings: { show(.settings) }, onRecap: openRecap)
                        .accessibilityHidden(page != nil || party != nil)
                    if let party {
                        PartyView(item: party, show: show, onClose: closeParty).id(party.id).transition(.opacity).zIndex(1)
                    }
                    if let page {
                        Group {
                            switch page {
                            case .history: HistoryView { show(nil) }
                            case .settings: SettingsView(onBack: { show(nil) }, onReplayIntro: replay)
                            case .recap: if let recap { WrapView(recap: recap, unit: store.unit, startAt: Self.debugPanel ?? 0) { show(nil) } }
                            }
                        }
                        .simultaneousGesture(DragGesture(minimumDistance: 24, coordinateSpace: .global).onEnded { v in
                            // the usual swipe back from the edge
                            if v.startLocation.x < 28, v.translation.width > 70, abs(v.translation.width) > abs(v.translation.height) * 1.5 { show(nil) }
                        })
                        .environment(\.slo, ground)
                        .transition(still ? .opacity : .move(edge: .trailing))
                        .zIndex(2)
                    }
                }
                if launching { Color(.launchBackground).ignoresSafeArea().allowsHitTesting(false).accessibilityHidden(true).transition(.opacity).zIndex(9) }
            }
            .environment(\.slo, palette)
            .animation(.easeInOut(duration: page == nil ? 0.8 : 0.3), value: light)
            .onPreferenceChange(ClockOnPage.self) { clockOnPage = $0 }
            // a dark shade is behind the clock over every landscape: white signs. The Health sheet follows Slo's light
            .preferredColorScheme(store.asksHealth || (page != nil && clockOnPage) ? (page == nil ? palette : ground).colorScheme : .dark)
        }
        // covered or left, she does not wait: the Home is there
        .onReceive(NotificationCenter.default.publisher(for: UIApplication.willResignActiveNotification)) { _ in face?.end() }
        .onReceive(NotificationCenter.default.publisher(for: UIAccessibility.voiceOverStatusDidChangeNotification)) { _ in
            if UIAccessibility.isVoiceOverRunning { face?.end() }
        }
        .onChange(of: still) { _, now in if now { face?.end() } }
        .onOpenURL { url in
            // widget: `stepteller://oggi` opens Home
            if url.scheme == "stepteller", url.host == "oggi" { openHome() }
        }
        // Health, observation and reminders start only once the introduction is done.
        .task(id: showsIntro) {
            // Health does not wait for it: just switched on, iOS may take many seconds to answer
            Task { await store.retireOldVoice() }
            if !showsIntro { await store.start() }
            // and its first answer may be an empty list: once more, later
            try? await Task.sleep(for: .seconds(20))
            if !Task.isCancelled { await store.retireOldVoice() }
        }
        .onAppear {
            Self.opened = true
            // launched by iOS in the background, and seen only hours later
            if let last = store.bed.opened, abs(last.timeIntervalSinceNow) > 60, onStage == nil { store.openBed() }
            // the notification that launched the app may have been told before this view was there
            if store.homeRequests > 0 { openHome() }
            face?.load(night: light == .night, wear: store.feast()?.wear ?? .nothing)
            callParty()
        }
        .onChange(of: store.popups.first) { _, _ in callParty() }
        .onChange(of: store.walkedSteps) { _, _ in callParty() }
        .onChange(of: show.now) { _, _ in markSeen() }
        .task {
            await FirstFrame.drawn()
            if let face, !store.bed.isDown, await face.isReady() {
                withAnimation(.easeOut(duration: OpeningFace.melts)) { launching = false }
                await face.play()
            } else {
                face?.end()
                withAnimation(.easeOut(duration: 0.4)) { launching = false }
                try? await Task.sleep(for: .seconds(0.45))
            }
            launched = true
            if UIApplication.shared.applicationState == .active { Onboarding.launched() }
        }
        .onReceive(Self.comingBack) { _ in dropOldGoal() }
        .onChange(of: scenePhase) { _, phase in
            Task {
                if phase == .active { if !showsIntro { await store.becameActive() } }
                else if phase == .background { await store.becameInactive() }
            }
            if phase != .inactive { Task { await store.retireOldVoice() } }
            if phase == .active {
                activeSince = Date()
                store.dropYesterday()
                dropOldGoal()
                markSeen()
                callParty()
            } else if phase == .background, onStage != nil { show.finish() }
        }
        .onChange(of: store.plan.isDone) { _, _ in callParty() }
        .onChange(of: store.lastUpdate) { _, _ in callParty() }
        .onChange(of: store.history.refreshedAt) { old, _ in
            callParty()
            if old == nil, Self.debugPanel != nil { openRecap() }
        }
        .onChange(of: store.eventsCheckedAt) { _, _ in callParty() }
        .onChange(of: store.homeRequests) { _, _ in openHome() }      // a notification was tapped
        .onChange(of: page) { _, now in
            if now == nil { markSeen(); callParty() } else if onStage != nil { show.finish() }
        }
    }

    /// Under the fireworks it is night, whatever theme was chosen (T-086).
    private var light: SloLight { Self.debugLight ?? (store.newYearNight() != nil && !showsIntro ? .night : themeLight) }
    private var themeLight: SloLight { Self.debugLight ?? themeMode.light(now: AppClock.now(), phoneIsDark: Self.phoneIsDark) }

    /// The phone's own appearance: the app's window follows Slo's light instead.
    private static var phoneIsDark: Bool { UIScreen.main.traitCollection.userInterfaceStyle == .dark }

    private static let comingBack = NotificationCenter.default.publisher(for: UIApplication.willEnterForegroundNotification)
    /// A goal left open yesterday is not today's: it goes away before it is seen.
    private func dropOldGoal() {
        guard onStage?.isGoal == true, !Calendar.current.isDateInToday(stageDay) || store.isNewRoad else { return }
        show.stop()
        onStage = nil
    }

    /// Debug only: `-stepteller.debugLight giorno|sera|notte`.
    private static var debugLight: SloLight? {
        #if DEBUG
        return UserDefaults.standard.string(forKey: "stepteller.debugLight").flatMap(SloLight.init(rawValue:))
        #else
        return nil
        #endif
    }

    private func openRecap() {
        guard let new = store.recap() else { return }
        recap = new
        show(.recap)
    }

    /// Debug only: `-stepteller.debugRecap 0…4`, the year open on that panel.
    private static var debugPanel: Int? {
        #if DEBUG
        return UserDefaults.standard.object(forKey: "stepteller.debugRecap") == nil ? nil : UserDefaults.standard.integer(forKey: "stepteller.debugRecap")
        #else
        return nil
        #endif
    }

    private func show(_ new: AppPage?) {
        guard page != new else { return }
        withAnimation(still ? .easeOut(duration: 0.2) : .spring(duration: 0.38, bounce: 0)) { page = new }
    }

    /// From a widget or a notification one wants the Home: Slo's face gives way.
    private func openHome() {
        face?.end()
        show(nil)
    }

    private func replay() {
        page = nil
        withAnimation(.easeInOut(duration: 0.3)) { replaying = true }
    }

    /// Slo has run off the road of the introduction: the next panel is the Home, with her in her place.
    private func introDone() {
        guard showsIntro, !leavingIntro else { return }
        leavingIntro = true
        let cut = PanelCut()
        var now = Transaction()
        now.disablesAnimations = true
        withTransaction(now) {
            onboardingDone = true
            sloMet = true
            replaying = false
            meetingAgain = false
            // before Health is reread for the Home: with a quick answer, afterwards that reading would seem an old one
            activeSince = Date()
        }
        // also when she could not come in: the introduction is not shown again for this
        UserDefaults.standard.set(true, forKey: Onboarding.enteredKey)
        store.metAwake()
        Task {
            // time to draw the Home behind the picture
            try? await Task.sleep(for: .seconds(0.25))
            await cut?.run(still: still)
            leavingIntro = false
            callParty()
            OldVoice.retireIcon()
        }
    }
}

// MARK: celebrations

extension RootView {
    /// The next celebration that may show now: Jolly days used, gift, earned before today; then the flag; last the Jolly earned
    /// with it, whose card would tell the ending. `queued`: the reading that queued the cards is the one the flag waits for.
    private func nextParty(queued: Bool = false) -> PartyItem? {
        // live state, not `scenePhase`: this also runs from tasks started earlier
        guard UIApplication.shared.applicationState == .active, page == nil, !showsIntro, !leavingIntro else { return nil }
        let card = store.popups.first, lastly = card.map(isEarnedToday) ?? false
        if let card, !lastly { return .jolly(card) }
        if goalDue(queued: queued) { return .goal(steps: store.steps, goal: store.goal, streak: store.history.streak.streak) }
        guard let card, celebratedDay == Self.dayName(Date()) || !store.plan.isDone else { return nil }
        return .jolly(card)
    }
    private func isEarnedToday(_ item: JollyPopupItem) -> Bool { item.kind == .earned && item.day == DayKey.of(Date(), calendar: .current) }

    /// The goal is taken and not celebrated yet (only with Health steps), and Slo is at the flag.
    private var goalTaken: Bool {
        // only with a read of today: on wake-up the number may still be yesterday's
        guard store.goal > 0, store.plan.isDone, store.walkedSteps >= store.goal, store.origin == .health,
              let read = store.lastUpdate, Calendar.current.isDateInToday(read), celebratedDay != Self.dayName(Date())
        else { return false }
        return true
    }
    private func goalDue(queued: Bool) -> Bool {
        guard goalTaken, let read = store.lastUpdate else { return false }
        if queued { return true }
        // a history reread since the app came up, and the Jolly events of this reading checked
        guard store.history.eventsReady, let history = store.history.refreshedAt, history >= activeSince,
              let checked = store.eventsCheckedAt, checked >= activeSince, checked >= read
        else { return false }
        return true
    }

    /// One may still come at this opening: what it depends on is not read yet, or it is taken and waits for Slo.
    private var partyDue: PartyDue {
        if partyComing || onStage != nil || store.popups.first != nil { return .sure }
        if store.origin == .health && goalTakenToday { return .maybe }
        // also without steps: after midnight a Jolly may have been used for yesterday
        return (store.eventsCheckedAt ?? .distantPast) < activeSince ? .unread : .no
    }
    private var goalTakenToday: Bool { store.plan.isDone && celebratedDay != Self.dayName(Date()) }

    private static func dayName(_ date: Date) -> String {
        let c = Calendar.current.dateComponents([.year, .month, .day], from: date)
        return String(format: "%04d-%02d-%02d", c.year ?? 0, c.month ?? 0, c.day ?? 0)
    }

    /// Something changed: if a celebration is due, it comes when Slo has stopped.
    private func callParty() {
        #if DEBUG
        // `-stepteller.debugCelebrate goal|used|last|earned|gift`: that card, at once
        if let card = UserDefaults.standard.string(forKey: "stepteller.debugCelebrate"), onStage == nil, !partyComing, store.steps > 0, page == nil {
            if store.bed.isDown {
                partyComing = true
                Task { while !launched { try? await Task.sleep(for: .seconds(0.1)) }; await wakeHer(); partyComing = false; callParty() }
                return
            }
            let day = DayKey.of(AppClock.now(), minusDays: card == "used" ? 9 : 1, calendar: .current)
            switch card {
            case "used", "last": raise(.jolly(JollyPopupItem(event: StreakEvent(kind: .jollyUsed, day: day, streak: 22, jolly: card == "used" ? 2 : 0), count: 1)))
            case "earned": raise(.jolly(JollyPopupItem(event: StreakEvent(kind: .jollyEarned, day: day, streak: 15, jolly: 3), count: 1)))
            case "gift": raise(.jolly(.gift(streak: 22, jolly: 4)))
            default: raise(.goal(steps: store.steps, goal: store.goal, streak: store.history.streak.streak))
            }
            return
        }
        #endif
        guard onStage == nil, !partyComing, !flagWaits, nextParty() != nil else { return }
        partyComing = true
        Task {
            // the walk starts with the steps, and at launch after the blue
            try? await Task.sleep(for: .seconds(still ? 0.3 : 0.6))
            while !launched { try? await Task.sleep(for: .seconds(0.1)) }
            repeat {
                await wakeHer()
                while remote.isWalking {
                    while remote.isWalking { try? await Task.sleep(for: .seconds(0.2)) }
                    // time for what she does when she arrives
                    try? await Task.sleep(for: .seconds(1.2))
                }
                // the app left and came back meanwhile: she may be asleep again
            } while store.bed.isDown && nextParty() != nil
            partyComing = false
            // meanwhile the app may have left, or a page come up: still due, and what ends them asks again
            guard onStage == nil, !flagWaits, let item = nextParty() else { return }
            raise(item)
        }
    }

    /// Asleep, she gets up first: what she is told before she stands is lost (T-085).
    private func wakeHer() async {
        guard store.bed.isDown || store.bed.isMoving else { return }
        store.standUp(still: still)          // nothing, if she is getting up already
        try? await Task.sleep(for: .seconds(still ? 0.3 : 0.1))
        while store.bed.isMoving { try? await Task.sleep(for: .seconds(0.05)) }
        // the walk that waited for her begins now
        try? await Task.sleep(for: .seconds(0.1))
    }

    /// Slo takes the flag now: her shout opens the celebration.
    private func takeFlag() -> Bool {
        guard onStage == nil, !flagWaits, goalTaken else { return false }
        let away = remote.isAway
        if !away, let item = nextParty() { raise(item, shouts: item.isGoal); return true }
        // the view comes back to her first; the streak and the Jolly days of this reading take a moment
        if away { remote.back() }
        flagWaits = true
        Task {
            if away { try? await Task.sleep(for: .seconds(0.75)) }
            for _ in 0..<30 {
                if let item = nextParty() {
                    flagWaits = false
                    if onStage == nil { raise(item, shouts: item.isGoal) }
                    return
                }
                guard page == nil, UIApplication.shared.applicationState == .active else { break }
                try? await Task.sleep(for: .seconds(0.1))
            }
            withAnimation(.easeInOut(duration: 0.2)) { flagWaits = false }
            callParty()
        }
        return true
    }

    private func raise(_ item: PartyItem, shouts: Bool = false, after previous: PartyItem? = nil) {
        stageDay = Date()
        withAnimation(.easeInOut(duration: previous == nil && !still ? 0.45 : 0.3)) {
            onStage = item
            show.begin(item, shouts: shouts, after: previous, still: still, remote: remote)
        }
        markSeen()
    }

    /// Told only when its button is there: with the app closed before, it comes at the next opening.
    private func markSeen() {
        guard let party, show.past(show.score.button), UIApplication.shared.applicationState == .active else { return }
        switch party {
        case .goal:
            celebratedDay = Self.dayName(stageDay)
            // taken at night with the app away, its notification waits for 08:00: she has just told it
            EventNotifier.withdraw([StreakEvent(kind: .goalReached, day: DayKey.of(stageDay, calendar: .current), streak: 0, jolly: 0)])
        case .jolly(let card): store.sawPopup(card)
        }
    }

    /// The celebration on screen was closed: straight to the next one, or back to the Home.
    private func closeParty() {
        guard let old = onStage else { return }
        if case .jolly = old { store.dismissPopup() }
        if let next = nextParty(queued: !old.isGoal) {
            raise(next, after: old)
        } else {
            show.stop()
            withAnimation(.easeInOut(duration: still ? 0.3 : 0.35)) { onStage = nil }
        }
    }
}
