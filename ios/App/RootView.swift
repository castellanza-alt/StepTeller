import StepTellerCore
import SwiftUI

enum AppPage { case history, settings }

/// Root of the app: the light (day, evening, night), Slo's introduction or the Home with History and Settings over it,
/// the celebrations. At a cold launch the Home is there from the first frame: no letters falling over it.
struct RootView: View {
    @Environment(StepsStore.self) private var store
    @Environment(\.scenePhase) private var scenePhase
    @Environment(\.accessibilityReduceMotion) private var still
    @AppStorage(ThemeMode.storageKey) private var themeModeRaw = ThemeMode.system.rawValue
    @State private var page: AppPage?
    /// Day (yyyy-MM-dd) of the last «Goal reached» celebration: one per day.
    @AppStorage("stepteller.celebratedDay") private var celebratedDay = ""
    @State private var goalParty: PartyItem?
    @State private var goalPartyDay = Date.distantPast
    /// 0.3 s between one celebration and the next (T-005 §1.1).
    @State private var popupPause = false
    /// Last launch (or return to the foreground): the celebration waits for a history reread since then,
    /// otherwise the streak would show today only («1 day in a row»).
    @State private var activeSince = Date()
    /// First launch not done yet; who used NEAT before meets Slo once (D-059); a replay only from Settings.
    @AppStorage(Onboarding.doneKey) private var onboardingDone = false
    @AppStorage(Onboarding.sloKey) private var sloMet = false
    @State private var replaying = false
    /// The introduction was done before Slo had an entrance: once more, once only. Decided at launch.
    @State private var meetingAgain = false
    /// The introduction is over: the Home is already under it, drawn, while it fades.
    @State private var leavingIntro = false
    @State private var remote = WorldRemote()
    /// The launch screen's blue, until the first frame is drawn: then it fades.
    @State private var launching = true
    /// The goal celebration waits for Slo to get to the flag.
    @State private var partyComing = false
    /// The card of the Jolly earned today that may show: Slo is at the flag that earned it.
    @State private var earnedCard: String?
    /// The blue is gone: Slo may go.
    @State private var launched = false
    /// Debug only: with fake steps (screenshots) the introduction does not show, unless `debugOnboarding`.
    private let skipIntro: Bool
    private let debugPath: Onboarding.Path?
    private let debugScreen: Int?

    init() {
        var first: AppPage?
        var skip = false, path: Onboarding.Path?, screen: Int?
        #if DEBUG
        let d = UserDefaults.standard
        if d.string(forKey: "stepteller.debugTab") != nil { first = .history }
        if d.object(forKey: "stepteller.debugSheet") != nil { first = .settings }
        // Screenshots: `-stepteller.debugOnboarding 0…7` opens the introduction on that screen; 0, or with
        // `-stepteller.debugExisting 1`, on the path of who already uses NEAT.
        if d.object(forKey: "stepteller.debugOnboarding") != nil {
            let n = min(max(d.integer(forKey: "stepteller.debugOnboarding"), 0), 7)
            screen = n
            path = n == 0 || d.bool(forKey: "stepteller.debugExisting") ? .existing : .new
        } else if ProcessInfo.processInfo.arguments.contains("-stepteller.debugSteps") {
            skip = true                    // also with `-1`, which UserDefaults does not read as a value
        }
        #endif
        _page = State(initialValue: first)
        _replaying = State(initialValue: path != nil)
        _meetingAgain = State(initialValue: !skip && path == nil && Onboarding.meetsAgain())
        skipIntro = skip
        debugPath = path
        debugScreen = screen
        if introPath != nil { IntroScene.prepare(entrance: path != .replay && (screen ?? 0) <= 1 && Onboarding.entranceDue) }
    }

    private var introPath: Onboarding.Path? {
        if replaying { return debugPath ?? .replay }
        if skipIntro { return nil }
        if !onboardingDone { return .new }
        return sloMet && !meetingAgain ? nil : .existing
    }
    private var showsIntro: Bool { introPath != nil }
    private var themeMode: ThemeMode { ThemeMode(rawValue: themeModeRaw) ?? .system }

    /// Celebration on screen: Jolly gift, used, earned, then the goal; only when it can be seen.
    private var party: PartyItem? {
        guard page == nil, !showsIntro else { return nil }
        if let goalParty { return goalParty }
        guard let item = store.popups.first, scenePhase == .active, !popupPause else { return nil }
        if isEarnedToday(item), earnedCard != item.id { return nil }
        return .jolly(item)
    }

