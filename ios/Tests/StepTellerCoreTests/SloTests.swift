import XCTest
@testable import StepTellerCore

final class SloTests: XCTestCase {
    private func day(_ steps: Int, at hour: Int, goal: Int = 10_000, streak: Int = 0, jolly: Bool = false, breaks: Bool = false,
                     data: Bool = true, before: Int? = nil) -> SloDay {
        SloDay(steps: steps, goal: goal, stepsPerMinute: 100, minuteOfDay: hour * 60, streak: streak, willUseJolly: jolly,
               willBreak: breaks, hasData: data, stepsBefore: before)
    }

    func testStops() {
        XCTAssertEqual(Road(goal: 10_000).stops.map(\.steps), [2_500, 5_000, 7_500])
        // always three, also with a short goal (D-064)
        XCTAssertEqual(Road(goal: 3_999).stops.map(\.steps), [1_000, 2_000, 3_000])
        XCTAssertEqual(Road(goal: 3_500).stops.map(\.steps), [875, 1_750, 2_625])
        XCTAssertEqual(Road(goal: 3_500).stops.map(\.fraction), [0.25, 0.5, 0.75])
        XCTAssertTrue(Road(goal: 0).stops.isEmpty)
    }

    func testPosition() {
        let r = Road(goal: 8_000)
        XCTAssertEqual(r.position(steps: 0), 0)
        XCTAssertEqual(r.position(steps: 2_000), 0.25)
        XCTAssertEqual(r.position(steps: 20_000), 1)
        XCTAssertEqual(Road(goal: 0).position(steps: 0), 1)
        XCTAssertEqual(r.next(steps: 2_000)?.index, 1)
        XCTAssertNil(r.next(steps: 6_000))
    }

    /// How much is done, in words: each limit belongs to the next stretch, and agrees with the stops.
    func testWhereNow() {
        let r = Road(goal: 10_000)
        let words: [(Int, String)] = [(0, "Si parte"), (99, "Si parte"), (100, "Ancora all'inizio"), (1_499, "Ancora all'inizio"), (1_500, "Quasi a un quarto"),
            (2_499, "Quasi a un quarto"), (2_500, "Un quarto è fatto"), (4_000, "Quasi a metà"), (5_000, "Metà è fatta"), (6_500, "Quasi a tre quarti"),
            (7_500, "Tre quarti fatti"), (9_000, "Quasi finito"), (9_999, "Quasi finito"), (10_000, "Obiettivo raggiunto"), (30_000, "Obiettivo raggiunto")]
        for (steps, text) in words { XCTAssertEqual(r.whereNow(steps: steps), text, "\(steps)") }
        XCTAssertEqual(Road(goal: 0).whereNow(steps: 0), "Obiettivo raggiunto")
        for goal in [1, 7, 3_333, 9_999] {
            let done = ["Un quarto è fatto", "Metà è fatta", "Tre quarti fatti"]
            for stop in Road(goal: goal).stops where goal > 100 {
                XCTAssertEqual(Road(goal: goal).whereNow(steps: stop.steps), done[stop.index])
                XCTAssertNotEqual(Road(goal: goal).whereNow(steps: stop.steps - 1), done[stop.index])
            }
        }
        XCTAssertNil(r.whereEnded(steps: 1_499))
        XCTAssertEqual([1_500, 2_500, 4_000, 5_000, 6_500, 7_500, 9_000].map { r.whereEnded(steps: $0) },
                       ["quasi un quarto di strada", "più di un quarto di strada", "quasi metà strada", "più di metà strada", "quasi tre quarti di strada",
                        "più di tre quarti di strada", "quasi all'obiettivo"])
    }

