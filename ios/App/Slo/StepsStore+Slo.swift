import Foundation
import StepTellerCore

/// Slo's day (T-039): what she says and how far she had walked. The choices are the core's (`Road`, `SloVoice`).
extension StepsStore {
    var road: Road { Road(goal: goal) }
    var roadPosition: Double { lacksData ? 0 : road.position(steps: steps) }
    /// Health answers «nothing» both without permission and before the first steps of the day: with steps in the last
    /// week it is only early.
    /// And with a count known today, Health is only slow to open after the phone was unlocked.
    var lacksData: Bool { showsNoDataWarning && history.refreshedAt != nil && !walkedThisWeek && (knownStepsToday() ?? 0) == 0 }
    private var walkedThisWeek: Bool {
        let calendar = Calendar.current, today = calendar.startOfDay(for: Date())
        return (1...7).contains { back in
            calendar.date(byAdding: .day, value: -back, to: today).flatMap { history.stats.byDay[$0]?.steps } ?? 0 > 0
        }
    }
    /// Something is known about today: before that Slo waits, without words.
    var knowsToday: Bool { steps > 0 || (lastUpdate != nil && (!showsNoDataWarning || history.refreshedAt != nil)) }

    /// The streak on screen is the saved one or a counted one.
    var knowsStreak: Bool { !lacksData && (history.showsCachedStreak || history.refreshedAt != nil) }

    /// The longest streak and the way to the next Jolly come only from a count of the days: the saved streak does not have them.
    var knowsDays: Bool { knowsStreak && history.counted }

    /// Today hour by hour, for the Home. An empty answer with steps already counted, or without the permission, is not «no steps».
    func dayHours(now: Date = AppClock.now()) -> DayHours {
        let known = knowsToday && !lacksData && (steps == 0 || hours?.isEmpty == false)
        return DayHours(known ? hours : nil, now: now, calendar: .current)
    }
    /// The hour has changed since they were read.
    func hoursAreOld(now: Date = AppClock.now()) -> Bool {
        hours.map { !Calendar.current.isDate($0.at, equalTo: now, toGranularity: .hour) } ?? true
    }

    func sloDay(now: Date = AppClock.now()) -> SloDay {
        let t = Calendar.current.dateComponents([.hour, .minute], from: now)
        let streak = history.streak
        let minute = (t.hour ?? 0) * 60 + (t.minute ?? 0)
        return SloDay(steps: steps, goal: goal, stepsPerMinute: plan.cadence, minuteOfDay: minute,
                      streak: streak.streak, willUseJolly: streak.todayWouldUseJolly, willBreak: streak.todayWouldBreak,
                      hasData: !lacksData, stepsBefore: stepsBefore,
                      standing: usual?.usual.standing(steps: steps, at: now, calendar: .current), staysUp: newYearNight(now) != nil || Bedtime.staysUp(now, calendar: .current))
    }

    /// With made-up steps (Debug) the usual is made up too, and never saved.
    private var usualIsMadeUp: Bool {
        #if DEBUG
        defaults.object(forKey: "stepteller.debugSteps") != nil
        #else
        false
        #endif
    }
    func savedUsual() -> UsualFile? {
        #if DEBUG
        if usualIsMadeUp {
            // as if counted yesterday
            let now = AppClock.now(), calendar = Calendar.current
            return DebugHistoryProvider.usual.map { UsualFile(day: "", usual: Usual(hourly: $0.hourly(now: now, calendar: calendar), now: now, calendar: calendar)) }
        }
        #endif
        return UsualFile.load()
    }

    /// Once a day, at the first opening. No answer from Health: the last count stays, and the next opening asks again.
    func refreshUsual(now: Date = AppClock.now()) async {
        let today = DayKey.of(now, calendar: .current)
        guard usual?.day != today, let new = await history.readUsual(now: now) else { return }
        usual = UsualFile(day: today, usual: new)
        if !usualIsMadeUp { usual?.save() }
        if sloLine != nil { updateSloLine() }
    }

    private func dayNumber(_ now: Date) -> Int { Int(Calendar.current.startOfDay(for: now).timeIntervalSinceReferenceDate / 86_400) }

