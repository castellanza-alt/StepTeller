import Foundation

/// New Year's Eve (T-086, D-095): fireworks from nine in the evening of 31 December to three in the morning, and the year just walked, told by Slo until
/// 6 January. Every year by itself. One evening, not a `Feast`: Slo wears nothing and the landscape stays. The days are Gregorian whatever calendar
/// the phone uses, the hours are those of its clock.
public struct NewYear: Equatable, Sendable {
    /// The year that ends.
    public let ending: Int
    /// Midnight has gone.
    public let begun: Bool

    public init(ending: Int, begun: Bool) { self.ending = ending; self.begun = begun }

    /// From 21:00 to 3:00, the first in and the last out.
    static let opens = 21, closes = 3
    /// The last day of January with the year just walked.
    static let lastDay = 6

    static func gregorian(_ calendar: Calendar) -> Calendar {
        var g = Calendar(identifier: .gregorian)
        g.timeZone = calendar.timeZone
        return g
    }
    private static func parts(_ date: Date, _ calendar: Calendar) -> (year: Int, month: Int, day: Int, hour: Int) {
        let c = gregorian(calendar).dateComponents([.year, .month, .day, .hour], from: date)
        return (c.year ?? 0, c.month ?? 0, c.day ?? 0, c.hour ?? 0)
    }

    /// The night of the fireworks: at any other hour, none.
    public static func night(_ date: Date, calendar: Calendar) -> NewYear? {
        let now = parts(date, calendar)
        if now.month == 12, now.day == 31, now.hour >= opens { return NewYear(ending: now.year, begun: false) }
        if now.month == 1, now.day == 1, now.hour < closes { return NewYear(ending: now.year - 1, begun: true) }
        return nil
    }

    /// The days in which the year can be read: from the first firework to the end of 6 January.
    public static func recap(_ date: Date, calendar: Calendar) -> NewYear? {
        let now = parts(date, calendar)
        if now.month == 1, now.day <= lastDay { return NewYear(ending: now.year - 1, begun: true) }
        return night(date, calendar: calendar)
    }

    /// The one that is coming, or has just been: for «Anteprima», at whatever hour.
    public static func near(_ date: Date, calendar: Calendar) -> NewYear {
        let now = parts(date, calendar)
        return now.month == 1 && now.day <= lastDay ? NewYear(ending: now.year - 1, begun: true) : NewYear(ending: now.year, begun: false)
    }

    /// The whole of 31 December Slo stays up: she neither goes to bed at ten nor, with the goal reached, at half past eight.
    public static func staysUp(_ date: Date, calendar: Calendar) -> Bool {
        let now = parts(date, calendar)
        return (now.month == 12 && now.day == 31) || night(date, calendar: calendar) != nil
    }

    /// First and last day, as in the table of the feasts.
    var days: ClosedRange<String> { String(format: "%04d-12-31", ending)...String(format: "%04d-01-%02d", ending + 1, Self.lastDay) }

    // MARK: words

    /// The year as a word: never «2.026».
    static func written(_ year: Int) -> Phrase.Value { .text(String(year)) }
    /// What Slo says while the sky is lit.
    public var greeting: Phrase { begun ? Phrase("newyear.day", Self.written(ending + 1)) : Phrase("newyear.eve", Self.written(ending)) }
    /// She has gone through the year: do you want to see?
    public var offer: Phrase { Phrase("wrap.offer", Self.written(ending)) }
    /// Of the sign in the Home and of the first panel.
    public var title: Phrase { Phrase("wrap.title", Self.written(ending)) }

    /// What she has already said of it, saved in one line: the last year she offered to tell, and the last day.
    public struct Memory: Equatable, Sendable {
        var year = 0, day = ""
        public init(_ saved: String? = nil) {
            let parts = (saved ?? "").split(separator: "|", omittingEmptySubsequences: false).map(String.init)
            if parts.count == 2 { year = Int(parts[0]) ?? 0; day = parts[1] }
        }
        public var saved: String { "\(year)|\(day)" }
        /// Once a year; and not on a day in which she has offered it for «Anteprima».
        public func offers(_ new: NewYear, _ date: Date, calendar: Calendar) -> Bool { year != new.ending && day != DayKey.of(date, calendar: calendar) }
        /// `now`: of the days in which it can be read; nil: she said it before, in «Anteprima», and it will be said again.
        public mutating func told(_ now: NewYear?, _ date: Date, calendar: Calendar) {
            day = DayKey.of(date, calendar: calendar)
            if let now { year = now.ending }
        }
    }
}