    func testSituations() {
        XCTAssertEqual(day(0, at: 8, data: false).situation, .noData)
        XCTAssertEqual(day(50, at: 8).situation, .morning)
        XCTAssertEqual(day(1_500, at: 10).situation, .towards)
        XCTAssertEqual(day(2_100, at: 10).situation, .near)
        XCTAssertEqual(day(2_600, at: 10).situation, .stopTaken)
        XCTAssertEqual(day(3_500, at: 10).situation, .towards)
        XCTAssertEqual(day(3_500, at: 10, before: 2_000).situation, .stopTaken)
        // told at one opening only: at the next one she was already past it
        XCTAssertEqual(day(2_600, at: 10, before: 2_000).situation, .stopTaken)
        XCTAssertEqual(day(2_600, at: 10, before: 2_600).situation, .towards)
        XCTAssertEqual(day(2_600, at: 10, before: 2_500).situation, .towards)
        XCTAssertEqual(day(8_000, at: 15).situation, .lastStretch)
        XCTAssertEqual(day(1_500, at: 16).situation, .behind)
        XCTAssertEqual(day(20, at: 13).situation, .behind)
        XCTAssertEqual(day(8_000, at: 19).situation, .eveningNear)
        XCTAssertEqual(day(3_000, at: 19).situation, .eveningFar)
        XCTAssertEqual(day(3_000, at: 23).situation, .night)
        XCTAssertEqual(day(12_000, at: 3).situation, .night)
        XCTAssertTrue(SloDay.isNight(minuteOfDay: 6 * 60 + 29)); XCTAssertFalse(SloDay.isNight(minuteOfDay: 6 * 60 + 30))
        XCTAssertFalse(SloDay.isNight(minuteOfDay: 22 * 60 - 1)); XCTAssertTrue(SloDay.isNight(minuteOfDay: 22 * 60))
        XCTAssertEqual(day(10_000, at: 15).situation, .done)
        XCTAssertEqual(day(10_600, at: 15).situation, .beyond)
        XCTAssertEqual(day(8_000, at: 21, streak: 5, jolly: true).situation, .riskWithJolly)
        XCTAssertEqual(day(8_000, at: 21, streak: 5, breaks: true).situation, .riskWithoutJolly)
        XCTAssertEqual(day(8_000, at: 19, streak: 5, breaks: true).situation, .eveningNear)
        XCTAssertEqual(day(0, at: 9, goal: 0).situation, .done)
    }

    /// Slo's phrases on the stops only where the red line says the same.
    func testStopWordsFollowTheRedLine() {
        XCTAssertEqual(day(4_990, at: 10, before: 0).situation, .near)
        XCTAssertEqual(day(20, at: 10, goal: 2_000).situation, .towards)
        for goal in [150, 1_000, 2_000, 3_333, 10_000, 30_000] {
            let road = Road(goal: goal), done = ["Un quarto è fatto", "Metà è fatta", "Tre quarti fatti"]
            for steps in stride(from: 0, to: goal, by: max(1, goal / 400)) {
                for hour in [8, 13, 17] {
                    for before in [nil, 0, steps] {
                        let d = day(steps, at: hour, goal: goal, before: before), red = road.whereNow(steps: steps)
                        if let stop = d.justTaken { XCTAssertEqual(red, done[stop.index], "\(steps)/\(goal)") }
                        if before == 0, steps > 0, done.contains(red) { XCTAssertNotNil(d.justTaken, "\(steps)/\(goal)") }
                        for line in SloVoice.lines(d, name: nil, address: .neutral) where line.hasPrefix("Quasi a") {
                            XCTAssertTrue(line.hasPrefix(red), "\(steps)/\(goal): \(line) · \(red)")
                        }
                    }
                }
            }
        }
    }

