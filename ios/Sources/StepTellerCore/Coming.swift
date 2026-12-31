import Foundation

/// «Anteprima» in Settings (T-082, D-093): what is coming, before its day. Only in the app from TestFlight: in the store's nothing is listed and what
/// was saved does not count. On this phone only, never in iCloud's values or in the Backup.
public struct Coming: Equatable, Sendable {
    /// One of the feasts of the table, in whatever language it is seen; or New Year's Eve, which comes back every year (T-086); or Slo going to sleep.
    public struct Item: Identifiable, Equatable, Sendable {
        public let id: String
        /// nil: New Year's Eve, or her sleep.
        public let feast: Feast?
        let days: ClosedRange<String>
        /// Of the languages that stand for all in the table, those that see it.
        let languages: Set<String>
    }

    /// The table has a row for who has the lunar new year and one for all the others: Italian stands for these.
    static let readers = ["it", "zh", "ko"]
    /// Everything in the table, by date.
    static let all: [Item] = readers.reduce(into: [Item]()) { items, language in
        for p in Feast.periods(language: language) {
            let before = items.firstIndex { $0.id == p.id }
            let languages = (before.map { items.remove(at: $0).languages } ?? []).union([language])
            items.append(Item(id: p.id, feast: p.feast, days: p.days, languages: languages))
        }
    }
    .sorted { ($0.days.lowerBound, $0.days.upperBound) < ($1.days.lowerBound, $1.days.upperBound) }

    /// From the first of December to its last day.
    static func newYear(_ date: Date, calendar: Calendar) -> Item? {
        let new = NewYear.near(date, calendar: calendar)
        guard new.begun || DayKey.of(date, calendar: calendar) >= "\(new.ending)-12-01" else { return nil }
        return Item(id: "newyear.\(new.ending)", feast: nil, days: new.days, languages: Set(readers))
    }

    /// Slo falls asleep in her shell (T-085), to see it at any hour. Out in 2.3: to be taken away in 2.4, with `isSleep`, `sleeps`, `SloBed.napDue` and `StepsStore.naps`.
    static let sleep = Item(id: "guscio", feast: nil, days: ""..."~", languages: Set(readers))

    private let isTestFlight: Bool
    public private(set) var isOn = false
    /// The id of the one chosen; none chosen yet: the first.
    private(set) var chosen = ""
    /// The last day Slo has said its phrase; none since it was chosen: she says it at once.
    private(set) var told = ""

    public init(_ saved: String?, isTestFlight: Bool) {
        self.isTestFlight = isTestFlight
        let parts = (saved ?? "").split(separator: "|", omittingEmptySubsequences: false).map(String.init)
        guard isTestFlight, parts.count == 3 else { return }
        isOn = parts[0] == "1"; chosen = parts[1]; told = parts[2]
    }
    public var saved: String { [isOn ? "1" : "0", chosen, told].joined(separator: "|") }

    /// What can be chosen today: the feasts of the table at any date, also when they are over (T-090). Empty: there is no section.
    public func items(_ date: Date, calendar: Calendar) -> [Item] {
        guard isTestFlight else { return [] }
        return [Self.sleep] + ([Self.newYear(date, calendar: calendar)].compactMap { $0 } + Self.all).sorted { $0.days.lowerBound < $1.days.lowerBound }
    }

    /// The one chosen. If there is none, or it was left on and its days are over, the first that this app shows by itself; if there are none of
    /// those, the first.
    public func choice(_ date: Date, language: String, calendar: Calendar) -> Item? {
        let left = items(date, calendar: calendar), own = Set(Feast.periods(language: language).map(\.id))
        return left.first { $0.id == chosen && !isLeftOver($0, date, calendar) } ?? left.first { $0.feast == nil || own.contains($0.id) } ?? left.first
    }

    /// Chosen before its last day, that is gone by: the app is again the one of the store. Chosen again after it, it stays.
    private func isLeftOver(_ item: Item, _ date: Date, _ calendar: Calendar) -> Bool {
        let last = item.days.upperBound
        return !told.isEmpty && told <= last && DayKey.of(date, calendar: calendar) > last
    }

    /// New Year's Eve is the one chosen: its sky and its words at any hour.
    public func newYear(_ date: Date, language: String, calendar: Calendar) -> NewYear? {
        guard isOn, let item = choice(date, language: language, calendar: calendar), item.feast == nil, !item.isSleep else { return nil }
        return NewYear.near(date, calendar: calendar)
    }

    /// Her sleep is the one chosen: at each return to the Home she lies down, sleeps a little and gets up.
    public func sleeps(_ date: Date, language: String, calendar: Calendar) -> Bool {
        isOn && choice(date, language: language, calendar: calendar)?.isSleep == true
    }

