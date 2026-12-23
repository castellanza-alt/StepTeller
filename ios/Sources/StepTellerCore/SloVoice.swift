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

/// What Slo can talk about in the Home (T-039-testi).
public enum SloSituation: String, Sendable, CaseIterable {
    case noData, morning, towards, near, stopTaken, lastStretch, behind, eveningNear, eveningFar, night
    case done, beyond, riskWithJolly, riskWithoutJolly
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

    public init(steps: Int, goal: Int, stepsPerMinute: Double, minuteOfDay: Int, streak: Int = 0,
                willUseJolly: Bool = false, willBreak: Bool = false, hasData: Bool = true, stepsBefore: Int? = nil) {
        self.steps = steps; self.goal = goal; self.stepsPerMinute = stepsPerMinute; self.minuteOfDay = minuteOfDay
        self.streak = streak; self.willUseJolly = willUseJolly; self.willBreak = willBreak
        self.hasData = hasData; self.stepsBefore = stepsBefore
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
            if isNight || Self.sleeps(minuteOfDay: minuteOfDay, done: true) { return .night }
            return steps - goal >= Self.beyondSteps ? .beyond : .done
        }
        if isNight { return .night }
        if justTaken != nil { return .stopTaken }
        let left = goal - steps
        if hour >= 20, streak > 0 {
            if willUseJolly { return .riskWithJolly }
            if willBreak { return .riskWithoutJolly }
        }
        if let next = road.next(steps: steps), next.steps - steps < Self.nearSteps, road.isNear(next, steps: steps) { return .near }
        if hour >= 18 { return minutes(for: left) <= Self.eveningMinutes ? .eveningNear : .eveningFar }
        if hour < 12, steps * 100 < goal { return .morning }
        guard road.next(steps: steps) != nil else { return .lastStretch }
        // behind: a fifth of the road less than a steady day from 7 to 21
        let expected = Double(minuteOfDay - 7 * 60) / Double(14 * 60)
        if hour >= 12, road.position(steps: steps) < expected - 0.2 { return .behind }
        return .towards
    }
}

/// Slo's lines (T-039-testi.md). Italian only for now: the other languages show these too.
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

    static let touch = [
        "Ehi, mi fai il solletico!", "Eccomi!", "Il guscio pesa, ma ci sono affezionata.",
        "Vado piano, ma arrivo sempre.", "Sai che sotto il guscio ho una coda?", "Un passo tuo, un passo mio.",
    ]

    private static func pick(_ key: String, _ all: [String], day: Int, avoiding last: String?) -> SloLine {
        var i = ((day % all.count) + all.count) % all.count
        if all.count > 1, "\(key).\(i)" == last { i = (i + 1) % all.count }
        return SloLine(id: "\(key).\(i)", marked: all[i])
    }

    private static let gift = "Ci siamo! Da qui in poi è tutto regalo."

    static func lines(_ d: SloDay, name: String?, address: Address) -> [String] {
        let next = d.road.next(steps: d.steps)
        let toNext = (next?.steps ?? d.goal) - d.steps
        let left = max(0, d.goal - d.steps)
        let n = red(toNext), g = red(left)
        let min = d.minutes(for: toNext), minLeft = d.minutes(for: left)
        func t(_ s: String) -> String { named(s, name) }
        /// The lines of `SloTexts` with the numbers of the next stop, or of the flag on the last stretch.
        func fill(_ all: [String]) -> [String] {
            let place = next.map { SloTexts.stopWhere[$0.index] } ?? ""
            let values = ["{passi}": steps(toNext), "{minuti}": minutes(min), "{min}": red(min), "{n}": n, "{dove}": place]
            return all.map { line in values.reduce(t(line)) { $0.replacingOccurrences(of: $1.key, with: $1.value) } }
        }
        switch d.situation {
        case .noData:
            return ["Non riesco a vedere i tuoi passi."]
        case .morning: return fill(SloTexts.morning)
        case .towards: return fill(SloTexts.towards)
        case .near: return fill(SloTexts.near)
        case .stopTaken: return [SloTexts.stopTaken[d.justTaken?.index ?? 0]]
        case .lastStretch: return fill(d.road.has(90, steps: d.steps) ? SloTexts.almostDone : SloTexts.lastStretch)
        case .behind: return fill(SloTexts.behind)
        case .eveningNear:
            let calm = "\(missing(left).capitalized) \(g) \(steps(left)): li facciamo con calma?"
            if d.minuteOfDay >= 20 * 60 { return [calm] }           // dinner is over
            return [calm, "Un giretto prima di cena? \(minLeft == 1 ? "Basta" : "Bastano") \(red(minLeft)) \(minutes(minLeft))."]
        case .eveningFar:
            let here = switch address {
            case .feminine: "Oggi siamo arrivate fin qui, e va bene così."
            case .masculine: "Oggi siamo arrivati fin qui, e va bene così."
            case .neutral: "Oggi la strada finisce qui, e va bene così."
            }
            return [here, "Io mi siedo un po'. Se ti va, facciamo ancora due passi."]
        case .night:
            // after midnight the new day has begun: nothing about tomorrow
            if d.minuteOfDay < 12 * 60 { return [d.steps >= d.goal ? gift : SloTexts.newRoad] }
            return ["Io dormo qui. Domani strada nuova.", t("Buonanotte, {nome}. A domani.")]
        case .done:
            let taken = switch address {
            case .feminine: "*Obiettivo raggiunto!* Sei stata brava, {nome}."
            case .masculine: "*Obiettivo raggiunto!* Sei stato bravo, {nome}."
            case .neutral: "*Obiettivo raggiunto!* Che giornata, {nome}."
            }
            return [t(taken), gift]
        case .beyond:
            return ["\(red(d.steps - d.goal)) passi oltre l'obiettivo. Io ti seguo!"]
        case .riskWithJolly:
            return ["Se stasera ci fermiamo qui, un Jolly tiene viva la serie."]
        case .riskWithoutJolly:
            return ["Ancora \(g) \(steps(left)) e la serie arriva a \(red(d.streak + 1)) giorni."]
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
        else if isToday { text = "Oggi siamo a \(red(n ?? 0)). La strada è ancora aperta." }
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
        let title = "Due passi insieme?"
        switch message {
        case let .precise(minutes, _, _, remaining, warning):
            var body = "\(missing(remaining).capitalized) \(ItalianFormat.integer(remaining)) \(steps(remaining)): "
                + "circa \(minutes) \(Self.minutes(minutes)). Io ti aspetto."
            switch warning {
            case let .wouldUseJolly(left)?: body += " Se oggi riposi, ci pensa un Jolly: ne hai \(left + 1)."
            case let .wouldBreak(streak)?:
                body += " Con \(ItalianFormat.integer(remaining)) \(steps(remaining)) la serie di \(days(streak)) continua."
            case nil: break
            }
            return ReminderContent(title: title, body: body)
        case .generic:
            return ReminderContent(title: title, body: "Quanto manca all'obiettivo? Vieni a vedere.")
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
}