    /// Same phrase, with the numbers of now, while the situation is the same today; otherwise another one.
    func updateSloLine(now: Date = AppClock.now()) {
        if let until = touchLineUntil, Date() < until { return }
        touchLineUntil = nil
        guard knowsToday else { return }
        if history.refreshedAt != nil, defaults.bool(forKey: Keys.lacking) != lacksData { defaults.set(lacksData, forKey: Keys.lacking) }
        if naps(now), isSloAsleep(now: now) {
            let line = SloVoice.asleep(name: userName)
            if sloLine != line { sloLine = line }
            return
        }
        let day = sloDay(now: now)
        if let line = news(now: now) ?? newYearNight(now).flatMap({ SloVoice.greets(day) ? SloVoice.greeting($0) : nil }) {
            if sloLine != line { sloLine = line }
            return
        }
        let today = DayKey.of(now, calendar: .current)
        let saved = (defaults.string(forKey: Keys.line) ?? "").split(separator: "|").map(String.init)
        let last = saved.count == 2 ? saved[1] : nil
        if saved.first == today, let last, let same = SloVoice.refreshed(last, day, name: userName, address: address) {
            if sloLine != same { sloLine = same }
            return
        }
        let line = SloVoice.home(day, name: userName, address: address, day: dayNumber(now), avoiding: last)
        defaults.set(today + "|" + line.id, forKey: Keys.line)
        sloLine = line
    }

    /// A tap on Slo: her line stays 6 s, then the one of the situation comes back. Asleep she keeps to her night words.
    func touchSlo() {
        guard !isSloAsleep() else { return }
        // nor what she is about to say by herself
        let due = news(now: AppClock.now())
        sloLine = SloVoice.touched(day: Int.random(in: 0..<600), feast: feast(), avoiding: due ?? sloLine)
        keepLine(6)
    }

    /// The line of now stays that long, whatever happens meanwhile.
    private func keepLine(_ seconds: Double) {
        let until = Date().addingTimeInterval(seconds)
        touchLineUntil = until
        Task { [weak self] in
            try? await Task.sleep(for: .seconds(seconds + 0.05))
            guard let self, self.touchLineUntil == until else { return }
            self.touchLineUntil = nil
            self.updateSloLine()
        }
    }

    // MARK: feasts (T-078)

    func feast(now: Date = AppClock.now()) -> Feast? {
        coming.feast(now, language: L10n.language, calendar: .current) ?? Feast.on(now, language: L10n.language, calendar: .current)
    }

    /// Something else in «Anteprima»: seen at once, and Slo says her phrase as soon as she is in sight.
    func changeComing(_ change: (inout Coming) -> Void) {
        change(&coming)
        touchLineUntil = nil
        greeted = nil
        newsTurn += 1
        updateSloLine()
    }

    /// What she still has to say by herself: the greeting of the new year at each opening, the year she has gone through, the feast of today. Not in
    /// her sleep, nor while she is asking for the steps: it waits for her.
    private func news(now: Date) -> SloLine? {
        guard !lacksData, !isSloAsleep(now: now) else { return nil }
        if let night = newYearNight(now), greeted != night { return SloVoice.greeting(night) }
        if let new = recapDays(now), offers(new, now), recap(now: now) != nil { return SloVoice.offer(new) }
        return feastSayings.due(now, language: L10n.language, calendar: .current).map(SloVoice.feast)
    }
    private var feastSayings: FeastSayings { FeastSayings(coming: coming, memory: Feast.Memory(defaults.string(forKey: Keys.feast))) }

    /// It has been on screen long enough to be read: said, it stays a little longer and then the next ones, or the usual, come.
    func toldNews(now: Date = AppClock.now()) {
        guard let line = sloLine, line.isNews else { return }
        if let words = line.feastWords {
            var sayings = feastSayings
            sayings.told(words, now, language: L10n.language, calendar: .current)
            defaults.set(sayings.memory.saved, forKey: Keys.feast)
            coming = sayings.coming
        } else if line.id == SloVoice.offerId {
            var memory = NewYear.Memory(defaults.string(forKey: Keys.recap))
            memory.told(NewYear.recap(now, calendar: .current), now, calendar: .current)
            defaults.set(memory.saved, forKey: Keys.recap)
            if comingNewYear(now) != nil { coming.said(now, calendar: .current) }
        } else {
            greeted = newYearNight(now)
            keepLine(11)        // for the whole show
            return
        }
        // a question waits for its answer
        keepLine(line.id == SloVoice.offerId ? 10 : 5)
    }