    func testLines() {
        func line(_ d: SloDay, _ n: Int, name: String? = "Marta", _ a: Address = .feminine) -> String {
            SloVoice.lines(d, name: name, address: a)[n].replacingOccurrences(of: "*", with: "")
        }
        XCTAssertEqual(line(day(0, at: 8), 0), "Buongiorno, Marta! Siamo ancora all'inizio.")
        XCTAssertEqual(line(day(0, at: 8), 0, name: " "), "Buongiorno! Siamo ancora all'inizio.")
        XCTAssertEqual(line(day(3_800, at: 11), 0), "Ancora 1.200 passi e siamo a metà.")
        XCTAssertEqual(line(day(6_000, at: 15), 1), "Si cammina bene, oggi. Circa 15 minuti e siamo a tre quarti.")
        XCTAssertEqual(line(day(7_499, at: 15), 0), "Quasi a tre quarti: ancora 1 passo.")
        XCTAssertEqual(line(day(2_100, at: 15), 1), "Ci siamo quasi: ancora 400 passi.")
        XCTAssertEqual(line(day(8_000, at: 15), 0), "Ultimo tratto: 2.000 passi all'obiettivo.")
        XCTAssertEqual(line(day(8_000, at: 15), 1), "Laggiù c'è il traguardo. Circa 20 minuti.")
        XCTAssertEqual(SloVoice.lines(day(9_000, at: 15), name: nil, address: .neutral), ["Quasi finito! Ancora *1.000* passi."])
        XCTAssertEqual(line(day(1_500, at: 16), 0), "C'è tempo. Cammina ancora 10 minuti e siamo a un quarto.")
        XCTAssertEqual(line(day(1_500, at: 16), 1), "Due passi insieme? Ancora 1.000 e siamo a un quarto.")
        // after midnight the new day has begun: nothing about tomorrow
        XCTAssertEqual(SloVoice.lines(day(0, at: 0), name: nil, address: .neutral), ["Strada nuova, oggi. Quando vuoi, io ci sono."])
        XCTAssertEqual(SloVoice.lines(day(10_000, at: 5), name: nil, address: .neutral), ["Ci siamo! Da qui in poi è tutto regalo."])
        XCTAssertEqual(line(day(3_000, at: 23), 0), "Io dormo qui. Domani strada nuova.")
        XCTAssertEqual(line(day(3_000, at: 23), 1), "Buonanotte, Marta. A domani.")
        XCTAssertNil(SloVoice.refreshed("night.1", day(0, at: 1), name: nil, address: .neutral))
        XCTAssertEqual(line(day(5_000, at: 15), 0), "Siamo a metà! Il più è partire.")
        XCTAssertEqual(line(day(2_550, at: 15), 0), "Un quarto è fatto! Avanti così.")
        XCTAssertEqual(line(day(2_950, at: 15, goal: 3_900), 0), "Tre quarti fatti! Manca l'ultimo tratto.")
        XCTAssertEqual(line(day(10_000, at: 15), 0), "Obiettivo raggiunto! Sei stata brava, Marta.")
        XCTAssertEqual(line(day(10_000, at: 15), 0, .masculine), "Obiettivo raggiunto! Sei stato bravo, Marta.")
        XCTAssertEqual(line(day(10_000, at: 15), 0, name: nil, .neutral), "Obiettivo raggiunto! Che giornata.")
        XCTAssertEqual(line(day(3_000, at: 19), 0, .masculine), "Oggi siamo arrivati fin qui, e va bene così.")
        XCTAssertEqual(line(day(8_000, at: 21, streak: 5, breaks: true), 0), "Ancora 2.000 passi e la serie arriva a 6 giorni.")
        XCTAssertEqual(line(day(9_950, at: 19), 1), "Un giretto prima di cena? Basta 1 minuto.")
        // «before dinner» only until eight, also for a line chosen earlier
        XCTAssertEqual(line(day(8_000, at: 20), 0), "Mancano 2.000 passi: li facciamo con calma?")
        for hour in [20, 21] {
            XCTAssertFalse(SloVoice.lines(day(8_000, at: hour), name: nil, address: .neutral).contains { $0.contains("cena") })
            XCTAssertNil(SloVoice.refreshed("eveningNear.1", day(8_000, at: hour), name: nil, address: .neutral))
        }
        XCTAssertEqual(SloVoice.ready(name: "Marta", address: .feminine), "Pronta, *Marta*?\nSi parte!")
        XCTAssertEqual(SloVoice.ready(name: nil, address: .neutral), "Si parte!")
    }

