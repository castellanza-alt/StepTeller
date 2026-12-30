import Foundation

/// A line of Slo's.
public struct SloLine: Sendable, Equatable {
    /// Which phrase it is («towards.1»), to avoid saying the same one twice in a row.
    public let id: String
    public let phrase: Phrase
    public init(id: String, phrase: Phrase) { self.id = id; self.phrase = phrase }
    /// She says how many minutes are left to the goal: the ribbon under the road does not say it again (D-076).
    public var tellsGoalMinutes: Bool { SloTexts.goalMinutes.contains(phrase.key) }
    /// What she says of a feast by herself.
    public var isFeast: Bool { feastWords != nil }
    /// Something she says by herself and only for a moment, a feast or the new year: it counts as said once it has been seen.
    public var isNews: Bool { isFeast || id.hasPrefix(SloVoice.greetingId + ".") || id == SloVoice.offerId }
    public var feastWords: Feast.Words? { id.hasPrefix(SloVoice.feastId + ".") ? Feast.Words(rawValue: phrase.key) : nil }
}

/// What Slo can talk about in the Home (T-048-testi).
public enum SloSituation: String, Sendable, CaseIterable {
    case noData, morning, towards, near, stopTaken, lastStretch, ahead, behind, eveningNear, eveningFar, night
    case done, beyond
    /// From 20 to 22 she pushes whoever has not got there (D-073): little is missing, or much; and the same with the streak at risk.
    case push, pushFar, riskWithoutJolly, riskWithJolly
}

/// The day as Slo sees it.
public struct SloDay: Sendable, Equatable {
    public var steps: Int
    public var goal: Int
    /// Minutes to walk `n` steps at the pace chosen in Settings.
    public var stepsPerMinute: Double
    /// Minutes from midnight.
    public var minuteOfDay: Int
    public var streak: Int
    public var willUseJolly: Bool
    public var willBreak: Bool
    public var hasData: Bool
    /// Steps at the last opening today (nil: first of the day): a stop passed since then is «just taken».
    public var stepsBefore: Int?
    /// Compared with the person's usual at this time (`Usual`); nil: not known.
    public var standing: Usual.Standing?
    /// The one night she does not go to bed (`NewYear.staysUp`).
    public var staysUp: Bool

    public init(steps: Int, goal: Int, stepsPerMinute: Double, minuteOfDay: Int, streak: Int = 0,
                willUseJolly: Bool = false, willBreak: Bool = false, hasData: Bool = true, stepsBefore: Int? = nil,
                standing: Usual.Standing? = nil, staysUp: Bool = false) {
        self.steps = steps; self.goal = goal; self.stepsPerMinute = stepsPerMinute; self.minuteOfDay = minuteOfDay
        self.streak = streak; self.willUseJolly = willUseJolly; self.willBreak = willBreak
        self.hasData = hasData; self.stepsBefore = stepsBefore; self.standing = standing; self.staysUp = staysUp
    }

    public var road: Road { Road(goal: goal) }
    public func minutes(for n: Int) -> Int {
        n > 0 ? max(1, Int((Double(n) / max(1, stepsPerMinute)).rounded(.up))) : 0
    }

    public static let nearSteps = 500
    /// Beyond the flag by at least this many steps.
    public static let beyondSteps = 500
    /// «Little is missing» in the evening: a short walk.
    public static let eveningMinutes = 30
    /// From 20 on: up to here «bastano»; beyond, she proposes ten minutes.
    public static let pushMinutes = 45
    /// Steps of ten minutes at this pace, to the hundred.
    public static func inTenMinutes(stepsPerMinute: Double) -> Int { max(1, Int((stepsPerMinute / 10).rounded())) * 100 }

    /// The stop just taken: passed since the last opening, so its line is said at one opening only; without knowing the
    /// last opening, a few steps ago. Only as long as the red line says the same, and only near the stop: «Siamo a metà!» from
    /// 50% to 55% of the goal, further on it is no longer true (T-059).
    public var justTaken: RoadStop? {
        guard let stop = road.reached(steps: steps).last, road.isPast(stop, steps: steps), road.isAt(stop, steps: steps) else { return nil }
        if let stepsBefore { return stepsBefore < stop.steps ? stop : nil }
        return steps - stop.steps <= 150 ? stop : nil
    }

    /// Night words, from 22:00 to 6:30.
    public static func isNight(minuteOfDay m: Int) -> Bool { m >= 22 * 60 || m < 6 * 60 + 30 }
    public var isNight: Bool { Self.isNight(minuteOfDay: minuteOfDay) }

    /// Slo goes to bed at 22:00, with the flag taken at 20:30, and sleeps until 6:30 (D-094): `Bedtime` has the exceptions.
    public static func sleeps(minuteOfDay m: Int, done: Bool) -> Bool { m >= (done ? 20 * 60 + 30 : 22 * 60) || m < Bedtime.wakes }

