import Foundation
import UIKit
import UserNotifications
import StepTellerCore

/// What 1.3 left on the phone and 2.0 no longer has (T-039): its voice in the notifications already written, and the
/// Christmas icon.
enum OldVoice {
    private static let doneKey = "stepteller.slo.oldVoiceRetired"

    /// At launch, once: the roasts are withdrawn, waiting or delivered; the reminders and the events waiting for the
    /// morning keep their moment and get Slo's words (the numbers come back with the first read of Health).
    static func retire(_ defaults: UserDefaults = .standard) async {
        guard !defaults.bool(forKey: doneKey) else { return }
        let center = UNUserNotificationCenter.current()
        let pending = await center.pendingNotificationRequests()
        let roast = RoastPlan.notificationPrefix
        center.removePendingNotificationRequests(withIdentifiers: pending.map(\.identifier).filter { $0.hasPrefix(roast) })
        let delivered = await center.deliveredNotifications().map(\.request.identifier).filter {
            $0.hasPrefix(roast) || $0.hasPrefix("stepteller.reminder.") || $0.hasPrefix(StreakEvents.notificationPrefix)
        }
        center.removeDeliveredNotifications(withIdentifiers: delivered)
        for request in pending {
            guard let text = words(for: request.identifier) else { continue }
            let content = UNMutableNotificationContent()
            content.title = text.title
            content.body = text.body
            content.sound = .default
            try? await center.add(UNNotificationRequest(identifier: request.identifier, content: content, trigger: request.trigger))
        }
        defaults.set(true, forKey: doneKey)
    }

    private static func words(for id: String) -> ReminderContent? {
        if id.hasPrefix("stepteller.reminder.") { return SloVoice.reminder(.generic) }
        guard id.hasPrefix(StreakEvents.notificationPrefix) else { return nil }
        let event = id.dropFirst(StreakEvents.notificationPrefix.count)
        func make(_ kind: StreakEvent.Kind) -> ReminderContent {
            SloVoice.event(StreakEvent(kind: kind, day: "", streak: SharedStore.streak, jolly: SharedStore.jolly), steps: SharedStore.goal)
        }
        if event.hasPrefix(StreakEvent.Kind.jollyEarned.rawValue) { return make(.jollyEarned) }
        if event.hasPrefix(StreakEvent.Kind.jollyUsed.rawValue) { return make(.jollyUsed) }
        return ReminderContent(title: "Bandierina presa!", body: "Vieni a festeggiare con me.")
    }

    /// Back to the app's own icon if the Christmas one is still on (iOS shows its notice, once).
    @MainActor static func retireIcon() {
        guard UIApplication.shared.alternateIconName != nil else { return }
        UIApplication.shared.setAlternateIconName(nil) { _ in }
    }
}
