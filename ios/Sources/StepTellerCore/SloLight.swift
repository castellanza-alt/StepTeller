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

public enum SloTheme: Sendable { case system, day, night, clock }