    var body: some View {
        TimelineView(.everyMinute) { _ in
            let light = Self.debugLight ?? themeMode.light(now: AppClock.now(), phoneIsDark: Self.phoneIsDark)
            let palette = SloPalette.of(light)
            ZStack {
                palette.sky.ignoresSafeArea()
                if let introPath {
                    IntroView(path: introPath, startAt: debugScreen) { introDone() }.transition(.opacity).zIndex(4)
                }
                if introPath == nil || leavingIntro {
                    HomeView(covered: page != nil || party != nil || leavingIntro, launching: !launched, party: party, remote: remote,
                             onHistory: { show(.history) }, onSettings: { show(.settings) })
                        .accessibilityHidden(page != nil || party != nil)
                    if let party {
                        PartyView(item: party, onClose: closeParty).id(party.id).transition(.opacity).zIndex(1)
                            .onAppear { cheer(party) }
                    }
                    if let page {
                        Group {
                            switch page {
                            case .history: HistoryView { show(nil) }
                            case .settings: SettingsView(onBack: { show(nil) }, onReplayIntro: replay)
                            }
                        }
                        .simultaneousGesture(DragGesture(minimumDistance: 24, coordinateSpace: .global).onEnded { v in
                            // the usual swipe back from the edge
                            if v.startLocation.x < 28, v.translation.width > 70, abs(v.translation.width) > abs(v.translation.height) * 1.5 { show(nil) }
                        })
                        .transition(still ? .opacity : .move(edge: .trailing))
                        .zIndex(2)
                    }
                }
                if launching { Color(.launchBackground).ignoresSafeArea().allowsHitTesting(false).accessibilityHidden(true).transition(.opacity).zIndex(9) }
            }
            .environment(\.slo, palette)
            .animation(.easeInOut(duration: 0.8), value: light)
            // the Home has a dark shade behind the clock in every light: white signs
            .preferredColorScheme(page == nil && introPath == nil ? .dark : palette.colorScheme)
        }
        .onOpenURL { url in
            // widget: `stepteller://oggi` opens Home
            if url.scheme == "stepteller", url.host == "oggi" { show(nil) }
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
        .onAppear { celebrateIfNeeded() }
        .task(id: earnedWait) {
            earnedCard = nil
            guard let id = earnedWait else { return }
            // the walk starts with the steps that earned it, and her shout comes first
            try? await Task.sleep(for: .seconds(0.5))
            let walks = remote.isWalking
            while remote.isWalking, !Task.isCancelled { try? await Task.sleep(for: .seconds(0.2)) }
            if walks { try? await Task.sleep(for: .seconds(1.2)) }
            guard !Task.isCancelled else { return }
            withAnimation(.easeInOut(duration: 0.3)) { earnedCard = id }
        }
        .task {
            await FirstFrame.drawn()
            withAnimation(.easeOut(duration: 0.4)) { launching = false }
            try? await Task.sleep(for: .seconds(0.45))
            launched = true
        }
        .onChange(of: scenePhase) { _, phase in
            Task {
                if phase == .active { if !showsIntro { await store.becameActive() } }
                else if phase == .background { await store.becameInactive() }
            }
            if phase != .inactive { Task { await store.retireOldVoice() } }
            if phase == .active {
                activeSince = Date()
                store.dropYesterday()
                // a card left open yesterday is not today's
                if goalParty != nil, !Calendar.current.isDateInToday(goalPartyDay) { goalParty = nil }
                celebrateIfNeeded()
            }
        }
        .onChange(of: store.plan.isDone) { _, _ in celebrateIfNeeded() }
        .onChange(of: store.lastUpdate) { _, _ in celebrateIfNeeded() }
        .onChange(of: store.history.refreshedAt) { _, _ in celebrateIfNeeded() }
        .onChange(of: store.eventsCheckedAt) { _, _ in celebrateIfNeeded() }
        .onChange(of: store.homeRequests) { _, _ in show(nil) }      // a notification was tapped
        .onChange(of: page) { _, now in if now == nil { celebrateIfNeeded() } }
    }

    /// The phone's own appearance: the app's window follows Slo's light instead.
    private static var phoneIsDark: Bool { UIScreen.main.traitCollection.userInterfaceStyle == .dark }

    /// Debug only: `-stepteller.debugLight giorno|sera|notte`.
    private static var debugLight: SloLight? {
        #if DEBUG
        return UserDefaults.standard.string(forKey: "stepteller.debugLight").flatMap(SloLight.init(rawValue:))
        #else
        return nil
        #endif
    }

    private func show(_ new: AppPage?) {
        guard page != new else { return }
        withAnimation(still ? .easeOut(duration: 0.2) : .spring(duration: 0.38, bounce: 0)) { page = new }
    }

    private func replay() {
        page = nil
        withAnimation(.easeInOut(duration: 0.3)) { replaying = true }
    }

    private func introDone() {
        guard !leavingIntro else { return }
        leavingIntro = true
        Task {
            // time to draw the first frame of the road: the two scenes blend, no empty sky in between
            try? await Task.sleep(for: .seconds(0.25))
            withAnimation(.easeInOut(duration: 0.45)) {
                onboardingDone = true
                sloMet = true
                replaying = false
                meetingAgain = false
            }
            // also when she could not come in: the introduction is not shown again for this
            UserDefaults.standard.set(true, forKey: Onboarding.enteredKey)
            activeSince = Date()
            leavingIntro = false
            OldVoice.retireIcon()
        }
    }
}

extension RootView {
    private func isEarnedToday(_ item: JollyPopupItem) -> Bool { item.kind == .earned && item.day == DayKey.of(Date(), calendar: .current) }
    /// The Jolly earned today, first in the queue with nothing over the Home: its card would tell the ending of the walk.
    private var earnedWait: String? {
        guard let item = store.popups.first, isEarnedToday(item), page == nil, !showsIntro, scenePhase == .active else { return nil }
        return item.id
    }