/// The year in numbers (T-086): only what Health has, on this phone, counted again at each opening and never kept.
public struct YearRecap: Equatable, Sendable {
    public struct Best: Equatable, Sendable {
        /// The first moment of the month, or of the day.
        public let date: Date
        public let steps: Int
    }
    public let year: Int
    /// The same number as the year in the History.
    public let steps: Int
    /// nil: Health has no distances.
    public let km: Double?
    /// January to December.
    public let months: [Int]
    /// nil with less than two months to compare.
    public let month: Best?
    public let day: Best
    /// The goal of today, and the days of the year with at least as many steps.
    public let goal: Int
    public let goalDays: Int
    /// At least two days since the first with steps have fewer: «the others» are not one.
    public let hasOthers: Bool

    /// Fewer days with steps than this are not a year to tell.
    public static let leastDays = 30
    public static let marathon = 42.195

    /// Today is in it as far as it has gone. nil: too few days.
    public init?(_ stats: HistoryStats, year: Int, goal: Int) {
        let calendar = NewYear.gregorian(stats.calendar)
        guard let start = calendar.date(from: DateComponents(year: year, month: 1, day: 1)),
              let next = calendar.date(from: DateComponents(year: year + 1, month: 1, day: 1)) else { return nil }
        let today = stats.today
        // one record a day, as the total of the year in the History
        let days = stats.byDay.filter { $0.key >= start && $0.key < next && $0.key <= today }.sorted { $0.key < $1.key }.map { (day: $0.key, record: $0.value) }
        let walked = days.filter { $0.record.steps > 0 }
        guard walked.count >= Self.leastDays, let first = walked.first, let last = walked.last else { return nil }
        self.year = year
        steps = walked.reduce(0) { $0 + $1.record.steps }
        let km = days.reduce(0) { $0 + $1.record.km }
        self.km = km > 0 ? km : nil
        var months = Array(repeating: 0, count: 12)
        for d in walked { months[calendar.component(.month, from: d.day) - 1] += d.record.steps }
        self.months = months
        let top = months.max() ?? 0
        month = months.filter { $0 > 0 }.count < 2 ? nil : months.firstIndex(of: top).flatMap { i in
            calendar.date(from: DateComponents(year: year, month: i + 1, day: 1)).map { Best(date: $0, steps: top) }
        }
        // the first, of two alike
        let longest = walked.reduce(first) { $1.record.steps > $0.record.steps ? $1 : $0 }
        day = Best(date: longest.day, steps: longest.record.steps)
        self.goal = goal
        goalDays = goal > 0 ? walked.filter { $0.record.steps >= goal }.count : 0
        let span = (calendar.dateComponents([.day], from: first.day, to: last.day).day ?? 0) + 1
        hasOthers = span - goalDays >= 2
    }

    /// More or less so many; 0: less than one.
    public var marathons: Int { km.map { $0 < Self.marathon ? 0 : max(1, Int(($0 / Self.marathon).rounded())) } ?? 0 }

    // MARK: the panels

    public enum Panel: Int, CaseIterable, Sendable { case cover, total, month, day, goal }
    /// Without two months to compare there is no best one.
    public var panels: [Panel] { Panel.allCases.filter { $0 != .month || month != nil } }

    /// What is written in a panel, and what Slo adds. The number of the panel is drawn apart.
    public struct Words: Equatable, Sendable {
        public var text: Phrase?
        public var slo: Phrase?
    }
    /// `distance`, `monthName` and `dayName` as the language writes them.
    public func words(_ panel: Panel, distance: String?, monthName: String, dayName: String) -> Words {
        switch panel {
        case .cover: return Words(text: NewYear(ending: year, begun: true).title, slo: Phrase("wrap.cover"))
        case .total:
            guard let distance else { return Words() }
            guard marathons > 0 else { return Words(text: Phrase("wrap.distance", .text(distance))) }
            return Words(text: Phrase("wrap.marathons", .text(distance), .number(marathons), plural: marathons), slo: Phrase("wrap.marathons.slo"))
        case .month: return Words(text: Phrase("wrap.month", .text(monthName)), slo: Phrase("wrap.month.slo"))
        case .day: return Words(text: Phrase("wrap.day", .text(dayName)), slo: Phrase("wrap.day.slo"))
        case .goal:
            guard goalDays > 0 else { return Words() }
            return Words(text: Phrase("wrap.goal", .number(goal), .number(goalDays), plural: goalDays), slo: hasOthers ? Phrase("wrap.goal.slo") : nil)
        }
    }
    /// Under the last one.
    public var end: Phrase { Phrase("wrap.end", NewYear.written(year + 1)) }
}
