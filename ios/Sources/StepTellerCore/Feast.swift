import Foundation

/// The feasts that come and go by themselves (T-078, D-087): what Slo wears, what comes down from the sky, what is far behind the road and what
/// she says (`SeasonTexts`). Outside them everything is as in the rest of the season.
public enum Feast: String, Sendable, CaseIterable {
    case carnival, goat, hearts

    /// What Slo has on, by the number of the input in her files.
    public enum Wear: Int, Sendable { case nothing = 0, mask, hood }
    /// What comes down; `snow`: what the season has.
    public enum Falls: Sendable { case snow, streamers, hearts }
    /// The mountain and the town, the two far planes of the road; the others stay. None: those of every day.
    public enum Backdrop: Sendable, CaseIterable { case venice, wall, paris }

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

    /// In Korean and in traditional Chinese the Wall would be the monument of another country on the day of their own feast: only where the app is in
    /// simplified Chinese, or in a language that is not of there.
    public func backdrop(language: String) -> Backdrop? {
        switch self {
        case .carnival: return .venice
        case .hearts: return .paris
        case .goat:
            let code = Self.code(language)
            return code == "ko" || (code == "zh" && !language.lowercased().contains("hans")) ? nil : .wall
        }
    }
    /// «zh» of «zh-Hans».
    private static func code(_ language: String) -> String { language.prefix { $0 != "-" && $0 != "_" }.lowercased() }

    /// Today's feast, or none. `date` in the phone's time zone, `language` of the app («it», «zh-Hans»): neither the network nor the place.
    /// The year is written, so the Goat does not come back in 2028; the numbers are Gregorian whatever calendar the phone uses, like `DayKey`.
    public static func on(_ date: Date, language: String, calendar: Calendar) -> Feast? {
        var gregorian = Calendar(identifier: .gregorian)
        gregorian.timeZone = calendar.timeZone
        let c = gregorian.dateComponents([.year, .month, .day], from: date)
        guard c.year == 2027, c.month == 2, let day = c.day else { return nil }
        // the first day of the lunar year is the 6th in China, the 7th in Korea, where it lasts less
        let goat = switch code(language) {
        case "zh": 5...13
        case "ko": 5...9
        default: 5...6
        }
        if day == 14 { return .hearts }
        if goat.contains(day) { return .goat }
        return day == 4 || (7...9).contains(day) ? .carnival : nil
    }
}
