import Foundation

/// What a widget must change by itself, also if iOS does not ask it again.
public enum WidgetMoments {
    /// How long the comparison with the usual is still said after its count: the steps shown are of that moment too.
    static let comparisonLasts: TimeInterval = 2 * 3600

    /// A count made at `counted` can still be compared, with its own time and not with now: it would always seem behind.
    public static func canCompare(counted: Date, now: Date) -> Bool {
        counted <= now && now.timeIntervalSince(counted) < comparisonLasts
    }

    /// When the comparison goes away; `nil` if the day ends first.
    public static func comparisonEnds(counted: Date, now: Date, calendar: Calendar) -> Date? {
        let end = counted.addingTimeInterval(comparisonLasts)
        return end > now && end < midnight(after: now, calendar: calendar) ? end : nil
    }

    /// The next day begins, with no steps yet.
    public static func midnight(after now: Date, calendar: Calendar) -> Date {
        calendar.startOfDay(for: calendar.date(byAdding: .day, value: 1, to: now) ?? now.addingTimeInterval(86_400))
    }
}
