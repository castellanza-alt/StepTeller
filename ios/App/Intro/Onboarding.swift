import StepTellerCore
import UIKit

/// State of the introduction (UserDefaults, on this phone only).
enum Onboarding {
    static let doneKey = "stepteller.onboarding.done"
    /// Health permission already asked (by the introduction or, for existing users, by the old launch).
    static let healthAskedKey = "stepteller.onboarding.healthAsked"
    /// Slo already met (2.0, D-059): who used NEAT before sees her opening once.
    static let sloKey = "stepteller.slo.met"
    /// Slo's entrance in close-up already seen (T-040): once, even if the introduction is left halfway.
    static let enteredKey = "stepteller.slo.entered"
    /// «No, grazie» to the evening reminder: the app does not ask for the notifications by itself.
    static let declinedKey = "stepteller.slo.notificationsDeclined"

    /// Slo has still to come in, and can be seen doing it: not with Reduce Motion, not with VoiceOver.
    /// `again`: also who has seen her (`Opening`).
    @MainActor static func entranceDue(again: Bool = false) -> Bool {
        (again || !UserDefaults.standard.bool(forKey: enteredKey)) && !UIAccessibility.isReduceMotionEnabled && !UIAccessibility.isVoiceOverRunning
    }

    /// Who finished an introduction from before the entrance (1.261.1) sees the path of who updates once more, only to meet her
    /// (Director, 23/12/2026). If she cannot come in, the matter is closed without showing anything.
    @MainActor static func meetsAgain(_ defaults: UserDefaults = .standard) -> Bool {
        guard defaults.bool(forKey: doneKey), defaults.bool(forKey: sloKey), !defaults.bool(forKey: enteredKey) else { return false }
        if entranceDue() { return true }
        defaults.set(true, forKey: enteredKey)
        return false
    }

    /// Installed from TestFlight, known before the first screen (`Opening`). Debug: `-stepteller.debugTestFlight 1` as from TestFlight, `0` as from the store.
    static let isTestFlight: Bool = {
        #if DEBUG
        if UserDefaults.standard.object(forKey: "stepteller.debugTestFlight") != nil { return UserDefaults.standard.bool(forKey: "stepteller.debugTestFlight") }
        #endif
        return Opening.isTestFlight(receipt: Bundle.main.appStoreReceiptURL?.lastPathComponent,
                                    hasProfile: Bundle.main.path(forResource: "embedded", ofType: "mobileprovision") != nil)
    }()

    /// Keys the app has always saved: if at least one exists, the app was already installed.
    private static let existingUserKeys = [
        "stepteller.goal", "stepteller.goalHistory", "stepteller.streak.start", "stepteller.speed",
        "stepteller.reminder.on", "stepteller.reminder.minutes", "stepteller.calibration.v1",
        ThemeMode.storageKey, "stepteller.celebratedDay",
    ]

    /// Call at launch **before** creating `StepsStore` (which saves the streak start right away).
    /// The first time it decides once and for all: existing user → first launch already done.
    /// Looks at saved values only, not at launch arguments.
    static func resolveAtLaunch(_ defaults: UserDefaults = .standard) {
        guard defaults.object(forKey: doneKey) == nil else { return }
        let saved = Bundle.main.bundleIdentifier.flatMap { defaults.persistentDomain(forName: $0) } ?? [:]
        let existing = existingUserKeys.contains { saved[$0] != nil }
        defaults.set(existing, forKey: doneKey)
        if existing { defaults.set(true, forKey: healthAskedKey) }
    }

    /// The screens of each path (numbers of the scene).
    enum Path: Equatable {
        case new, existing, replay
        /// Without the second, how to be addressed, where it changes nothing.
        var screens: [Int] {
            let all = switch self {
            case .new: [1, 2, 3, 4, 5, 6, 7]
            case .existing: [0, 1, 2, 3, 7]
            case .replay: [1, 2, 3, 7]
            }
            return L10n.addressMatters ? all : all.filter { $0 != 2 }
        }
        var dashes: Int { screens.count }
        func dash(_ screen: Int) -> Int { (screens.firstIndex(of: screen) ?? 0) + 1 }
    }
}
