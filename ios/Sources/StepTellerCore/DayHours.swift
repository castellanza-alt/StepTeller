import Foundation

/// Today hour by hour, as the Home draws it (T-068, D-083): which hours are there, how tall each one is and what is not known. Pure and
/// never kept: the steps come from Health (`HistoryProvider.hourlySteps`) and stay in memory. They do not correct the day's number.
public struct DayHours: Equatable, Sendable {
    /// What Health said of today, and when it was asked.
    public struct Reading: Equatable, Sendable {
        /// By the start of their hour.
        public let steps: [Date: Double]
        public let at: Date
        public init(steps: [Date: Double], at: Date) { self.steps = steps; self.at = at }
        public var isEmpty: Bool { !steps.values.contains { $0 > 0 } }
    }

    public enum State: Equatable, Sendable {
        /// Still to come, or not read: never shown as an hour without steps.
        case unknown
        /// Read: no steps.
        case still
        /// 0 … 1 of the tallest.
        case walked(Double)
    }

    /// A best hour with fewer steps than this does not fill the height: the first 40 of the morning are not a tall one.
    public static let least = 1_000
    /// From midnight to six, all together: as many as these and the night is shown too.
    public static let nightSteps = 200
    /// Small hours stay visible beside a long walk.
    static let curve = 0.62

    /// 6, or 0 when the night counts.
    public let first: Int
    /// From `first` to 23.
    public let hours: [State]
    /// The hour of now; nil while nothing is known of it.
    public let current: Int?

    /// `reading` nil: Health has not answered. The hours are those of the phone's clock, as in `Usual`: of the day an hour is repeated, both.
    public init(_ reading: Reading?, now: Date, calendar: Calendar) {
        let hour = calendar.component(.hour, from: now)
        var steps = Array(repeating: 0.0, count: 24), read = -1
        if let reading, reading.at <= now, calendar.isDate(reading.at, inSameDayAs: now) {
            read = calendar.component(.hour, from: reading.at)
            for (at, n) in reading.steps where calendar.isDate(at, inSameDayAs: now) { steps[calendar.component(.hour, from: at)] += n }
        }
        let counts = steps.map { Int($0.rounded()) }, tallest = Double(max(Self.least, counts.max() ?? 0))
        let start = hour < 6 || counts[..<6].reduce(0, +) >= Self.nightSteps ? 0 : 6
        first = start
        hours = (start..<24).map { h in
            // an hour that began after the reading is not without steps: nobody has looked yet
            guard h <= min(hour, read) else { return .unknown }
            return counts[h] > 0 ? .walked(pow(Double(counts[h]) / tallest, Self.curve)) : .still
        }
        current = hour <= read ? hour : nil
    }

    public subscript(hour: Int) -> State { hours.indices.contains(hour - first) ? hours[hour - first] : .unknown }
    /// Nothing is known yet.
    public var isBlank: Bool { hours.allSatisfy { $0 == .unknown } }
    /// The hours with a number under them.
    public var labels: [Int] { Array(stride(from: first, through: 24, by: 6)) }
}
