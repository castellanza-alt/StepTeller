import Foundation

/// Light of Slo's world (T-039).
public enum SloLight: String, CaseIterable, Sendable {
    case day = "giorno", evening = "sera", night = "notte"

    /// Value of the Rive input `luce`.
    public var number: Int { self == .day ? 0 : self == .evening ? 1 : 2 }

    /// The only rule of the light, for every screen of the app. «System» follows the real hour (day 6:30–18, evening
    /// 18–20:30, then night) and stays night if the phone is dark; «Clock» is day from 7, evening from 18, night from 19;
    /// «Day» and «Night» never change.
    public static func of(_ theme: SloTheme, minuteOfDay m: Int, phoneIsDark: Bool) -> SloLight {
        switch theme {
        case .day: return .day
        case .night: return .night
        case .clock: return m < 7 * 60 || m >= 19 * 60 ? .night : m >= 18 * 60 ? .evening : .day
        case .system:
            if phoneIsDark || m < 6 * 60 + 30 || m >= 20 * 60 + 30 { return .night }
            return m >= 18 * 60 ? .evening : .day
        }
    }
}

extension SloLight {
    /// Minutes of the day when a theme changes its light by itself.
    private static func changes(_ theme: SloTheme) -> [Int] {
        switch theme {
        case .day, .night: []
        case .clock: [7 * 60, 18 * 60, 19 * 60]
        case .system: [6 * 60 + 30, 18 * 60, 20 * 60 + 30]
        }
    }

    /// The next moments when the widget changes without new steps: the next light, and midnight if it comes before.
    /// Hours of the phone, also on the days that have 23 or 25.
    public static func turns(_ theme: SloTheme, after now: Date, calendar: Calendar) -> [Date] {
        let midnight = calendar.startOfDay(for: calendar.date(byAdding: .day, value: 1, to: calendar.startOfDay(for: now)) ?? now.addingTimeInterval(86_400))
        let next = changes(theme).compactMap { calendar.nextDate(after: now, matching: DateComponents(hour: $0 / 60, minute: $0 % 60, second: 0), matchingPolicy: .nextTime) }.min()
        return ([midnight] + [next].compactMap { $0 }).sorted()
    }
}

public enum SloTheme: Sendable { case system, day, night, clock }
