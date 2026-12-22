import Foundation

/// How Slo speaks to the reader (T-039). Saved on the phone only.
public enum Address: String, Sendable, CaseIterable {
    case feminine = "f", masculine = "m", neutral = "n"
    /// Nothing chosen: no gender.
    public static func saved(_ raw: String?) -> Address { raw.flatMap(Address.init(rawValue:)) ?? .neutral }
}

/// A place on the day's road.
public enum RoadPlace: String, Sendable, CaseIterable {
    case house, bench, fountain, bridge, flag

    /// «la panchina».
    public var italian: String {
        switch self {
        case .house: "casa"
        case .bench: "la panchina"
        case .fountain: "la fontana"
        case .bridge: "il ponte"
        case .flag: "la bandierina"
        }
    }
    /// «alla panchina», «al ponte».
    public var italianTo: String {
        switch self {
        case .house: "a casa"
        case .bridge: "al ponte"
        default: "al" + italian
        }
    }
    public var italianCapitalized: String { italian.prefix(1).uppercased() + italian.dropFirst() }
}

/// One stop between the house and the flag.
public struct RoadStop: Sendable, Equatable {
    public let place: RoadPlace
    /// Position on the road, 0 (house) … 1 (flag).
    public let fraction: Double
    /// Steps needed to get there.
    public let steps: Int
}

/// The road of the day (T-039): from the house to the flag (the goal), with stops at a quarter, half and three
/// quarters; under 4,000 steps two stops only, at a third and two thirds.
public struct Road: Sendable, Equatable {
    public static let shortGoal = 4_000
    public let goal: Int
    public let stops: [RoadStop]

    public init(goal: Int) {
        self.goal = max(0, goal)
        let places: [(RoadPlace, Int, Int)] = goal < Self.shortGoal
            ? [(.bench, 1, 3), (.fountain, 2, 3)]
            : [(.bench, 1, 4), (.fountain, 2, 4), (.bridge, 3, 4)]
        // the first whole step past the fraction: at that count the stop is reached
        stops = goal <= 0 ? [] : places.map { place, n, d in
            RoadStop(place: place, fraction: Double(n) / Double(d), steps: (goal * n + d - 1) / d)
        }
    }

    /// Slo's position, 0 … 1 (she waits at the flag once there). Goal 0: at the flag.
    public func position(steps: Int) -> Double {
        goal > 0 ? min(1, max(0, Double(steps) / Double(goal))) : 1
    }
    public func isDone(steps: Int) -> Bool { steps >= goal }
    public func reached(steps: Int) -> [RoadStop] { stops.filter { steps >= $0.steps } }
    /// The next stop; nil on the last stretch (then the flag is next) or when done.
    public func next(steps: Int) -> RoadStop? { stops.first { steps < $0.steps } }
    /// The last place reached, for the History («fino al ponte»).
    public func lastPlace(steps: Int) -> RoadPlace {
        isDone(steps: steps) ? .flag : reached(steps: steps).last?.place ?? .house
    }
}
