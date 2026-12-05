import Foundation
import UserNotifications
import StepTellerCore

/// Schedules the local notifications of the evening reminder. Everything stays on the phone.
struct ReminderScheduler {
    private let center = UNUserNotificationCenter.current()
    private static let prefix = "stepteller.reminder."

    /// Asks for permission if never asked. Returns `true` if notifications are allowed.
    func requestIfNeeded() async -> Bool {
        let settings = await center.notificationSettings()
        switch settings.authorizationStatus {
        case .notDetermined:
            return (try? await center.requestAuthorization(options: [.alert, .sound])) ?? false
        case .authorized, .provisional, .ephemeral: return true
        default: return false
        }
    }

    /// Replaces all reminder notifications with the computed ones.
    /// `voiced`: with NEAT's voice (only with steps really read from Health). `keeping`: today's notification left
    /// with its text when today's count is not known (T-033): at tonight's time, removed if that has passed.
    func apply(_ requests: [ReminderRequest], unit: DistanceUnit, voiced: Bool = true,
               keeping: ReminderPlanner.Keep? = nil) async {
        await removePending(keeping: keeping?.id)
        if let keeping, let kept = await center.pendingNotificationRequests().first(where: { $0.identifier == keeping.id }) {
            let at = (kept.trigger as? UNCalendarNotificationTrigger)?.dateComponents
            if let fire = keeping.fire {
                if at.map({ $0.hour != fire.hour || $0.minute != fire.minute }) ?? true {
                    // the time changed in Settings: same text, new time
                    try? await center.add(UNNotificationRequest(identifier: kept.identifier, content: kept.content,
                                                                trigger: UNCalendarNotificationTrigger(dateMatching: fire, repeats: false)))
                }
            } else {
                center.removePendingNotificationRequests(withIdentifiers: [kept.identifier])
            }
        }
        let settings = await center.notificationSettings()
        guard [.authorized, .provisional, .ephemeral].contains(settings.authorizationStatus) else { return }
        for r in requests {
            // with NEAT's voice (Piccante, Senza pietà): a line before the numbers
            let base = ReminderText.content(r.message, unit: unit)
            let text = voiced ? NastyVoice.reminder(base, message: r.message, fire: r.fire) : base
            let content = UNMutableNotificationContent()
            content.title = text.title
            content.body = text.body
            content.sound = .default
            let trigger = UNCalendarNotificationTrigger(dateMatching: r.fire, repeats: false)
            try? await center.add(UNNotificationRequest(identifier: r.id, content: content, trigger: trigger))
        }
    }

    func cancelAll() async { await removePending() }

    /// Removes only the reminder notifications (prefix `stepteller.reminder.`), not any other.
    private func removePending(keeping: String? = nil) async {
        let pending = await center.pendingNotificationRequests()
        center.removePendingNotificationRequests(withIdentifiers: pending.map(\.identifier)
            .filter { $0.hasPrefix(Self.prefix) && $0 != keeping })
    }
}