    /// First match wins.
    public var situation: SloSituation {
        let hour = minuteOfDay / 60
        guard hasData else { return .noData }
        if steps >= goal {
            // from 20:30 with the flag taken she is in bed: only night words
            if !staysUp, Self.sleeps(minuteOfDay: minuteOfDay, done: true) { return .night }
            return steps - goal >= Self.beyondSteps ? .beyond : .done
        }
        if isNight { return .night }
        let left = goal - steps
        if hour >= 20 {
            let little = minutes(for: left) <= Self.pushMinutes
            if streak > 0, little, willBreak { return .riskWithoutJolly }
            if streak > 0, !little, willUseJolly, hour >= 21 { return .riskWithJolly }
            return little ? .push : .pushFar
        }
        if justTaken != nil { return .stopTaken }
        if let next = road.next(steps: steps), next.steps - steps < Self.nearSteps, road.isNear(next, steps: steps) { return .near }
        if hour >= 18 { return minutes(for: left) <= Self.eveningMinutes ? .eveningNear : .eveningFar }
        if hour < 12, steps * 100 < goal { return .morning }
        guard road.next(steps: steps) != nil else { return .lastStretch }
        switch standing {
        case .ahead: return .ahead
        case .behind: return .behind
        case .level, nil: return .towards
        }
    }
}

/// Slo's lines (T-048-testi.md; for the other places, T-039-testi.md): which one, and with which numbers. The words are in the catalogs.
public enum SloVoice {
    /// `day`: any number that changes with the day; `avoiding`: the id said last (never twice in a row, when the
    /// situation has more than one line).
    public static func home(_ d: SloDay, name: String?, address: Address, day: Int, avoiding last: String? = nil) -> SloLine {
        pick(d.situation.rawValue, lines(d, name: name, address: address), day: day, avoiding: last)
    }

    /// The same phrase with the numbers of now; nil if the situation changed.
    public static func refreshed(_ id: String, _ d: SloDay, name: String?, address: Address) -> SloLine? {
        let parts = id.split(separator: ".")
        guard parts.count == 2, parts[0] == d.situation.rawValue, let i = Int(parts[1]) else { return nil }
        let all = lines(d, name: name, address: address)
        return all.indices.contains(i) ? SloLine(id: id, phrase: all[i]) : nil
    }

    public static func touched(day: Int, feast: Feast? = nil, avoiding last: SloLine? = nil) -> SloLine {
        let id = "touch", all = touch(feast), said = all.firstIndex { $0 == last?.phrase }          // also what she has just said by herself
        return pick(id, all, day: day, avoiding: said.map { "\(id).\($0)" })
    }

    static func touch(_ feast: Feast? = nil) -> [Phrase] { (SloTexts.touch + SeasonTexts.touch(feast)).map { Phrase($0) } }

    /// The phrase of a feast (T-078). It has no minutes in it: those under the road stay (`tellsGoalMinutes`).
    public static func feast(_ words: Feast.Words) -> SloLine { SloLine(id: "\(feastId).\(words.rawValue)", phrase: Phrase(words.rawValue)) }
    static let feastId = "feast"

    // the new year (T-086)
    public static let greetingId = "newyear", offerId = "wrap"
    public static func greeting(_ new: NewYear) -> SloLine { SloLine(id: "\(greetingId).\(new.begun ? 1 : 0)", phrase: new.greeting) }
    public static func offer(_ new: NewYear) -> SloLine { SloLine(id: offerId, phrase: new.offer) }
    /// Under the fireworks her words stay those of the night, unless until ten there are still steps to push for.
    public static func greets(_ d: SloDay) -> Bool {
        switch d.situation {
        case .push, .pushFar, .riskWithJolly, .riskWithoutJolly, .noData: false
        default: true
        }
    }

    private static func pick(_ key: String, _ all: [Phrase], day: Int, avoiding last: String?) -> SloLine {
        var i = ((day % all.count) + all.count) % all.count
        if all.count > 1, "\(key).\(i)" == last { i = (i + 1) % all.count }
        return SloLine(id: "\(key).\(i)", phrase: all[i])
    }

