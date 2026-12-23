import Foundation

/// How Slo speaks to the reader (T-039). Saved on the phone only.
public enum Address: String, Sendable, CaseIterable {
    case feminine = "f", masculine = "m", neutral = "n"
    /// Nothing chosen: no gender.
    public static func saved(_ raw: String?) -> Address { raw.flatMap(Address.init(rawValue:)) ?? .neutral }
}

/// One stop between the house and the flag.
public struct RoadStop: Sendable, Equatable {
    /// 0, 1, 2: a quarter, half, three quarters.
    public let index: Int
    /// Position on the road, 0 (house) … 1 (flag).
    public let fraction: Double
    /// Steps needed to get there.
    public let steps: Int
}

/// The road of the day (T-039, D-064): from the house to the flag (the goal), with three stops, whatever the goal: a quarter, half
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
    public func isDone(steps: Int) -> Bool { steps >= goal }
    public func reached(steps: Int) -> [RoadStop] { stops.filter { steps >= $0.steps } }
    /// The next stop; nil on the last stretch (then the flag is next) or when done.
    public func next(steps: Int) -> RoadStop? { stops.first { steps < $0.steps } }

    /// How far one already is, for who meets Slo in the middle of a day (last screen of the first launch).
    public enum Along: Sendable, Equatable { case beforeFirst(RoadStop), between(next: RoadStop), lastStretch, flag }
    public func along(steps: Int) -> Along {
        if isDone(steps: steps) { return .flag }
        guard let next = next(steps: steps) else { return .lastStretch }
        return next.index == 0 ? .beforeFirst(next) : .between(next: next)
    }

    /// `percent` of the road is done.
    func has(_ percent: Int, steps: Int) -> Bool { steps * 100 >= goal * percent }
    private func stretch(steps: Int) -> (below: Int, now: String, history: String?)? {
        isDone(steps: steps) ? nil : SloTexts.stretches.first { !has($0.below, steps: steps) }
    }
    /// The red line says this stop is done («Un quarto è fatto»), and not yet that the next one is near.
    func isPast(_ stop: RoadStop, steps: Int) -> Bool { !isDone(steps: steps) && stretch(steps: steps)?.now == SloTexts.stopDone[stop.index] }
    /// The red line says «Quasi a…».
    func isNear(_ stop: RoadStop, steps: Int) -> Bool { !isDone(steps: steps) && stretch(steps: steps)?.now == SloTexts.stopNear[stop.index] }
    /// «Quasi a metà».
    public func whereNow(steps: Int) -> String { stretch(steps: steps)?.now ?? SloTexts.flagTaken }
    /// «più di metà strada», for a past day without the flag; nil when little was done.
    public func whereEnded(steps: Int) -> String? { stretch(steps: steps)?.history }
}
