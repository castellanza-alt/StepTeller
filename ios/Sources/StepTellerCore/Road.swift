import Foundation

/// How Slo speaks to the reader (T-039). Saved on the phone only.
public enum Address: String, Sendable, CaseIterable {
    case feminine = "f", masculine = "m", neutral = "n"
    /// Nothing chosen: no gender.
    public static func saved(_ raw: String?) -> Address { raw.flatMap(Address.init(rawValue:)) ?? .neutral }
}

/// One stop between the bed and the flag.
public struct RoadStop: Sendable, Equatable {
    /// 0, 1, 2: a quarter, half, three quarters.
    public let index: Int
    /// Position on the road, 0 (bed) … 1 (flag).
    public let fraction: Double
    /// Steps needed to get there.
    public let steps: Int
}

/// The road of the day (T-039, D-064): from the bed to the flag (the goal), with three stops, whatever the goal: a quarter, half
/// and three quarters. Nobody names the places: one says how much is done.
public struct Road: Sendable, Equatable {
    public let goal: Int
    public let stops: [RoadStop]

    public init(goal: Int) {
        self.goal = max(0, goal)
        // the first whole step past the fraction: at that count the stop is reached
        stops = goal <= 0 ? [] : (1...3).map { RoadStop(index: $0 - 1, fraction: Double($0) / 4, steps: (goal * $0 + 3) / 4) }
    }

    /// Slo's position, 0 … 1 (she waits at the flag once there). Goal 0: at the flag.
    public func position(steps: Int) -> Double {
        goal > 0 ? min(1, max(0, Double(steps) / Double(goal))) : 1
    }
    /// Where she is when the app comes in sight, before anyone looks and before she walks. `now`: the place today's steps want, nil if they are not
    /// known yet. `left`: where she was left today, 0 on a new day, whatever yesterday's place was. `there`: she does not walk (she sleeps on, Reduce Motion).
    public static func place(now: Double?, left: Double, there: Bool) -> Double {
        guard let now else { return left }
        return there ? now : min(left, now)
    }
    public func isDone(steps: Int) -> Bool { steps >= goal }
    public func reached(steps: Int) -> [RoadStop] { stops.filter { steps >= $0.steps } }
    /// The next stop; nil on the last stretch (then the flag is next) or when done.
    public func next(steps: Int) -> RoadStop? { stops.first { steps < $0.steps } }

    /// `percent` of the road is done.
    func has(_ percent: Int, steps: Int) -> Bool { steps * 100 >= goal * percent }
    private func stretch(steps: Int) -> (below: Int, stop: SloTexts.Stretch, history: String?)? {
        isDone(steps: steps) ? nil : SloTexts.stretches.first { !has($0.below, steps: steps) }
    }
    /// This stop is done, and the next one is not near yet.
    func isPast(_ stop: RoadStop, steps: Int) -> Bool { stretch(steps: steps)?.stop == .past(stop.index) }
    /// She is still there: up to 5% of the goal beyond it.
    func isAt(_ stop: RoadStop, steps: Int) -> Bool { steps >= stop.steps && steps * 100 <= goal * (25 * (stop.index + 1) + 5) }
    func isNear(_ stop: RoadStop, steps: Int) -> Bool { stretch(steps: steps)?.stop == .near(stop.index) }
    /// The key of «{giorno}: {n} passi, più di metà strada.», for a past day without the flag; nil when little was done.
    func whereEnded(steps: Int) -> String? { stretch(steps: steps)?.history }
}
