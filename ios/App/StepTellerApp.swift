import SwiftUI
import UserNotifications
import StepTellerCore

@main
struct StepTellerApp: App {
    @State private var store = StepTellerApp.makeStore()
    /// Opening animation: the scene is created once per process, so only at a cold launch.
    @State private var splash = Splash.prepareAtLaunch()
    @Environment(\.scenePhase) private var scenePhase

    var body: some Scene {
        WindowGroup {
            #if PROVA_RIVE
            // T-038: the Rive test page, only in the builds made from project-prova.yml; it replaces the whole app
            if ProvaRive.shared.aperta { ProvaRiveView { ProvaRive.shared.aperta = false } } else { root }
            #elseif DEBUG
            if UserDefaults.standard.object(forKey: "stepteller.debugWidget") != nil {
                WidgetPreviewScreen()          // Debug only: widget preview for the screenshots
            } else {
                root
            }
            #else
            root
            #endif
        }
    }

    // The splash lies above the app, which starts Health and the history underneath meanwhile.
    private var root: some View {
        RootView().environment(store)
            .overlay { if splash { SplashView { splash = false } } }
            // seasonal icon: after the splash, at every return to the foreground (iOS shows its alert)
            .onChange(of: splash) { _, showing in if !showing { store.requestIcon(since: store.launchedAt) } }
            .onChange(of: scenePhase) { _, phase in if phase == .active, !splash { store.requestIcon(since: Date()) } }
    }

    @MainActor
    private static func makeStore() -> StepsStore {
        let store = createStore()
        // Background wake-up before the evening reminder: registered here, while the app is still launching.
        ReminderRefreshTask.register { store }
        // A tapped notification opens the Home (set before launch ends, so a cold launch from a tap counts too).
        UNUserNotificationCenter.current().delegate = NotificationRouter.shared
        NotificationRouter.shared.onOpen = { store.homeRequests += 1 }
        return store
    }

    @MainActor
    private static func createStore() -> StepsStore {
        // Before creating the store: recognizes who already had the app from the saved keys.
        Onboarding.resolveAtLaunch()
        StepsStore.resolveFirstLine()          // who updates from 1.2 gets NEAT's first line once (T-023 §4)
        #if DEBUG
        // Debug only (simulator screenshots/tests): `-stepteller.debugSteps 7200`.
        if UserDefaults.standard.object(forKey: "stepteller.debugSteps") != nil {
            // `-stepteller.debugSteps -1`: Health without data (warning in Home).
            let raw = UserDefaults.standard.integer(forKey: "stepteller.debugSteps")
            let n = max(0, raw)
            if UserDefaults.standard.object(forKey: "stepteller.debugHistory") != nil {
                let start = Calendar.current.date(byAdding: .day, value: -23, to: Calendar.current.startOfDay(for: Date()))
                return StepsStore(provider: DebugStepsProvider(value: n), historyProvider: DebugHistoryProvider(todaySteps: n),
                                  streakStartOverride: start)
            }
            return StepsStore(provider: DebugStepsProvider(value: raw < 0 ? nil : n))
        }
        #endif
        // After the introduction check (a reinstall must ask the permissions again) and before the store:
        // streak start, goal history and settings come back from iCloud.
        var created: StepsStore?
        CloudBackup.start(onRestore: { created?.reloadSaved() },
                          onSettled: { Task { await created?.announceEvents() } })   // the gift waits for iCloud
        let health = HealthKitStepsProvider()
        let store = StepsStore(provider: health, workouts: health, historyProvider: health)
        created = store
        return store
    }
}
