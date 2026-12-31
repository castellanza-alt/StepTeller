#if DEBUG
import Foundation
import StepTellerCore

/// Fake provider, **Debug builds only** (simulator screenshots: the simulator has no Health data).
/// Enabled by the launch argument `-stepteller.debugSteps 7200`. Absent from shipped (Release) builds.
final class DebugStepsProvider: StepsProvider, @unchecked Sendable {
    private let start: Int?
    /// `-stepteller.debugLater 20:2500`: twenty seconds after the launch the steps are so many (T-085).
    private let later: (after: Double, steps: Int)? = {
        let parts = (UserDefaults.standard.string(forKey: "stepteller.debugLater") ?? "").split(separator: ":").compactMap { Double($0) }
        return parts.count == 2 ? (parts[0], Int(parts[1])) : nil
    }()
    private let launch = Date()
    private var value: Int? { later.flatMap { Date().timeIntervalSince(launch) >= $0.after ? $0.steps : nil } ?? start }
    init(value: Int?) { start = value }
    var isAvailable: Bool { true }
    func requestAccess() async {}
    func steps(from startOfDay: Date, to now: Date) async -> Int? { value }
    func observe(_ onChange: @escaping @Sendable () async -> Void) async {
        guard let later else { return }
        Task { try? await Task.sleep(for: .seconds(later.after)); await onChange() }
    }
    func stopObserving() async {}
}

/// Fake history for the screenshots (Debug only): the last 24 days as in the mockups
/// (streak 22 with 1 Jolly spent), before that about 2 years of plausible data.
final class DebugHistoryProvider: HistoryProvider, @unchecked Sendable {
    let todaySteps: Int
    init(todaySteps: Int) { self.todaySteps = todaySteps }

    func dailyRecords(until now: Date) async -> [DayRecord] {
        if todaySteps < 0 { return [] }          // Health without data
        let cal = Calendar.current
        let today = cal.startOfDay(for: now)
        var out: [DayRecord] = []
        var seed: UInt64 = 42
        func rnd() -> Double {
            seed = seed &* 6364136223846793005 &+ 1442695040888963407
            return Double((seed >> 33) % 10_000) / 10_000
        }
        // `-stepteller.debugMissedDay 1`: the Jolly is spent yesterday (pop-up «Jolly used»); `15`: reaching
        // today's goal earns one (pop-up «Jolly earned»). Default 8, as in the screenshots.
        let d = UserDefaults.standard
        let missedDay = d.object(forKey: "stepteller.debugMissedDay") != nil ? d.integer(forKey: "stepteller.debugMissedDay") : 8
        for back in stride(from: 700, through: 0, by: -1) {
            guard let day = cal.date(byAdding: .day, value: -back, to: today) else { continue }
            var steps: Int
            if back == 0 { steps = todaySteps }
            else if back == missedDay { steps = 7_900 }               // the day saved by the Jolly
            else if back < 24 { steps = 10_300 + Int(rnd() * 2_400) } // recent streak
            else { steps = rnd() < 0.82 ? 10_000 + Int(rnd() * 3_500) : 4_000 + Int(rnd() * 5_500) }
            // 0.78 m per step: plausible km for the fake history
            out.append(DayRecord(day: day, steps: steps, km: Double(steps) * 0.00078))
        }
        return out
    }

    /// `-stepteller.debugSolito sera|pranzo|ufficio|irregolare`: a made-up usual; anything else («nessuno»), or without it: not known.
    func hourlySteps(from start: Date, to end: Date) async -> [Date: Double]? {
        if Calendar.current.isDate(start, inSameDayAs: end), start != end { return await today(from: start, to: end) }
        return Self.usual?.hourly(now: end, calendar: .current) ?? [:]
    }

    /// Today's hours (T-068). `-stepteller.debugOre 7:320,8:1180`: these; «niente»: Health does not answer; without it, today's steps spread
    /// over the hours gone by as in the approved drawing. `-stepteller.debugOreAttesa 4`: they come after so many seconds.
    private func today(from start: Date, to end: Date) async -> [Date: Double]? {
        let d = UserDefaults.standard, asked = d.string(forKey: "stepteller.debugOre"), calendar = Calendar.current
        let wait = d.double(forKey: "stepteller.debugOreAttesa")
        if wait > 0 { try? await Task.sleep(for: .seconds(wait)) }
        if asked == "niente" { return nil }
        var hours: [Int: Double] = [:]
        if let asked {
            for pair in asked.split(separator: ",") {
                let n = pair.split(separator: ":").compactMap { Double($0) }
                if n.count == 2 { hours[Int(n[0])] = n[1] }
            }
        } else {
            let drawn: [Int: Double] = [7: 320, 8: 1_180, 9: 240, 10: 180, 11: 260, 12: 410, 13: 1_460, 14: 220, 15: 190, 16: 380, 17: 1_400, 18: 460, 19: 380, 20: 90, 21: 130]
            let now = calendar.component(.hour, from: end), today = Double(todaySteps)
            let gone: [Int: Double] = drawn.filter { $0.key <= now }, all: Double = gone.values.reduce(0, +)
            if all > 0 { for (hour, n) in gone { hours[hour] = n / all * today } } else { hours = [now: today] }
        }
        var out: [Date: Double] = [:]
        for (hour, n) in hours where n > 0 {
            if let at = calendar.date(bySettingHour: hour, minute: 0, second: 0, of: start) { out[at] = n }
        }
        return out
    }
    static var usual: UsualSample? { UserDefaults.standard.string(forKey: "stepteller.debugSolito").flatMap(UsualSample.init(rawValue:)) }
}
#endif