    static func lines(_ d: SloDay, name: String?, address: Address) -> [Phrase] {
        let next = d.road.next(steps: d.steps), stop = next?.index ?? 3       // 3: the goal
        let toNext = (next?.steps ?? d.goal) - d.steps, left = max(0, d.goal - d.steps)
        /// The number is the one that makes the plural.
        func counted(_ key: String, _ n: Int) -> Phrase { Phrase(key, .number(n), plural: n) }
        let towards = [counted(SloTexts.steps[stop], toNext), counted(SloTexts.walk[stop], d.minutes(for: toNext))]
        let newDay = Phrase("slo.newDay", .number(d.goal)), level = Phrase("slo.level")
        func ahead(_ n: Int) -> Phrase { Phrase("slo.ahead", .number(n)) }
        func behind(_ n: Int) -> Phrase { Phrase("slo.behind", .number(n), .number(d.minutes(for: n)), plural: d.minutes(for: n)) }
        /// In the evening the usual takes turns with the line of the hour. Never more steps than the goal still asks: whoever usually walks
        /// far beyond it is not told to.
        func evening(_ line: Phrase) -> [Phrase] {
            switch d.standing {
            case .ahead(let n): [line, ahead(n)]
            case .behind(let n) where n <= left: [line, behind(n)]
            case .behind, .level, nil: [line]
            }
        }
        let minutes = d.minutes(for: left)
        // one step is always one minute: a phrase of its own, so the other has one plural only
        let push = left == 1 ? Phrase("slo.push.last") : Phrase("slo.push", .number(left), .number(minutes), plural: minutes)
        let ten = Phrase("slo.ten", .number(SloDay.inTenMinutes(stepsPerMinute: d.stepsPerMinute)))
        switch d.situation {
        case .noData: return [noData]
        case .morning: return [named(name, Phrase("slo.morning")) { Phrase("slo.morning.name", $0) }, newDay]
        case .towards: return towards + (d.standing == .level ? [level] : [])
        case .near: return [counted(SloTexts.near[min(stop, 2)], toNext)]
        case .stopTaken: return [Phrase(SloTexts.stopTaken[d.justTaken?.index ?? 0])]
        case .lastStretch: return d.road.has(90, steps: d.steps) ? [counted("slo.almost", toNext)] : towards
        case .ahead, .behind:
            switch d.standing {
            case .ahead(let n): return [ahead(n)]
            case .behind(let n): return [counted(SloTexts.thereIsTime[min(stop, 2)], d.minutes(for: toNext))] + (n <= left ? [behind(n)] : [])
            case .level, nil: return towards
            }
        case .eveningNear: return evening(counted("slo.evening.near", minutes))
        case .eveningFar: return evening(Phrase("slo.evening.far"))
        case .push: return [push]
        case .pushFar: return [ten]
        case .riskWithoutJolly: return [push, Phrase("slo.risk", .number(left), .number(d.streak + 1), plural: left)]
        case .riskWithJolly: return [ten, Phrase("slo.risk.jolly")]
        case .night:
            // after midnight the new day has begun: up, she says she is there; asleep, nothing about the day that is over
            let after = d.minuteOfDay < 12 * 60
            if after, d.staysUp { return [newDay] }
            return [goodnight(name)] + (d.steps < d.goal && !after ? [Phrase("slo.night.missed")] : [])
        case .done:
            return [taken(name: name, address: address)]
        case .beyond: return [Phrase("slo.beyond", .number(d.steps - d.goal))]
        }
    }

    /// Her words when she sleeps at any hour, in «Anteprima».
    public static func asleep(name: String?) -> SloLine { SloLine(id: "\(SloSituation.night.rawValue).0", phrase: goodnight(name)) }
    private static func goodnight(_ name: String?) -> Phrase { named(name, Phrase("slo.night")) { Phrase("slo.night.name", $0) } }

    private static func taken(name: String?, address: Address) -> Phrase {
        switch address {
        case .feminine: named(name, Phrase("slo.done.f")) { Phrase("slo.done.f.name", $0) }
        case .masculine: named(name, Phrase("slo.done.m")) { Phrase("slo.done.m.name", $0) }
        case .neutral: named(name, Phrase("slo.done.n")) { Phrase("slo.done.n.name", $0) }
        }
    }

    /// Everything that is said in three ways. Where a language has the same words for all, nobody is asked how to be addressed (D-074).
    public static func addressed(_ address: Address) -> [Phrase] {
        [nil, "Slo"].flatMap { [taken(name: $0, address: address), ready(name: $0, address: address)] }
    }

    // MARK: the other places

    /// Health gives no steps: the same in the Home and in the History.
    public static let noData = Phrase("slo.noData")

    /// First line of the «Jolly used» card. Who opens NEAT after some days hears the true day, not «Ieri». `day` is a `DayKey`: the name of the
    /// day, from a week ago on also with the date.
    public static func jollyUsed(day: String, streak: Int, now: Date, calendar: Calendar) -> Phrase {
        guard let back = (1...400).first(where: { DayKey.of(now, minusDays: $0, calendar: calendar) == day }), back > 1,
              let date = calendar.date(byAdding: .day, value: -back, to: now) else { return Phrase("jolly.used.yesterday", .number(streak), plural: streak) }
        return Phrase("jolly.used.day", .day(date, dated: back >= 7), .number(streak), plural: streak)
    }

