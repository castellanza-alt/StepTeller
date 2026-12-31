import Foundation

/// Slo's night in her shell (T-085, D-094, D-098): when she sleeps, and what is seen when the app is opened. She lies down once an evening and gets up
/// once a morning, so it remembers the last of each: on this phone only, never in iCloud's values or in the Backup. Only the Home asks: the widgets
/// keep their own hours (D-091). The days are Gregorian whatever calendar the phone uses, the hours are those of its clock.
public struct Bedtime: Equatable, Sendable {
    /// What the Home shows when it is opened: `liesDown` and `getsUp` are scenes, the others are there at once.
    public enum Act: Equatable, Sendable { case awake, liesDown, asleep, getsUp }

    /// The evening of the last night in which she lay down, the last morning in which she got up; empty: never.
    public private(set) var night = "", morning = ""

    public init(_ saved: String? = nil) {
        let parts = (saved ?? "").split(separator: "|", omittingEmptySubsequences: false).map(String.init)
        if parts.count == 2 { night = parts[0]; morning = parts[1] }
    }
    public var saved: String { night + "|" + morning }

    /// She wakes up at 6:30, and until noon she is seen getting up.
    static let wakes = 6 * 60 + 30, noon = 12 * 60

    private static func minute(_ date: Date, _ calendar: Calendar) -> Int {
        let c = NewYear.gregorian(calendar).dateComponents([.hour, .minute], from: date)
        return (c.hour ?? 0) * 60 + (c.minute ?? 0)
    }
    /// A night has the date of the evening in which it begins: at one in the morning of the 5th it is still that of the 4th.
    static func evening(_ date: Date, calendar: Calendar) -> String {
        DayKey.of(date, minusDays: minute(date, calendar) < noon ? 1 : 0, calendar: calendar)
    }

    /// The one night she does not go to bed (`NewYear.staysUp`). The night before it is like the others: on 31 December too she sleeps until half past six.
    public static func staysUp(_ date: Date, calendar: Calendar) -> Bool {
        NewYear.staysUp(date, calendar: calendar) && (NewYear.night(date, calendar: calendar) != nil || minute(date, calendar) >= wakes)
    }

    /// `done`: the goal of the day is reached. `fireworks`: the sky is lit, also in «Anteprima».
    public static func sleeps(_ date: Date, done: Bool, fireworks: Bool = false, calendar: Calendar) -> Bool {
        !fireworks && !staysUp(date, calendar: calendar) && SloDay.sleeps(minuteOfDay: minute(date, calendar), done: done)
    }

    /// At an opening. `hasData`: without the steps of Health she is awake at any hour, she is asking for them.
    public func act(_ date: Date, done: Bool, hasData: Bool, fireworks: Bool = false, calendar: Calendar) -> Act {
        guard hasData, !fireworks else { return .awake }
        if Self.sleeps(date, done: done, calendar: calendar) { return night == Self.evening(date, calendar: calendar) ? .asleep : .liesDown }
        let m = Self.minute(date, calendar)
        return m >= Self.wakes && m < Self.noon && morning != DayKey.of(date, calendar: calendar) ? .getsUp : .awake
    }

    /// Told when the scene begins: with the app closed halfway it has been seen all the same.
    public mutating func liesDown(_ date: Date, calendar: Calendar) { night = Self.evening(date, calendar: calendar) }
    /// Before half past six it is not the morning yet: she still has to be seen getting up.
    public mutating func getsUp(_ date: Date, calendar: Calendar) {
        if Self.minute(date, calendar) >= Self.wakes { morning = DayKey.of(date, calendar: calendar) }
    }
}