    /// Never the same twice in a row, never «zero steps», no placeholder left, no broken red marks.
    func testEveryLineIsClean() {
        var last: String?
        for d in 0..<40 {
            for hour in [6, 9, 13, 16, 19, 21, 23] {
                for steps in [0, 90, 2_200, 2_550, 4_000, 7_600, 8_400, 9_990, 10_000, 12_000] {
                    for name in [nil, "Marta"] {
                        let line = SloVoice.home(day(steps, at: hour), name: name, address: .neutral, day: d, avoiding: last)
                        if SloVoice.lines(day(steps, at: hour), name: nil, address: .neutral).count > 1 { XCTAssertNotEqual(line.id, last) }
                        XCTAssertFalse(line.marked.contains("{"))
                        XCTAssertFalse(line.plain.contains(" 0 "), line.plain)
                        XCTAssertEqual(line.marked.filter { $0 == "*" }.count % 2, 0)
                        XCTAssertEqual(SloVoice.refreshed(line.id, day(steps, at: hour), name: name, address: .neutral), line)
                        last = line.id
                    }
                }
            }
        }
    }

    func testHistoryAndNotifications() {
        XCTAssertEqual(SloVoice.historyDay(name: "Oggi", steps: 11_000, goal: 10_500, status: .reached, isToday: true).plain,
                       "Oggi obiettivo raggiunto: 11.000 passi.")
        XCTAssertEqual(SloVoice.historyDay(name: "Oggi", steps: 7_200, goal: 10_500, status: .inProgress, isToday: true).plain,
                       "Oggi siamo a 7.200. La strada è ancora aperta.")
        XCTAssertEqual(SloVoice.historyDay(name: "Sabato", steps: 8_120, goal: 10_000, status: .missed, isToday: false).plain,
                       "Sabato: 8.120 passi, più di tre quarti di strada.")
        XCTAssertEqual(SloVoice.historyDay(name: "Sabato", steps: 900, goal: 10_000, status: .missed, isToday: false).plain,
                       "Sabato: 900 passi.")
        XCTAssertEqual(SloVoice.historyDay(name: "Lunedì", steps: nil, goal: 10_000, status: .saved, isToday: false).plain,
                       "Lunedì: ci ha pensato un Jolly.")
        XCTAssertEqual(SloVoice.historyDay(name: "Lunedì", steps: nil, goal: 10_000, status: nil, isToday: false).plain,
                       "Lunedì: di quel giorno non so niente.")
        XCTAssertEqual(SloVoice.event(StreakEvent(kind: .jollyUsed, day: "2026-12-21", streak: 22, jolly: 2), steps: 0).body,
                       "La serie di 22 giorni è salva. Te ne restano 2.")
        XCTAssertEqual(SloVoice.cleanName("  Ma*rta\n "), "Marta")
        XCTAssertEqual(SloVoice.cleanName("Massimiliano Bartolomeo Pierfrancesco"), "Massimiliano Bartolomeo")
    }

    func testJollyUsedSaysTheTrueDay() {
        var cal = Calendar(identifier: .gregorian)
        cal.timeZone = TimeZone(identifier: "Europe/Rome")!
        let now = cal.date(from: DateComponents(year: 2026, month: 12, day: 23, hour: 14))!
        func say(_ day: String) -> String { SloVoice.jollyUsed(day: day, streak: 22, now: now, calendar: cal) }
        XCTAssertEqual(say("2026-12-22"), "Ieri l'obiettivo era lontano, ma la serie di *22 giorni* è salva.")
        XCTAssertEqual(say("2026-12-20"), "Domenica l'obiettivo era lontano, ma la serie di *22 giorni* è salva.")
        XCTAssertEqual(say("2026-12-13"), "Domenica 13 dicembre l'obiettivo era lontano, ma la serie di *22 giorni* è salva.")
    }

    func testLight() {
        func light(_ t: SloTheme, _ h: Int, _ m: Int = 0, dark: Bool = false) -> SloLight { .of(t, minuteOfDay: h * 60 + m, phoneIsDark: dark) }
        XCTAssertEqual([light(.system, 6, 29), light(.system, 6, 30), light(.system, 17, 59)], [.night, .day, .day])
        XCTAssertEqual([light(.system, 18), light(.system, 20, 29), light(.system, 20, 30)], [.evening, .evening, .night])
        XCTAssertEqual([light(.system, 12, dark: true), light(.day, 12, dark: true), light(.clock, 12, dark: true)], [.night, .day, .day])
        XCTAssertEqual([light(.clock, 6, 59), light(.clock, 7), light(.clock, 18), light(.clock, 18, 59), light(.clock, 19)],
                       [.night, .day, .evening, .evening, .night])
        XCTAssertEqual([light(.day, 19), light(.day, 23), light(.night, 12)], [.day, .day, .night])
    }
}

