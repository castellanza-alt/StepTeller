import Foundation

/// A line of Slo's: Italian text with the parts in red between asterisks («mancano *1.200* passi»).
public struct SloLine: Sendable, Equatable {
    /// Which phrase it is («towards.1»), to avoid saying the same one twice in a row.
    public let id: String
    public let marked: String
    public init(id: String, marked: String) { self.id = id; self.marked = marked }

    public var plain: String { marked.replacingOccurrences(of: "*", with: "") }
    /// Pieces in order, red or not.
    public var runs: [(text: String, red: Bool)] {
        marked.split(separator: "*", omittingEmptySubsequences: false).enumerated()
            .map { (String($0.element), $0.offset % 2 == 1) }.filter { !$0.0.isEmpty }
    }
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

    public init(steps: Int, goal: Int, stepsPerMinute: Double, minuteOfDay: Int, streak: Int = 0,
                willUseJolly: Bool = false, willBreak: Bool = false, hasData: Bool = true, stepsBefore: Int? = nil,
                standing: Usual.Standing? = nil) {
        self.steps = steps; self.goal = goal; self.stepsPerMinute = stepsPerMinute; self.minuteOfDay = minuteOfDay
        self.streak = streak; self.willUseJolly = willUseJolly; self.willBreak = willBreak
        self.hasData = hasData; self.stepsBefore = stepsBefore; self.standing = standing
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
    /// last opening, a few steps ago. Only as long as the red line says the same.
    public var justTaken: RoadStop? {
        guard let stop = road.reached(steps: steps).last, road.isPast(stop, steps: steps) else { return nil }
        if let stepsBefore { return stepsBefore < stop.steps ? stop : nil }
        return steps - stop.steps <= 150 ? stop : nil
    }

    /// Night words, from 22:00 to 6:30.
    public static func isNight(minuteOfDay m: Int) -> Bool { m >= 22 * 60 || m < 6 * 60 + 30 }
    public var isNight: Bool { Self.isNight(minuteOfDay: minuteOfDay) }

    /// Slo goes to bed at 22:00, with the flag taken at 20:30. After midnight she is up: the new day has begun and she says
    /// she is there, whenever one wants.
    public static func sleeps(minuteOfDay m: Int, done: Bool) -> Bool { m >= (done ? 20 * 60 + 30 : 22 * 60) }

    /// First match wins.
    public var situation: SloSituation {
        let hour = minuteOfDay / 60
        guard hasData else { return .noData }
        if steps >= goal {
            // from 20:30 with the flag taken she is in bed: only night words
            if Self.sleeps(minuteOfDay: minuteOfDay, done: true) { return .night }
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

/// Slo's lines (T-048-testi.md; for the other places, T-039-testi.md). Italian only for now: the other languages show these too.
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
        return all.indices.contains(i) ? SloLine(id: id, marked: all[i]) : nil
    }

    public static func touched(day: Int, avoiding last: String? = nil) -> SloLine {
        pick("touch", touch, day: day, avoiding: last)
    }

    static let touch = SloTexts.touch + SeasonTexts.touch

    private static func pick(_ key: String, _ all: [String], day: Int, avoiding last: String?) -> SloLine {
        var i = ((day % all.count) + all.count) % all.count
        if all.count > 1, "\(key).\(i)" == last { i = (i + 1) % all.count }
        return SloLine(id: "\(key).\(i)", marked: all[i])
    }

    static func lines(_ d: SloDay, name: String?, address: Address) -> [String] {
        let next = d.road.next(steps: d.steps)
        let toNext = (next?.steps ?? d.goal) - d.steps
        let left = max(0, d.goal - d.steps)
        let min = d.minutes(for: toNext), minLeft = d.minutes(for: left)
        let away = switch d.standing { case .ahead(let n), .behind(let n): n; case .level, nil: 0 }
        let place = next.map { SloTexts.stopWhere[$0.index] } ?? "all'obiettivo"
        /// The lines of `SloTexts` with the numbers of the next stop, or of the flag on the last stretch.
        func fill(_ all: [String]) -> [String] {
            let toUsual = d.minutes(for: away)
            let values = ["{passi}": steps(toNext), "{minuti}": minutes(min), "{min}": red(min), "{n}": red(toNext), "{dove}": place,
                          "{obiettivo}": "\(red(d.goal)) \(steps(d.goal))", "{solito}": red(away), "{pari}": "\(red(toUsual)) \(minutes(toUsual))"]
            return all.map { line in values.reduce(named(line, name)) { $0.replacingOccurrences(of: $1.key, with: $1.value) } }
        }
        /// In the evening the usual takes turns with the line of the hour.
        func evening(_ line: String) -> [String] {
            switch d.standing {
            case .ahead: [line] + fill([SloTexts.ahead])
            case .behind: [line] + fill([SloTexts.behind])
            case .level, nil: [line]
            }
        }
        let push = "Dai, ti \(missing(left)) \(red(left)) \(steps(left)), \(enough(minLeft)) \(red(minLeft)) \(minutes(minLeft))."
        let ten = "Dai, anche *10* minuti contano: sono \(red(SloDay.inTenMinutes(stepsPerMinute: d.stepsPerMinute))) passi in più."
        switch d.situation {
        case .noData:
            return ["Non riesco a vedere i tuoi passi."]
        case .morning: return fill(SloTexts.morning)
        case .towards: return fill(SloTexts.towards + (d.standing == .level ? [SloTexts.level] : []))
        case .near: return fill(SloTexts.near)
        case .stopTaken: return [SloTexts.stopTaken[d.justTaken?.index ?? 0]]
        case .lastStretch: return fill(d.road.has(90, steps: d.steps) ? SloTexts.almostDone : SloTexts.towards)
        case .ahead: return fill([SloTexts.ahead])
        case .behind: return fill([SloTexts.behind, SloTexts.thereIsTime])
        case .eveningNear: return evening("Un giro di \(red(minLeft)) \(minutes(minLeft)) e per oggi abbiamo finito.")
        case .eveningFar: return evening(SloTexts.eveningFar)
        case .push: return [push]
        case .pushFar: return [ten]
        case .riskWithoutJolly: return [push, "Ancora \(red(left)) \(steps(left)) e la serie arriva a \(red(d.streak + 1)) giorni."]
        case .riskWithJolly: return [ten, "Se ti fermi qui, un Jolly salva la serie."]
        case .night:
            // after midnight the new day has begun: nothing about tomorrow
            if d.minuteOfDay < 12 * 60 { return fill([SloTexts.newDay]) }
            return [named("Buonanotte, {nome}. A domani.", name)] + (d.steps < d.goal ? ["Oggi va così. Domani si riparte."] : [])
        case .done:
            let taken = switch address {
            case .feminine: "*Obiettivo raggiunto!* Brava, {nome}."
            case .masculine: "*Obiettivo raggiunto!* Bravo, {nome}."
            case .neutral: "*Obiettivo raggiunto!* Ottimo, {nome}."
            }
            return [named(taken, name)]
        case .beyond:
            return ["\(red(d.steps - d.goal)) passi in più. Ehi, aspettami!"]
        }
    }

    // MARK: the other places

    /// First line of the «Jolly used» card. Who opens NEAT after some days hears the true day, not «Ieri».
    public static func jollyUsed(day: String, streak: Int, now: Date, calendar: Calendar) -> String {
        "\(when(day, now: now, calendar: calendar)) l'obiettivo era lontano, ma la serie di *\(days(streak))* è salva."
    }

    /// `day` is a `DayKey`: «Ieri», «Domenica», or with the date from a week ago on: «Domenica 13 dicembre».
    static func when(_ day: String, now: Date, calendar: Calendar) -> String {
        guard let back = (1...400).first(where: { DayKey.of(now, minusDays: $0, calendar: calendar) == day }), back > 1,
              let date = calendar.date(byAdding: .day, value: -back, to: now) else { return "Ieri" }
        let f = DateFormatter()
        f.locale = Locale(identifier: "it_IT")
        f.calendar = calendar
        f.timeZone = calendar.timeZone
        f.dateFormat = back < 7 ? "EEEE" : "EEEE d MMMM"
        let name = f.string(from: date)
        return name.prefix(1).uppercased() + name.dropFirst()
    }

    /// A day tapped in the History. `status`: nil without data for that day.
    public static func historyDay(name day: String, steps n: Int?, goal: Int, status: DayStatus?, isToday: Bool) -> SloLine {
        let text: String
        if isToday, let n, n >= goal { text = "Oggi obiettivo raggiunto: \(red(n)) \(steps(n))." }
        else if isToday { text = "Oggi siamo a \(red(n ?? 0)) \(steps(n ?? 0)), per ora." }
        else if let n, let status {
            switch status {
            case .reached: text = "\(day): \(red(n)) \(steps(n)). Obiettivo raggiunto!"
            case .saved: text = "\(day): \(red(n)) \(steps(n)). Ci ha pensato un Jolly."
            case .missed, .inProgress:
                text = "\(day): \(red(n)) \(steps(n))" + (Road(goal: goal).whereEnded(steps: n).map { ", \($0)." } ?? ".")
            }
        } else if status == .saved { text = "\(day): ci ha pensato un Jolly."      // the phone stayed home
        } else { text = "\(day): di quel giorno non so niente." }
        return SloLine(id: "history", marked: text)
    }

    /// At the flag, in the pointed bubble.
    public static let flagShout = SloTexts.shout

    /// Last screen of the first launch.
    public static func ready(name: String?, address: Address) -> String {
        let text = switch address {
        case .feminine: "Pronta, *{nome}*?\nSi parte!"
        case .masculine: "Pronto, *{nome}*?\nSi parte!"
        case .neutral: "Si parte, *{nome}*!"
        }
        return named(text, name)
    }

    /// Its small line: the goal and where it is, true also for who has already walked. `steps` 0 when not known yet.
    public static func readyRoad(goal: Int, steps: Int) -> String {
        Road(goal: goal).isDone(steps: steps) ? "L'obiettivo di oggi è già raggiunto. Ti aspetto al traguardo."
            : "L'obiettivo di oggi è a \(ItalianFormat.integer(goal)) passi. Io sono già sulla strada."
    }

    /// `{nome}` with its comma goes away when the name is missing.
    public static func named(_ text: String, _ name: String?) -> String {
        let name = cleanName(name)
        guard let name else {
            return text.replacingOccurrences(of: ", *{nome}*", with: "").replacingOccurrences(of: ", {nome}", with: "")
        }
        return text.replacingOccurrences(of: "{nome}", with: name)
    }

    /// Trimmed, on one line, at most 24 characters, no asterisks (they mark the red parts); nil if empty.
    public static func cleanName(_ raw: String?) -> String? {
        let one = (raw ?? "").replacingOccurrences(of: "*", with: "").components(separatedBy: .newlines).joined(separator: " ")
            .trimmingCharacters(in: .whitespaces)
        // trimmed again after the cut, which may fall right after a space
        return one.isEmpty ? nil : String(one.prefix(24)).trimmingCharacters(in: .whitespaces)
    }

    // MARK: notifications (sender NEAT)

    public static func reminder(_ message: ReminderMessage) -> ReminderContent {
        switch message {
        case let .precise(minutes, _, _, remaining, inTenMinutes, warning):
            // the same words as in the Home from 20 to 22 (D-073)
            let little = minutes <= SloDay.pushMinutes
            var body = little ? "\(enough(minutes).capitalized) \(minutes) \(Self.minutes(minutes))."
                : "Anche 10 minuti contano: sono \(ItalianFormat.integer(inTenMinutes)) passi in più."
            switch warning {
            case .wouldUseJolly?: body += " Se ti fermi qui, un Jolly salva la serie."
            case let .wouldBreak(streak)? where little: body += " Così la serie di \(days(streak)) continua."
            case .wouldBreak?, nil: break
            }
            return ReminderContent(title: "Dai, ti \(missing(remaining)) \(ItalianFormat.integer(remaining)) \(steps(remaining))", body: body)
        case .generic:
            return ReminderContent(title: "Quanto manca all'obiettivo?", body: "Vieni a vedere.")
        }
    }

    public static func event(_ e: StreakEvent, steps n: Int) -> ReminderContent {
        switch e.kind {
        case .goalReached:
            return ReminderContent(title: "Obiettivo raggiunto!", body: "\(ItalianFormat.integer(n)) \(steps(n)). Vieni a festeggiare con me.")
        case .jollyEarned:
            return ReminderContent(title: "Un Jolly per te!", body: "\(days(e.streak)) di fila. Ora ne hai \(e.jolly).")
        case .jollyUsed:
            let left = e.jolly > 0 ? " \(remain(e.jolly))." : ""
            return ReminderContent(title: "Ci ha pensato un Jolly", body: "La serie di \(days(e.streak)) è salva.\(left)")
        }
    }

    // MARK: Italian plurals

    public static func days(_ n: Int) -> String { n == 1 ? "1 giorno" : "\(ItalianFormat.integer(n)) giorni" }
    /// «Te ne restano 2», «Te ne resta 1».
    public static func remain(_ n: Int) -> String { n == 1 ? "Te ne resta 1" : "Te ne restano \(n)" }
    static func red(_ n: Int) -> String { "*\(ItalianFormat.integer(n))*" }
    static func steps(_ n: Int) -> String { n == 1 ? "passo" : "passi" }
    static func minutes(_ n: Int) -> String { n == 1 ? "minuto" : "minuti" }
    static func missing(_ n: Int) -> String { n == 1 ? "manca" : "mancano" }
    static func enough(_ minutes: Int) -> String { minutes == 1 ? "basta" : "bastano" }
}