    /// A day tapped in the History. `status`: nil without data for that day.
    public static func historyDay(_ day: Phrase.Value, steps n: Int?, goal: Int, status: DayStatus?, isToday: Bool) -> Phrase {
        if isToday, let n, n >= goal { return Phrase("history.today.done", .number(n), plural: n) }
        if isToday { return Phrase("history.today", .number(n ?? 0), plural: n ?? 0) }
        guard let n, let status else {
            // saved without steps: the phone stayed home
            return status == .saved ? Phrase("history.saved.noSteps", day) : Phrase("history.unknown", day)
        }
        switch status {
        case .reached: return Phrase("history.reached", day, .number(n), plural: n)
        case .saved: return Phrase("history.saved", day, .number(n), plural: n)
        case .missed, .inProgress: return Phrase(Road(goal: goal).whereEnded(steps: n) ?? "history.missed", day, .number(n), plural: n)
        }
    }

    /// At the flag, in the pointed bubble.
    public static let flagShout = Phrase("slo.shout")

    /// Last screen of the first launch.
    public static func ready(name: String?, address: Address) -> Phrase {
        switch address {
        case .feminine: named(name, Phrase("first.ready.f")) { Phrase("first.ready.f.name", $0) }
        case .masculine: named(name, Phrase("first.ready.m")) { Phrase("first.ready.m.name", $0) }
        case .neutral: named(name, Phrase("first.ready.n")) { Phrase("first.ready.n.name", $0) }
        }
    }

    /// Its small line: the goal and where it is, true also for who has already walked. `steps` 0 when not known yet.
    public static func readyRoad(goal: Int, steps: Int) -> Phrase {
        Road(goal: goal).isDone(steps: steps) ? Phrase("first.ready.done") : Phrase("first.ready.road", .number(goal))
    }

    /// The phrase with the name, or the one without.
    public static func named(_ name: String?, _ without: Phrase, _ with: (Phrase.Value) -> Phrase) -> Phrase {
        cleanName(name).map { with(.text($0)) } ?? without
    }

    /// Trimmed, on one line, at most 24 characters, no asterisks (they mark the red parts); nil if empty.
    public static func cleanName(_ raw: String?) -> String? {
        let one = (raw ?? "").replacingOccurrences(of: "*", with: "").components(separatedBy: .newlines).joined(separator: " ")
            .trimmingCharacters(in: .whitespaces)
        // trimmed again after the cut, which may fall right after a space
        return one.isEmpty ? nil : String(one.prefix(24)).trimmingCharacters(in: .whitespaces)
    }

    // MARK: notifications (sender NEAT)

    public static func reminder(_ message: ReminderMessage) -> Notice {
        switch message {
        case let .precise(minutes, _, _, remaining, inTenMinutes, warning):
            // the same words as in the Home from 20 to 22 (D-073)
            let body = if minutes <= SloDay.pushMinutes {
                switch warning {
                case .wouldUseJolly?: Phrase("n.little.jolly", .number(minutes), plural: minutes)
                // the plural is of the days
                case let .wouldBreak(streak)? where minutes == 1: Phrase("n.little.streak.minute", .number(streak), plural: streak)
                case let .wouldBreak(streak)?: Phrase("n.little.streak", .number(minutes), .number(streak), plural: streak)
                case nil: Phrase("n.little", .number(minutes), plural: minutes)
                }
            } else if case .wouldUseJolly? = warning { Phrase("n.far.jolly", .number(inTenMinutes)) } else { Phrase("n.far", .number(inTenMinutes)) }
            return Notice(title: Phrase("n.push", .number(remaining), plural: remaining), body: body)
        case .generic: return Notice(title: Phrase("n.unknown"), body: Phrase("n.unknown.body"))
        }
    }

    public static func event(_ e: StreakEvent, steps n: Int) -> Notice {
        let days = e.streak, left = e.jolly
        switch e.kind {
        case .goalReached: return Notice(title: Phrase("notif.goal.title"), body: Phrase("notif.goal.steps", .number(n), plural: n))
        case .jollyEarned: return Notice(title: Phrase("notif.earned"), body: Phrase("notif.earned.body", .number(days), .number(left), plural: days))
        case .jollyUsed:
            let body = if left <= 0 { Phrase("notif.used.last", .number(days), plural: days) }
            else if days == 1 { Phrase("notif.used.oneDay", .number(left), plural: left) }
            else { Phrase("notif.used.body", .number(days), .number(left), plural: left) }
            return Notice(title: Phrase("notif.used"), body: body)
        }
    }
    /// A goal reached before, without its steps.
    public static let goalNotice = Notice(title: Phrase("notif.goal.title"), body: Phrase("notif.goal.party"))
}