/// Slo's bed time and what is left of 1.3's notifications (T-040).
final class OldVoiceTests: XCTestCase {
    private var calendar: Calendar { var c = Calendar(identifier: .gregorian); c.timeZone = TimeZone(identifier: "Europe/Rome")!; return c }
    private func date(_ day: Int, _ hour: Int = 9) -> Date { calendar.date(from: DateComponents(year: 2026, month: 12, day: day, hour: hour))! }

    func testSheIsUpAfterMidnight() {
        for m in [0, 10, 3 * 60, 6 * 60 + 29, 12 * 60, 21 * 60 + 59] { XCTAssertFalse(SloDay.sleeps(minuteOfDay: m, done: false), "\(m)") }
        XCTAssertFalse(SloDay.sleeps(minuteOfDay: 10, done: true))
        XCTAssertTrue(SloDay.sleeps(minuteOfDay: 22 * 60, done: false))
        XCTAssertTrue(SloDay.sleeps(minuteOfDay: 23 * 60 + 59, done: true))
        XCTAssertFalse(SloDay.sleeps(minuteOfDay: 20 * 60 + 29, done: true))
        XCTAssertTrue(SloDay.sleeps(minuteOfDay: 20 * 60 + 30, done: true))
    }

    func testAsleepOnlyNightWords() {
        for steps in [0, 2_600, 5_100, 9_800, 10_000, 10_300, 12_500, 25_000] {
            for m in stride(from: 12 * 60, to: 24 * 60, by: 5) {
                let d = SloDay(steps: steps, goal: 10_000, stepsPerMinute: 100, minuteOfDay: m, streak: 22, willUseJolly: steps < 10_000, stepsBefore: 0)
                let asleep = SloDay.sleeps(minuteOfDay: m, done: steps >= 10_000)
                XCTAssertEqual(d.situation == .night, asleep, "\(steps) \(m)")
                for i in 0..<4 where asleep {
                    let line = SloVoice.home(d, name: "Marta", address: .neutral, day: i).plain
                    XCTAssertTrue(["Io dormo qui. Domani strada nuova.", "Buonanotte, Marta. A domani."].contains(line), line)
                }
            }
        }
    }

    func testStreakBeforeToday() {
        let start = calendar.startOfDay(for: date(20)), days = [20, 21, 22].map { calendar.startOfDay(for: date($0)) }
        func streak(today: Int) -> StreakState {
            var steps = Dictionary(uniqueKeysWithValues: days.map { ($0, 9_000) })
            steps[calendar.startOfDay(for: date(23))] = today
            return StreakEngine.compute(start: start, steps: steps, goals: GoalHistory(initialGoal: 8_500), now: date(23, 18), calendar: calendar)
        }
        let today = calendar.startOfDay(for: date(23)), tomorrow = calendar.startOfDay(for: date(24))
        XCTAssertEqual([false, true].map { streak(today: 4_000).shownStreak(arrived: $0, today: today) }, [3, 3])
        XCTAssertEqual([false, true].map { streak(today: 8_500).shownStreak(arrived: $0, today: today) }, [3, 4])
        // the morning after, before Health is read again: yesterday counts
        XCTAssertEqual(streak(today: 8_500).shownStreak(arrived: false, today: tomorrow), 4)
    }

