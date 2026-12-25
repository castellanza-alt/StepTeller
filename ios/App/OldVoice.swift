import Foundation
import UIKit
import UserNotifications
import StepTellerCore

/// What 1.3 left on the phone and 2.0 no longer has (T-039): its voice in the notifications already written, and the
/// Christmas icon.
enum OldVoice {
    /// At every launch, return and wake-up until nothing of 1.3 can be left (`OldVoicePlan`): the roasts go, waiting or
    /// delivered; the reminders and the events waiting for the morning keep their moment and get Slo's words (the numbers
    /// come back with the first read of Health). What Slo wrote only changes its old words. Called in the reminders' queue
    /// (`StepsStore.retireOldVoice`), or it could put its words over a reminder just written.
    static func retire() async {
        // the roasts first, by identifier: iOS may take long to say what is waiting
        let more = SloNote.retireRoasts(), center = UNUserNotificationCenter.current()
        await renewWords(center)
        guard more else { return }
        let pending = await center.pendingNotificationRequests()
        func action(_ request: UNNotificationRequest, delivered: Bool) -> OldVoicePlan.Action {
            OldVoicePlan.action(id: request.identifier, marked: SloNote.isSlo(request.content), delivered: delivered,
                                reminders: SharedStore.reminderOn, events: SharedStore.eventsOn)
        }
        center.removePendingNotificationRequests(withIdentifiers: pending.filter { action($0, delivered: false) == .remove }.map(\.identifier))
        for request in pending where action(request, delivered: false) == .rewrite {
            guard let text = words(for: request.identifier) else { continue }
            // iOS may have taken long to answer: withdrawn meanwhile (pop-up seen, goal reached), it must not come back
            guard await center.pendingNotificationRequests().contains(where: { $0.identifier == request.identifier && !SloNote.isSlo($0.content) }) else { continue }
            try? await center.add(UNNotificationRequest(identifier: request.identifier, content: SloNote.content(text), trigger: request.trigger))
        }
        let delivered = await center.deliveredNotifications().map(\.request).filter { action($0, delivered: true) == .remove }
        center.removeDeliveredNotifications(withIdentifiers: delivered.map(\.identifier))
    }

    /// The first builds of 2.0 said «bandierina» (D-067): once each time the app starts, this one writes only the new words.
    @MainActor private static var renewed = false
    @MainActor private static func renewWords(_ center: UNUserNotificationCenter) async {
        guard !renewed else { return }
        renewed = true
        func new(_ request: UNNotificationRequest) -> ReminderContent? {
            SloNote.isSlo(request.content) ? OldVoicePlan.renewed(ReminderContent(title: request.content.title, body: request.content.body), generic: L10n.text(SloVoice.reminder(.generic))) : nil
        }
        for request in await center.pendingNotificationRequests() where new(request) != nil {
            // read again: meanwhile it may have been withdrawn or written anew
            guard let still = await center.pendingNotificationRequests().first(where: { $0.identifier == request.identifier }), let text = new(still) else { continue }
            try? await center.add(UNNotificationRequest(identifier: still.identifier, content: SloNote.content(text), trigger: still.trigger))
        }
    }

    private static func words(for id: String) -> ReminderContent? {
        if id.hasPrefix(ReminderPlanner.notificationPrefix) { return L10n.text(SloVoice.reminder(.generic)) }
        guard id.hasPrefix(StreakEvents.notificationPrefix) else { return nil }
        let event = id.dropFirst(StreakEvents.notificationPrefix.count)
        func make(_ kind: StreakEvent.Kind) -> ReminderContent {
            L10n.text(SloVoice.event(StreakEvent(kind: kind, day: "", streak: SharedStore.streak, jolly: SharedStore.jolly), steps: SharedStore.goal))
        }
        if event.hasPrefix(StreakEvent.Kind.jollyEarned.rawValue) { return make(.jollyEarned) }
        if event.hasPrefix(StreakEvent.Kind.jollyUsed.rawValue) { return make(.jollyUsed) }
        return L10n.text(SloVoice.goalNotice)
    }

    /// Back to the app's own icon if the Christmas one is still on (iOS shows its notice, once).
    @MainActor static func retireIcon() {
        guard UIApplication.shared.alternateIconName != nil else { return }
        UIApplication.shared.setAlternateIconName(nil) { _ in }
    }
}
