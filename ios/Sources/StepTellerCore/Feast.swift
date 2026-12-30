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

    /// What Slo says by herself, not touched. The words are in the catalogs.
    public enum Words: String, Sendable, CaseIterable {
        /// Of the mask, when it is not yet Carnival everywhere.
        case mask = "season.carnival.touch"
        case carnival = "season.carnival.day", goat = "season.goat.day", hearts = "season.hearts.day"

        var feast: Feast {
            switch self {
            case .mask, .carnival: .carnival
            case .goat: .goat
            case .hearts: .hearts
            }
        }
    }
    /// The words of the feast, whatever the day: for whoever tries it in Settings.
    public var words: Words {
        switch self {
        case .carnival: .carnival
        case .goat: .goat
        case .hearts: .hearts
        }
    }

    /// A stretch of days with the same feast (D-088: at least 15). The days are `DayKey`s: the year is written, so the Goat does not come back in
    /// 2028, and the numbers are Gregorian whatever calendar the phone uses.
    struct Period: Sendable {
        let feast: Feast
        /// From the first to the last, both in: what Slo wears, what comes down, the landscape and her words at the touch.
        let days: ClosedRange<String>
        /// What she says at the first opening with this feast, whenever that is: from which day, which words.
        let hello: [String: Words]
        /// What she says on the days that count, also to whoever has already heard the hello. The words may be of another feast.
        let says: [String: Words]

        init(_ feast: Feast, _ days: ClosedRange<String>, hello: [String: Words], says: [String: Words]) {
            self.feast = feast; self.days = days; self.hello = hello; self.says = says
        }
        var id: String { "\(feast.rawValue).\(days.lowerBound)" }
        func hello(on day: String) -> Words? { hello.keys.filter { $0 <= day }.max().flatMap { hello[$0] } }
    }

    /// The table (D-089): who sees which feast, and when. `language` of the app («it», «zh-Hans»): neither the network nor the place.
    static func periods(language: String) -> [Period] {
        let zh = code(language) == "zh"
        if zh || code(language) == "ko" {
            // the first day of the lunar year is the 6th in China, the 7th in Korea
            return [Period(.goat, "2027-02-05"..."2027-02-20", hello: ["2027-02-05": .goat], says: [zh ? "2027-02-06" : "2027-02-07": .goat])]
        }
        return [Period(.carnival, "2027-01-23"..."2027-02-09", hello: ["2027-01-23": .mask, "2027-02-04": .carnival],
                       says: ["2027-02-04": .carnival, "2027-02-06": .goat, "2027-02-09": .carnival]),
                Period(.hearts, "2027-02-10"..."2027-02-24", hello: ["2027-02-10": .hearts], says: ["2027-02-14": .hearts])]
    }

    /// Today's feast, or none. `date` in the phone's time zone.
    public static func on(_ date: Date, language: String, calendar: Calendar) -> Feast? {
        period(DayKey.of(date, calendar: calendar), in: periods(language: language))?.feast
    }
    static func period(_ day: String, in periods: [Period]) -> Period? { periods.first { $0.days.contains(day) } }

    /// What Slo has already said of the feasts, saved in one line: the last day, and the feast that has had its hello.
    public struct Memory: Equatable, Sendable {
        var day = "", greeted = ""

        public init(_ saved: String? = nil) {
            let parts = (saved ?? "").split(separator: "|", omittingEmptySubsequences: false).map(String.init)
            if parts.count == 2 { day = parts[0]; greeted = parts[1] }
        }
        public var saved: String { day + "|" + greeted }

        /// What she still has to say today: once a day at most. On a day that counts its own words come first, and the hello waits for the next day.
        public func due(_ date: Date, language: String, calendar: Calendar) -> Words? {
            due(DayKey.of(date, calendar: calendar), in: periods(language: language))
        }
        func due(_ today: String, in periods: [Period]) -> Words? {
            guard day != today, let now = period(today, in: periods) else { return nil }
            return now.says[today] ?? (greeted == now.id ? nil : now.hello(on: today))
        }

        /// She has said it.
        public mutating func told(_ words: Words, _ date: Date, language: String, calendar: Calendar) {
            told(words, DayKey.of(date, calendar: calendar), in: periods(language: language))
        }
        mutating func told(_ words: Words, _ today: String, in periods: [Period]) {
            day = today
            // the Goat in the middle of Carnival does not say hello for it
            if let now = period(today, in: periods), now.feast == words.feast { greeted = now.id }
        }
    }
}