    /// The Jolly of the 15th day comes with the flag, like the streak.
    func testJollyBeforeTheFlag() {
        let today = calendar.startOfDay(for: date(23)), tomorrow = calendar.startOfDay(for: date(24))
        func state(days n: Int, today steps: Int) -> StreakState {
            var all = Dictionary(uniqueKeysWithValues: (1..<n).map { (calendar.startOfDay(for: date(23 - $0)), 9_000) })
            all[today] = steps
            return StreakEngine.compute(start: calendar.startOfDay(for: date(24 - n)), steps: all, goals: GoalHistory(initialGoal: 8_500), now: date(23, 18), calendar: calendar)
        }
        XCTAssertEqual([false, true].map { state(days: 15, today: 9_000).shownJolly(arrived: $0, today: today) }, [3, 4])
        XCTAssertEqual([false, true].map { state(days: 15, today: 4_000).shownJolly(arrived: $0, today: today) }, [3, 3])
        XCTAssertEqual([false, true].map { state(days: 14, today: 9_000).shownJolly(arrived: $0, today: today) }, [3, 3])
        // earned yesterday
        XCTAssertEqual([false, true].map { state(days: 16, today: 9_000).shownJolly(arrived: $0, today: today) }, [4, 4])
        XCTAssertEqual(state(days: 15, today: 9_000).shownJolly(arrived: false, today: tomorrow), 4)
    }

    func testActions() {
        let roast = "stepteller.roast.2026-12-23.1742", reminder = "stepteller.reminder.2026-12-24", event = "stepteller.event.used.2026-12-22"
        for delivered in [false, true] {
            XCTAssertEqual(OldVoicePlan.action(id: roast, marked: false, delivered: delivered), .remove)
            XCTAssertEqual(OldVoicePlan.action(id: reminder, marked: true, delivered: delivered), .keep)
            XCTAssertEqual(OldVoicePlan.action(id: event, marked: true, delivered: delivered), .keep)
            XCTAssertEqual(OldVoicePlan.action(id: "something.else", marked: false, delivered: delivered), .keep)
        }
        XCTAssertEqual(OldVoicePlan.action(id: reminder, marked: false, delivered: false), .rewrite)
        XCTAssertEqual(OldVoicePlan.action(id: event, marked: false, delivered: false), .rewrite)
        XCTAssertEqual(OldVoicePlan.action(id: reminder, marked: false, delivered: true), .remove)
        // switched off in Settings: not written again; each switch counts for its own only
        XCTAssertEqual(OldVoicePlan.action(id: reminder, marked: false, delivered: false, reminders: false), .remove)
        XCTAssertEqual(OldVoicePlan.action(id: event, marked: false, delivered: false, events: false), .remove)
        XCTAssertEqual(OldVoicePlan.action(id: event, marked: false, delivered: false, reminders: false), .rewrite)
    }

    /// Whatever level, frequency and seed 1.3 had, its identifiers are among those removed without asking.
    func testEveryRoastIsNamed() {
        let ids = Set(OldVoicePlan.roastIDs(now: date(23), calendar: calendar))
        XCTAssertEqual(ids.count, 3 * 601)
        for level in [NastyLevel.piccante, .nasty] {
            for frequency in RoastFrequency.allCases {
                for salt in 0..<200 {
                    for minute in RoastPlan.minutes(level: level, frequency: frequency, seed: RoastPlan.seed(day: "2026-12-23", salt: UInt64(salt))) {
                        XCTAssertTrue(ids.contains(RoastPlan.identifier(day: "2026-12-23", minute: minute)))
                    }
                }
            }
        }
        XCTAssertTrue(ids.contains("stepteller.roast.2026-12-23.1000"))
        XCTAssertTrue(ids.contains("stepteller.roast.2026-12-22.2000"))
        XCTAssertFalse(ids.contains { !$0.hasPrefix(RoastPlan.notificationPrefix) })
    }

    /// Not over while a reminder written by 1.3 (today and six days more) may still be waiting.
    func testOverOnlyWhenNothingCanBeLeft() {
        for day in 16...23 { XCTAssertFalse(OldVoicePlan.isOver(since: "2026-12-16", now: date(day, 23), calendar: calendar), "\(day)") }
        XCTAssertTrue(OldVoicePlan.isOver(since: "2026-12-16", now: date(24, 0), calendar: calendar))
        XCTAssertFalse(OldVoicePlan.isOver(since: "2026-12-30", now: date(24), calendar: calendar))      // clock set back
    }
}