    /// What the app shows instead of today's; none: today's.
    public func feast(_ date: Date, language: String, calendar: Calendar) -> Feast? {
        isOn ? choice(date, language: language, calendar: calendar)?.feast : nil
    }

    public mutating func turn(_ on: Bool) { isOn = on && isTestFlight; told = "" }
    public mutating func choose(_ item: Item) { chosen = item.id; told = "" }

    /// Slo speaks of it for the preview. Not when its days have come and she has said it once: from then on she says what she says in the store's app.
    public func speaks(_ date: Date, language: String, calendar: Calendar) -> Bool {
        guard let feast = feast(date, language: language, calendar: calendar) else { return false }
        return told.isEmpty || feast != Feast.on(date, language: language, calendar: calendar)
    }

    /// What Slo still has to say of it: when it is chosen, then once a day.
    public func due(_ date: Date, language: String, calendar: Calendar) -> Feast.Words? {
        isDue(date, calendar: calendar) ? feast(date, language: language, calendar: calendar)?.words : nil
    }
    public func isDue(_ date: Date, calendar: Calendar) -> Bool { told != DayKey.of(date, calendar: calendar) }
    public mutating func said(_ date: Date, calendar: Calendar) { told = DayKey.of(date, calendar: calendar) }
}

/// What Slo says by herself of the feasts, whichever memory it comes from: that of «Anteprima» or that of the feast of today (T-084). Once a day at
/// most; only something just chosen is said at once.
public struct FeastSayings: Equatable, Sendable {
    public private(set) var coming: Coming
    public private(set) var memory: Feast.Memory
    public init(coming: Coming, memory: Feast.Memory) { self.coming = coming; self.memory = memory }

    public func due(_ date: Date, language: String, calendar: Calendar) -> Feast.Words? {
        coming.speaks(date, language: language, calendar: calendar) ? coming.due(date, language: language, calendar: calendar)
            : memory.due(date, language: language, calendar: calendar)
    }
    /// She has said it. The feast of today knows it too, also when it was said for «Anteprima»: today it is silent, and its hello is not lost if the
    /// words were of another.
    public mutating func told(_ words: Feast.Words, _ date: Date, language: String, calendar: Calendar) {
        if coming.speaks(date, language: language, calendar: calendar) { coming.said(date, calendar: calendar) }
        memory.told(words, date, language: language, calendar: calendar)
    }
}

/// The words of the section: Italian, or else English. Only who tries the app reads them, so they are not in the catalogs.
extension Coming {
    static func isItalian(_ language: String) -> Bool { language.hasPrefix("it") }
    public static func title(_ language: String) -> String { isItalian(language) ? "Anteprima" : "Preview" }
    public static func toggle(_ language: String) -> String { isItalian(language) ? "Vedi le novità in arrivo" : "See what's coming" }
}

extension Coming.Item {
    var isSleep: Bool { id == Coming.sleep.id }

    public func title(_ language: String) -> String {
        let italian = Coming.isItalian(language)
        if isSleep { return italian ? "Slo si addormenta" : "Slo falls asleep" }
        switch feast {
        case .carnival: return italian ? "Carnevale a Venezia" : "Carnival in Venice"
        case .goat: return italian ? "Anno della Capra" : "Year of the Goat"
        case .hearts: return italian ? "San Valentino a Parigi" : "Valentine's Day in Paris"
        case nil:
            let year = days.lowerBound.prefix(4)
            return italian ? "Capodanno: fuochi e il tuo \(year)" : "New Year: fireworks and your \(year)"
        }
    }

    /// «dal 10 al 24 febbraio», and who sees it if not everyone does.
    public func when(_ language: String) -> String {
        let italian = Coming.isItalian(language)
        if isSleep { return italian ? "ogni sera dalle 22" : "every evening from 10 pm" }
        var calendar = Calendar(identifier: .gregorian)
        calendar.locale = Locale(identifier: italian ? "it" : "en")
        func parts(_ key: String) -> (month: String, day: Int) {
            let n = key.split(separator: "-").compactMap { Int($0) }
            return (calendar.monthSymbols[n[1] - 1], n[2])
        }
        let from = parts(days.lowerBound), to = parts(days.upperBound), oneMonth = from.month == to.month
        var text: String
        if italian {
            /// «dal 5», «dall'8», «dal 1°»
            func day(_ word: String, _ n: Int) -> String { n == 8 || n == 11 ? "\(word)l'\(n)" : n == 1 ? "\(word) 1°" : "\(word) \(n)" }
            text = "\(day("dal", from.day))\(oneMonth ? "" : " \(from.month)") \(day("al", to.day)) \(to.month)"
        } else {
            text = "\(from.month) \(from.day) to \(oneMonth ? "" : "\(to.month) ")\(to.day)"
        }
        if !languages.contains("it") { text += italian ? ", in cinese e coreano" : ", in Chinese and Korean" }
        return text
    }
}
