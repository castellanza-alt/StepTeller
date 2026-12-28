import Foundation

/// The feasts that come and go by themselves (T-078, D-087): what Slo wears, what comes down from the sky and what she says. Outside them
/// everything is as in the rest of the season.
public enum Feast: String, Sendable, CaseIterable {
    case carnival, goat, hearts

    /// What Slo has on, by the number of the input in her files.
    public enum Wear: Int, Sendable { case nothing = 0, mask, hood }
    /// What comes down; `snow`: what the season has.
    public enum Falls: Sendable { case snow, streamers, hearts }

    public var wear: Wear {
        switch self {
        case .carnival: .mask
        case .goat: .hood
        case .hearts: .nothing
        }
    }
    public var falls: Falls {
        switch self {
        case .carnival: .streamers
        case .goat: .snow
        case .hearts: .hearts
        }
    }

    /// Today's feast, or none. `date` in the phone's time zone, `language` of the app («it», «zh-Hans»): neither the network nor the place.
    /// The year is written, so the Goat does not come back in 2028; the numbers are Gregorian whatever calendar the phone uses, like `DayKey`.
    public static func on(_ date: Date, language: String, calendar: Calendar) -> Feast? {
        var gregorian = Calendar(identifier: .gregorian)
        gregorian.timeZone = calendar.timeZone
        let c = gregorian.dateComponents([.year, .month, .day], from: date)
        guard c.year == 2027, c.month == 2, let day = c.day else { return nil }
        let code = language.prefix { $0 != "-" && $0 != "_" }.lowercased()
        // the first day of the lunar year is the 6th in China, the 7th in Korea, where it lasts less
        let goat = switch code {
        case "zh": 5...13
        case "ko": 5...9
        default: 5...6
        }
        if day == 14 { return .hearts }
        if goat.contains(day) { return .goat }
        return day == 4 || (7...9).contains(day) ? .carnival : nil
    }
}