    // MARK: the new year (T-086)

    private func comingNewYear(_ now: Date) -> NewYear? { coming.newYear(now, language: L10n.language, calendar: .current) }
    /// The sky is lit: that night, or at any hour in «Anteprima».
    func newYearNight(_ now: Date = AppClock.now()) -> NewYear? { NewYear.night(now, calendar: .current) ?? comingNewYear(now) }
    private func recapDays(_ now: Date) -> NewYear? { NewYear.recap(now, calendar: .current) ?? comingNewYear(now) }

    /// The year just walked, on the days in which it can be read; nil also before Health has answered, and with too few days.
    func recap(now: Date = AppClock.now()) -> YearRecap? {
        guard let new = recapDays(now), !lacksData else { return nil }
        // the Home asks for it at every body
        let from = "\(new.ending) \(goal) \(history.stats.now.timeIntervalSinceReferenceDate)"
        if let counted, counted.from == from { return counted.recap }
        let recap = YearRecap(history.stats, year: new.ending, goal: goal)
        counted = (from, recap)
        return recap
    }
    /// Of the plate in the Home; nil: there is no year to read.
    var recapPlate: Phrase? { recap().map { NewYear(ending: $0.year, begun: true).title } }
    private func offers(_ new: NewYear, _ now: Date) -> Bool {
        if comingNewYear(now) != nil, coming.isDue(now, calendar: .current) { return true }
        return NewYear.recap(now, calendar: .current) != nil && NewYear.Memory(defaults.string(forKey: Keys.recap)).offers(new, now, calendar: .current)
    }

    // MARK: how far she had walked

    /// She has not walked today yet: what is on screen, if anything, is yesterday's.
    var isNewRoad: Bool { (defaults.string(forKey: Keys.walked) ?? "").split(separator: ":").first.map(String.init) != DayKey.of(Date(), calendar: .current) }

    /// Steps where Slo was left today (0 on a new day).
    var walkedSteps: Int {
        get {
            let parts = (defaults.string(forKey: Keys.walked) ?? "").split(separator: ":")
            guard parts.count == 2, parts[0] == DayKey.of(Date(), calendar: .current), let n = Int(parts[1]) else { return 0 }
            return n
        }
        set {
            defaults.set(DayKey.of(Date(), calendar: .current) + ":\(newValue)", forKey: Keys.walked)
        }
    }

    /// The Home comes on screen: what she had walked at the last opening is «before».
    func openedHome(keepingStop: Bool = false) {
        dropYesterday()
        if !keepingStop || stepsBefore == nil { stepsBefore = walkedSteps }
    }
}

extension StepsStore {
    /// The question on how to be spoken to has an answer.
    var hasAddress: Bool { defaults.object(forKey: Keys.address) != nil }

    /// A goal was already chosen, here or in iCloud.
    var hasGoal: Bool { defaults.object(forKey: Keys.goal) != nil }

    /// Daily average of the last 30 days, for the first launch; nil without data.
    func usualSteps() async -> Int? {
        #if DEBUG
        // `-stepteller.debugAverage 6200` (0 = no data): first launch in the simulator, where Health is empty.
        if defaults.object(forKey: "stepteller.debugAverage") != nil {
            let n = defaults.integer(forKey: "stepteller.debugAverage")
            return n > 0 ? n : nil
        }
        #endif
        await history.refresh()
        let calendar = Calendar.current, today = calendar.startOfDay(for: Date())
        guard let from = calendar.date(byAdding: .day, value: -30, to: today),
              let to = calendar.date(byAdding: .day, value: -1, to: today) else { return nil }
        let average = history.stats.dailyAverage(from: from, to: to).steps
        return average > 0 ? Int((Double(average) / 100).rounded()) * 100 : nil
    }
}
