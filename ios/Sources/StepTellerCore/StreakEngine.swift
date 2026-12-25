import Foundation

/// Outcome of one day in the streak computation.
public enum DayStatus: Sendable, Equatable {
    case reached       // goal reached
    case saved         // missed but saved by a Jolly
    case missed        // missed (streak broken, or nothing to save)
    case inProgress    // today, goal not reached yet
}

public struct StreakState: Sendable, Equatable {
    /// Consecutive days at goal (today included once reached).
    public var streak = 0
    /// Longest streak since counting started.
    public var longest = 0
    /// First and last successful day of the longest streak (the most recent one on ties).
    public var longestStart: Date?
    public var longestEnd: Date?
    /// Jollies available.
    public var jolly = 0
    public var jollyEarned = 0
    public var jollyUsed = 0
    /// Christmas gifts counted (`JollyGift`), included in `jolly`.
    public var jollyGifted = 0
    /// Consecutive successful days since the last Jolly earned or spent (0…14).
    public var counter = 0
    public var statuses: [Date: DayStatus] = [:]
    public var todayReached = false
    /// Today not reached yet and a streak to save: at midnight a Jolly is spent.
    public var todayWouldUseJolly = false
    /// Today not reached yet, a streak and no Jolly: at midnight it breaks.
    public var todayWouldBreak = false
    /// Today not reached yet and reaching it would earn a Jolly (the 15th day in a row).
    public var todayWouldEarnJolly = false
    /// Days on which a Jolly was earned (start of day, oldest first). The days a Jolly was spent are the
    /// `.saved` ones in `statuses`. Used to announce the events once (`StreakEvents`).
    public var jollyEarnedDays: [Date] = []
    /// The streak on the days a Jolly was earned or spent: the card tells that one, whenever it is seen.
    public var streakAtJolly: [Date: Int] = [:]

    public var daysToNextJolly: Int { StreakEngine.jollyEvery - counter }
    /// The day these numbers were counted on (start of day).
    public var day: Date?
    /// What the Home shows: until Slo gets to the flag (`arrived`) today's goal does not count. Numbers of an earlier day
    /// stay as they are: nothing of today is in them.
    public func shownStreak(arrived: Bool, today: Date) -> Int {
        todayReached && !arrived && day == today ? streak - 1 : streak
    }
    /// The same for the Jolly that today's goal earns (the 15th day).
    public func shownJolly(arrived: Bool, today: Date) -> Int {
        todayReached && !arrived && day == today && jollyEarnedDays.last == today ? jolly - 1 : jolly
    }
    public init() {}
}

/// Rules (agreed with Will, 8 October 2026):
/// - a day succeeds if steps ≥ that day's goal; today never breaks the streak;
/// - every 15 consecutive successful days earn 1 Jolly (no cap);
/// - a missed day with streak > 0 spends 1 Jolly, if available: the streak stays, **does not grow**
///   and the count towards the next Jolly restarts from 0;
/// - a missed day without a Jolly resets the streak (and the count); the record stays.
/// No Jolly is spent while the streak is 0: there is nothing to save.
/// - a Christmas gift (`JollyGift`, D-040) adds 1 Jolly at the start of the day it was received, before that day
///   is judged: a gift received today already saves today if it is missed. It does not touch streak or count.
///   Gifts before the start of the count belong to a count that no longer exists and are ignored.
public enum StreakEngine {
    public static let jollyEvery = 15

    /// - Parameters:
    ///   - start: first day of the count (start of day).
    ///   - steps: steps per day (key = start of day); missing days = 0.
    ///   - gifts: days of the Christmas gifts received (start of day, see `JollyGift.days`).
    public static func compute(start: Date, initialJolly: Int = 3, steps: [Date: Int],
                               goals: GoalHistory, gifts: [Date] = [], now: Date, calendar: Calendar) -> StreakState {
        var s = StreakState()
        s.jolly = initialJolly
        var currentStart: Date?
        let first = calendar.startOfDay(for: start)
        let today = calendar.startOfDay(for: now)
        guard first <= today else { return s }
        var giftsByDay: [Date: Int] = [:]
        for g in gifts { giftsByDay[calendar.startOfDay(for: g), default: 0] += 1 }

        func receiveGifts(_ day: Date) {
            guard let n = giftsByDay[day] else { return }
            s.jolly += n
            s.jollyGifted += n
        }

        func apply(reached: Bool, day: Date) {
            if reached {
                if s.streak == 0 { currentStart = day }
                s.streak += 1
                s.counter += 1
                if s.streak >= s.longest {
                    s.longest = s.streak
                    s.longestStart = currentStart
                    s.longestEnd = day
                }
                s.statuses[day] = .reached
                if s.counter == jollyEvery { s.jolly += 1; s.jollyEarned += 1; s.counter = 0; s.jollyEarnedDays.append(day); s.streakAtJolly[day] = s.streak }
            } else if s.streak > 0 && s.jolly > 0 {
                s.jolly -= 1
                s.jollyUsed += 1
                s.counter = 0
                s.statuses[day] = .saved
                s.streakAtJolly[day] = s.streak
            } else {
                s.streak = 0
                s.counter = 0
                s.statuses[day] = .missed
            }
        }

        var day = first
        while day < today {
            receiveGifts(day)
            apply(reached: (steps[day] ?? 0) >= goals.goal(on: day), day: day)
            guard let next = calendar.date(byAdding: .day, value: 1, to: day) else { break }
            day = next
        }
        // today: provisional
        s.day = today
        receiveGifts(today)
        if (steps[today] ?? 0) >= goals.goal(on: today) {
            apply(reached: true, day: today)
            s.todayReached = true
        } else {
            s.statuses[today] = .inProgress
            s.todayWouldUseJolly = s.streak > 0 && s.jolly > 0
            s.todayWouldBreak = s.streak > 0 && s.jolly == 0
            s.todayWouldEarnJolly = s.counter == jollyEvery - 1
        }
        return s
    }
}
