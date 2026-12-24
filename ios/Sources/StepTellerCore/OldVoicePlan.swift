import Foundation

/// What to do with the notifications 1.3 left written on the phone (T-039, T-040). Just switched on, iOS may answer
/// late and with an empty list: an empty list does not prove that nothing is left. So the roasts go by identifier,
/// which can be built again, and the check is repeated until nothing of 1.3 can be there any more. Pure.
public enum OldVoicePlan {
    /// In the `userInfo` of every notification written by Slo: whatever has it is hers and is never touched.
    public static let mark = "slo"
    /// 1.3 planned the roasts of the current day, the events for the next morning, the reminders of seven days.
    public static let days = 7

    public enum Action: Equatable, Sendable { case keep, remove, rewrite }

    /// `delivered`: already in Notification Center, where it can only be removed. `reminders`, `events`: the switches in
    /// Settings; what is switched off is not written again.
    public static func action(id: String, marked: Bool, delivered: Bool, reminders: Bool = true, events: Bool = true) -> Action {
        if id.hasPrefix(RoastPlan.notificationPrefix) { return .remove }
        let reminder = id.hasPrefix(ReminderPlanner.notificationPrefix)
        guard !marked, reminder || id.hasPrefix(StreakEvents.notificationPrefix) else { return .keep }
        return !delivered && (reminder ? reminders : events) ? .rewrite : .remove
    }

    /// Every identifier a roast can have: 1.3 gave them day and minute, from 10:00 to 20:00. Also the day before and
    /// the one after, for who crosses time zones.
    public static func roastIDs(now: Date, calendar: Calendar) -> [String] {
        (-1...1).flatMap { back in
            let day = DayKey.of(now, minusDays: back, calendar: calendar)
            return (RoastPlan.firstMinute...RoastPlan.lastMinute).map { RoastPlan.identifier(day: day, minute: $0) }
        }
    }

    /// A waiting notification of the first builds of 2.0, which said «bandierina» (D-067), or a reminder without numbers from before D-073: the
    /// same one with the words of now; nil if there is nothing to change. Those builds spoke Italian only. `generic`: the reminder without numbers.
    public static func renewed(_ old: ReminderContent, generic: ReminderContent) -> ReminderContent? {
        if old.title == "Due passi insieme?", old.body.hasPrefix("Quanto manca") { return generic }
        func now(_ text: String) -> String {
            text.replacingOccurrences(of: "Bandierina presa!", with: "Obiettivo raggiunto!").replacingOccurrences(of: "alla bandierina", with: "all'obiettivo")
        }
        let new = ReminderContent(title: now(old.title), body: now(old.body))
        return new == old ? nil : new
    }

    /// `since`: day (`DayKey`) 2.0 ran for the first time. From then on 1.3 wrote nothing more.
    public static func isOver(since: String, now: Date, calendar: Calendar) -> Bool {
        DayKey.of(now, minusDays: days, calendar: calendar) > since
    }
}