    private func cheer(_ item: PartyItem) {
        Task {
            try? await Task.sleep(for: .seconds(0.45))
            if case .jolly(let j) = item, j.kind == .used { remote.gesture(.waves) } else { remote.gesture(.cheers) }
        }
    }

    /// The card on screen closed: 0.3 s, then the next one or, after the last, the goal celebration if it is due.
    private func closeParty() {
        if goalParty != nil {
            withAnimation(.easeInOut(duration: 0.3)) { goalParty = nil }
            return
        }
        withAnimation(.easeInOut(duration: 0.3)) { store.dismissPopup(); popupPause = true }
        Task {
            try? await Task.sleep(for: .seconds(0.3))
            withAnimation(.easeInOut(duration: 0.3)) { popupPause = false }
            // the reading that queued the pop-ups is the one the celebration waited for: no timing checks again
            celebrateIfNeeded(afterPopups: store.popups.isEmpty)
        }
    }

    /// The goal is taken, not celebrated yet, and nothing is in the way.
    private var partyDue: Bool {
        // only with a read of today: on wake-up the number may still be yesterday's
        // live state, not `scenePhase`: this also runs from tasks started earlier
        guard UIApplication.shared.applicationState == .active, goalParty == nil, page == nil, !showsIntro,
              store.goal > 0, store.plan.isDone, store.origin == .health,
              let read = store.lastUpdate, Calendar.current.isDateInToday(read)
        else { return false }
        return store.popups.isEmpty && !popupPause && celebratedDay != Self.dayName(Date())
    }
    private static func dayName(_ date: Date) -> String {
        let c = Calendar.current.dateComponents([.year, .month, .day], from: date)
        return String(format: "%04d-%02d-%02d", c.year ?? 0, c.month ?? 0, c.day ?? 0)
    }

    /// Celebration at the first launch after reaching the day's goal (only with Health steps).
    private func celebrateIfNeeded(afterPopups: Bool = false) {
        let item = PartyItem.goal(steps: store.steps, goal: store.goal, streak: store.history.streak.streak)
        #if DEBUG
        if UserDefaults.standard.object(forKey: "stepteller.debugCelebrate") != nil, goalParty == nil, store.steps > 0, page == nil {
            goalParty = item
            goalPartyDay = Date()
            return
        }
        #endif
        guard partyDue, !partyComing, let read = store.lastUpdate else { return }
        if !afterPopups {
            // a history reread since the app came up, and the Jolly pop-ups of this reading come first
            guard store.history.eventsReady, let history = store.history.refreshedAt, history >= activeSince,
                  let checked = store.eventsCheckedAt, checked >= activeSince, checked >= read
            else { return }
        }
        // Slo first gets to the flag
        partyComing = true
        Task {
            try? await Task.sleep(for: .seconds(still ? 0.3 : 1.2))
            let walks = remote.isWalking
            while remote.isWalking { try? await Task.sleep(for: .seconds(0.2)) }
            // time for her shout
            if walks { try? await Task.sleep(for: .seconds(1.2)) }
            partyComing = false
            // meanwhile the app may have left, a page or a Jolly card come up: still due, and what ends them asks again
            guard partyDue else { return }
            // told only now: with the app closed while she walks, it comes at the next opening
            celebratedDay = Self.dayName(Date())
            goalPartyDay = Date()
            withAnimation(.easeOut(duration: 0.25)) {
                goalParty = .goal(steps: store.steps, goal: store.goal, streak: store.history.streak.streak)
            }
        }
    }
}
