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

    /// A stretch of days with the same feast. The days are `DayKey`s: the year is written, so the Goat does not come back in 2028, and the numbers
    /// are Gregorian whatever calendar the phone uses.
    public struct Period: Sendable {
        public let feast: Feast
        /// From the first to the last, both in: what Slo wears, what comes down, the landscape and her words at the touch.
        public let days: ClosedRange<String>
        /// The days on which she says the phrase of the feast by herself, at the first opening. Not all of them: in two weeks it would be a bore.
        public let says: Set<String>

        init(_ feast: Feast, _ days: ClosedRange<String>, says: Set<String>) { self.feast = feast; self.days = days; self.says = says }
    }

    /// The table: who sees which feast, and when. `language` of the app («it», «zh-Hans»): neither the network nor the place.
    static func periods(language: String) -> [Period] {
        // the first day of the lunar year is the 6th in China, the 7th in Korea, where it lasts less
        switch code(language) {
        case "zh": [february(.carnival, 4...4), february(.goat, 5...13), february(.hearts, 14...14)]
        case "ko": [february(.carnival, 4...4), february(.goat, 5...9), february(.hearts, 14...14)]
        default: [february(.carnival, 4...4), february(.goat, 5...6), february(.carnival, 7...9), february(.hearts, 14...14)]
        }
    }
    /// So few days that she says it on each.
    private static func february(_ feast: Feast, _ days: ClosedRange<Int>) -> Period {
        let keys: [String] = days.map { String(format: "2027-02-%02d", $0) }
        return Period(feast, keys[0]...keys[keys.count - 1], says: Set(keys))
    }

    /// Today's feast, or none. `date` in the phone's time zone.
    public static func on(_ date: Date, language: String, calendar: Calendar) -> Feast? {
        on(DayKey.of(date, calendar: calendar), in: periods(language: language))
    }
    /// The feast of which Slo says the phrase today, or none: also in the middle of a feast.
    public static func said(on date: Date, language: String, calendar: Calendar) -> Feast? {
        said(on: DayKey.of(date, calendar: calendar), in: periods(language: language))
    }
    static func on(_ day: String, in periods: [Period]) -> Feast? { periods.first { $0.days.contains(day) }?.feast }
    static func said(on day: String, in periods: [Period]) -> Feast? { periods.first { $0.days.contains(day) && $0.says.contains(day) }?.feast }
}
