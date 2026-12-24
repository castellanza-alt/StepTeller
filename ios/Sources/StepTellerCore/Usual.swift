import Foundation

/// How the person usually walks during the day, hour by hour (T-049, D-072): so Slo and the widget know whether they are ahead or
/// behind. Never out of the phone. Pure: the steps come from Health (`HistoryProvider.hourlySteps`).
public struct Usual: Codable, Equatable, Sendable {
    /// A past day: the steps of its 24 hours by the phone's clock.
    public struct Day: Codable, Equatable, Sendable {
        public let weekend: Bool
        public let hours: [Int]
        public init(weekend: Bool, hours: [Int]) { self.weekend = weekend; self.hours = hours }

        /// Walked until this minute; inside an hour, in proportion.
        func steps(until minuteOfDay: Int) -> Double {
            let m = min(24 * 60, max(0, minuteOfDay)), hour = m / 60
            let whole = hours.prefix(hour).reduce(0, +)
            return Double(whole) + (hours.indices.contains(hour) ? Double(hours[hour] * (m % 60)) / 60 : 0)
        }
    }

    /// Compared with the usual at this time; the steps are the distance from the median, to the hundred.
    public enum Standing: Codable, Equatable, Sendable { case ahead(Int), level, behind(Int) }

    /// The last eight weeks.
    public static let window = 56
    /// Fewer days than this say nothing.
    public static let leastDays = 10
    /// With fewer steps the phone stayed at home.
    public static let leastSteps = 500
    /// A smaller distance is not worth a word.
    public static let difference = 500

    public let days: [Day]
    public init(days: [Day]) { self.days = days.filter { $0.hours.reduce(0, +) >= Self.leastSteps } }

    /// `hourly`: steps by the start of their hour, as Health gives them. Today and what is older than the window stay out. Hours
    /// are the ones of the clock: of the day an hour is repeated, both; the one skipped is empty.
    public init(hourly: [Date: Double], now: Date, calendar: Calendar) {
        let today = calendar.startOfDay(for: now), first = Self.start(now: now, calendar: calendar)
        var byDay: [Date: [Double]] = [:]
        for (hour, steps) in hourly where hour >= first && hour < today {
            byDay[calendar.startOfDay(for: hour), default: Array(repeating: 0, count: 24)][calendar.component(.hour, from: hour)] += steps
        }
        self.init(days: byDay.sorted { $0.key < $1.key }.map { day, hours in
            Day(weekend: calendar.isDateInWeekend(day), hours: hours.map { Int($0.rounded()) })
        })
    }

    /// The same for Slo and for the widget: at this minute of the phone's clock.
    public func standing(steps: Int, at now: Date, calendar: Calendar) -> Standing? {
        let t = calendar.dateComponents([.hour, .minute], from: now)
        return standing(steps: steps, minuteOfDay: (t.hour ?? 0) * 60 + (t.minute ?? 0), weekend: calendar.isDateInWeekend(now))
    }

    /// First day of the window.
    public static func start(now: Date, calendar: Calendar) -> Date {
        let today = calendar.startOfDay(for: now)
        return calendar.date(byAdding: .day, value: -window, to: today) ?? today
    }

    /// Nil when the usual is not known. Working days and weekends apart; together if there are too few of this kind.
    public func standing(steps: Int, minuteOfDay: Int, weekend: Bool) -> Standing? {
        let same = days.filter { $0.weekend == weekend }, all = same.count >= Self.leastDays ? same : days
        guard all.count >= Self.leastDays else { return nil }
        let sorted = all.map { $0.steps(until: minuteOfDay) }.sorted(), now = Double(steps)
        func percentile(_ p: Double) -> Double {
            let at = p * Double(sorted.count - 1), i = Int(at)
            return sorted[i] + (sorted[min(i + 1, sorted.count - 1)] - sorted[i]) * (at - Double(i))
        }
        let away = now - percentile(0.5), hundreds = Int((abs(away) / 100).rounded()) * 100
        guard abs(away) >= Double(Self.difference) else { return .level }
        if away > 0, now > percentile(0.75) { return .ahead(hundreds) }
        if away < 0, now < percentile(0.25) { return .behind(hundreds) }
        return .level
    }
}

#if DEBUG
/// Made-up people for the tests and the simulator (`-stepteller.debugSolito sera|pranzo|ufficio|irregolare`).
public enum UsualSample: String, CaseIterable, Sendable {
    /// Walks after dinner; at lunch; to the office and back, on weekends in the morning; every day in a different way.
    case evening = "sera", lunch = "pranzo", office = "ufficio", irregular = "irregolare"

    /// The hours of one day.
    public func hours(weekend: Bool, using random: inout some RandomNumberGenerator) -> [Double] {
        var hours = (0..<24).map { (7...21).contains($0) ? Double.random(in: 60...260, using: &random) : 0 }
        func walk(_ hour: Int, _ steps: Double, _ spread: Double = 0.2) { hours[hour] += steps * .random(in: 1 - spread...1 + spread, using: &random) }
        switch self {
        case .evening: walk(19, 3_000); walk(20, 4_500)
        case .lunch: walk(12, 2_500); walk(13, 4_500)
        case .office:
            if weekend { walk(10, 5_000); walk(11, 3_000) } else { walk(8, 3_500); walk(13, 1_200); walk(18, 3_500) }
        case .irregular: for _ in 0..<3 { walk(.random(in: 8...20, using: &random), 2_300, 0.7) }
        }
        return hours
    }

    /// As Health gives them: `count` days before `now`.
    public func hourly(days count: Int = Usual.window, now: Date, calendar: Calendar, seed: UInt64 = 7) -> [Date: Double] {
        var random = SeededRandom(seed: seed), out: [Date: Double] = [:]
        for back in 1...max(1, count) {
            guard let day = calendar.date(byAdding: .day, value: -back, to: calendar.startOfDay(for: now)) else { continue }
            for (hour, steps) in hours(weekend: calendar.isDateInWeekend(day), using: &random).enumerated() where steps > 0 {
                if let at = calendar.date(bySettingHour: hour, minute: 0, second: 0, of: day) { out[at] = steps }
            }
        }
        return out
    }
}
#endif
