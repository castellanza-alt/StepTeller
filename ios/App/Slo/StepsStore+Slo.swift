import Foundation
import StepTellerCore

/// Slo's day (T-039): what she says and how far she had walked. The choices are the core's (`Road`, `SloVoice`).
extension StepsStore {
    var road: Road { Road(goal: goal) }
    var roadPosition: Double { showsNoDataWarning ? 0 : road.position(steps: steps) }
    /// Something is known about today: before that Slo waits, without words.
    var knowsToday: Bool { lastUpdate != nil || steps > 0 || showsNoDataWarning }

    func sloDay(now: Date = AppClock.now()) -> SloDay {
        let t = Calendar.current.dateComponents([.hour, .minute], from: now)
        let streak = history.streak
        return SloDay(steps: steps, goal: goal, stepsPerMinute: plan.cadence, minuteOfDay: (t.hour ?? 0) * 60 + (t.minute ?? 0),
                      streak: streak.streak, willUseJolly: streak.todayWouldUseJolly, willBreak: streak.todayWouldBreak,
                      hasData: !showsNoDataWarning, stepsBefore: stepsBefore)
    }

    func isSloAsleep(now: Date = AppClock.now()) -> Bool {
        let hour = Calendar.current.component(.hour, from: now)
        return hour >= 22 || hour < 5
    }

    private func dayNumber(_ now: Date) -> Int { Int(Calendar.current.startOfDay(for: now).timeIntervalSinceReferenceDate / 86_400) }

    /// Same phrase, with the numbers of now, while the situation is the same today; otherwise another one.
    func updateSloLine(now: Date = AppClock.now()) {
        if let until = touchLineUntil, Date() < until { return }
        touchLineUntil = nil
        guard knowsToday else { return }
        let today = DayKey.of(now, calendar: .current), day = sloDay(now: now)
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

    /// A tap on Slo: her line stays 6 s, then the one of the situation comes back.
    func touchSlo() {
        let until = Date().addingTimeInterval(6)
        touchLineUntil = until
        sloLine = SloVoice.touched(day: Int.random(in: 0..<600), avoiding: sloLine?.id)
        Task { [weak self] in
            try? await Task.sleep(for: .seconds(6.05))
            guard let self, self.touchLineUntil == until else { return }
            self.touchLineUntil = nil
            self.updateSloLine()
        }
    }

    // MARK: how far she had walked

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
    func openedHome() { stepsBefore = walkedSteps }
}

extension StepsStore {
    /// The question on how to be spoken to has an answer.
    var hasAddress: Bool { defaults.object(forKey: Keys.address) != nil }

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
