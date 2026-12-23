import Foundation
import UserNotifications
import StepTellerCore

/// Every notification of Slo's is written here, with her mark: `OldVoicePlan` tells it from those 1.3 left.
enum SloNote {
    static func content(_ text: ReminderContent) -> UNMutableNotificationContent {
        let content = UNMutableNotificationContent()
        content.title = text.title
        content.body = text.body
        content.sound = .default
        content.userInfo = [OldVoicePlan.mark: true]
        return content
    }

    static func isSlo(_ content: UNNotificationContent) -> Bool { content.userInfo[OldVoicePlan.mark] != nil }

    /// Roasts of 1.3 still waiting or delivered, without asking iOS which ones there are. False: too late for any to exist.
    @discardableResult
    static func retireRoasts(now: Date = Date(), calendar: Calendar = .current) -> Bool {
        let since = SharedStore.oldVoiceSince ?? DayKey.of(now, calendar: calendar)
        if SharedStore.oldVoiceSince == nil { SharedStore.oldVoiceSince = since }
        guard !OldVoicePlan.isOver(since: since, now: now, calendar: calendar) else { return false }
        let ids = OldVoicePlan.roastIDs(now: now, calendar: calendar), center = UNUserNotificationCenter.current()
        center.removePendingNotificationRequests(withIdentifiers: ids)
        center.removeDeliveredNotifications(withIdentifiers: ids)
        return true
    }
}
