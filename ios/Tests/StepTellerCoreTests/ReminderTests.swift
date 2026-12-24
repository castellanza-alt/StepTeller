import XCTest
@testable import StepTellerCore

final class ReminderTests: XCTestCase {
    var cal = Calendar(identifier: .gregorian)
    override func setUp() { cal.timeZone = TimeZone(identifier: "Europe/Rome")! }
    func date(_ d: Int, _ h: Int, _ m: Int = 0) -> Date { cal.date(from: DateComponents(year: 2026, month: 10, day: d, hour: h, minute: m))! }

    private func content(_ plan: Plan, _ streak: StreakState? = nil) -> ReminderContent? { ReminderPlanner.message(for: plan, streak: streak).map { it(SloVoice.reminder($0)) } }

    func testPreciseTextTodayGenericAfter() {
        let plan = Plan(goal: 10_000, steps: 7_200, speed: 8.3)
        let r = ReminderPlanner.schedule(now: date(8, 18), minutesFromMidnight: 20 * 60 + 30, plan: plan, calendar: cal)
        XCTAssertEqual(r.count, 7)
        XCTAssertEqual(r[0].id, "stepteller.reminder.2026-10-08")
        XCTAssertEqual(it(SloVoice.reminder(r[0].message)), ReminderContent(title: "Dai, ti mancano 2.800 passi", body: "Bastano 19 minuti."))
        XCTAssertEqual(r[0].fire.hour, 20); XCTAssertEqual(r[0].fire.minute, 30)
        XCTAssertEqual(r[1].message, .generic)
    }

    func testTodaySkippedWhenGoalDoneOrTimePassed() {
        let done = Plan(goal: 10_000, steps: 10_500, speed: 6)
        XCTAssertEqual(ReminderPlanner.schedule(now: date(8, 18), minutesFromMidnight: 1230, plan: done, calendar: cal).count, 6)
        let open = Plan(goal: 10_000, steps: 100, speed: 6)
        let late = ReminderPlanner.schedule(now: date(8, 21), minutesFromMidnight: 1230, plan: open, calendar: cal)
        XCTAssertEqual(late.count, 6)
        XCTAssertEqual(late[0].id, "stepteller.reminder.2026-10-09")
    }

    func testStreakWarningsInText() {
        let plan = Plan(goal: 10_000, steps: 7_200, speed: 6)
        var st = StreakState(); st.streak = 22; st.jolly = 3; st.todayWouldUseJolly = true
        XCTAssertTrue(content(plan, st)!.body.hasSuffix(" minuti. Se ti fermi qui, un Jolly salva la serie."))
        st.todayWouldUseJolly = false; st.jolly = 0; st.todayWouldBreak = true
        XCTAssertTrue(content(plan, st)!.body.hasSuffix(" minuti. Così la serie di 22 giorni continua."))
        // more than 45 minutes: ten of them, and the streak without a Jolly is not named
        let far = Plan(goal: 10_000, steps: 1_000, speed: 4), ten = SloDay.inTenMinutes(stepsPerMinute: far.cadence)
        XCTAssertGreaterThan(far.minutes, 45)
        let body = "Anche 10 minuti contano: sono \(ItalianFormat.integer(ten)) passi in più."
        XCTAssertEqual(content(far, st), ReminderContent(title: "Dai, ti mancano 9.000 passi", body: body))
        // more steps, same body: only the title tells them apart (`WidgetReminder` compares both)
        let later = content(Plan(goal: 10_000, steps: 3_000, speed: 4), st)
        XCTAssertEqual(later, ReminderContent(title: "Dai, ti mancano 7.000 passi", body: body))
        st.todayWouldBreak = false; st.jolly = 1; st.todayWouldUseJolly = true
        XCTAssertEqual(content(far, st)?.body, body + " Se ti fermi qui, un Jolly salva la serie.")
        XCTAssertEqual(content(Plan(goal: 10_000, steps: 9_999, speed: 4)), ReminderContent(title: "Dai, ti manca 1 passo", body: "Basta 1 minuto."))
        st.todayWouldUseJolly = false; st.todayWouldBreak = true; st.streak = 1
        XCTAssertEqual(content(Plan(goal: 10_000, steps: 9_999, speed: 4), st)?.body, "Basta 1 minuto. Così la serie di 1 giorno continua.")
        XCTAssertTrue(content(plan, st)!.body.hasSuffix(" minuti. Così la serie di 1 giorno continua."))
    }

    /// The core gives case and numbers: the app composes the text in the phone's language.
    func testMessageCarriesNumbers() {
        let plan = Plan(goal: 10_000, steps: 7_200, speed: 8.3)
        var st = StreakState(); st.streak = 22; st.jolly = 3; st.todayWouldUseJolly = true
        XCTAssertEqual(ReminderPlanner.message(for: plan, streak: st),
                       .precise(minutes: 19, speed: 8.3, goal: 10_000, remaining: 2_800, inTenMinutes: 1_500, warning: .wouldUseJolly(jollyLeft: 2)))
        st.todayWouldUseJolly = false; st.jolly = 0; st.todayWouldBreak = true
        XCTAssertEqual(content(plan, st)?.body,
                       "Bastano 19 minuti. Così la serie di 22 giorni continua.")
        XCTAssertNil(ReminderPlanner.message(for: Plan(goal: 10_000, steps: 10_500, speed: 6)))
    }

    func testIdentifierAndNextFire() {
        let r = ReminderPlanner.schedule(now: date(8, 18), minutesFromMidnight: 20 * 60 + 30,
                                         plan: Plan(goal: 10_000, steps: 4_000, speed: 4), calendar: cal)
        XCTAssertEqual(r[0].id, ReminderPlanner.identifier(for: date(8, 18), calendar: cal))
        XCTAssertEqual(r[0].id, "stepteller.reminder.2026-10-08")
        // 18:00 → tonight at 20:30; 21:00 → tomorrow at 20:30
        XCTAssertEqual(ReminderPlanner.nextFire(now: date(8, 18), minutesFromMidnight: 1230, calendar: cal), date(8, 20, 30))
        XCTAssertEqual(ReminderPlanner.nextFire(now: date(8, 21), minutesFromMidnight: 1230, calendar: cal), date(9, 20, 30))
    }

    func testWarningFromStreak() {
        var st = StreakState()
        st.streak = 22; st.jolly = 0; st.todayWouldBreak = true
        XCTAssertEqual(ReminderPlanner.warning(for: st), .wouldBreak(streak: 22))
        let plan = Plan(goal: 10_000, steps: 9_000, speed: 4)
        XCTAssertEqual(ReminderPlanner.message(for: plan, warning: nil),
                       .precise(minutes: plan.minutes, speed: 4, goal: 10_000, remaining: 1_000,
                                inTenMinutes: SloDay.inTenMinutes(stepsPerMinute: plan.cadence), warning: nil))
    }

    // MARK: T-033, count not known

    /// The case of William (5/12): 12.957 steps saved today, the read of this launch failed or found nothing.
    func testKnownStepsNeverFromAFailedRead() {
        XCTAssertEqual(ReminderPlanner.knownSteps(read: nil, savedToday: 12_957), 12_957)
        XCTAssertEqual(ReminderPlanner.knownSteps(read: 0, savedToday: 12_957), 12_957)     // «no data» is not 0 steps
        XCTAssertEqual(ReminderPlanner.knownSteps(read: 12_100, savedToday: 12_957), 12_957)
        XCTAssertEqual(ReminderPlanner.knownSteps(read: 13_000, savedToday: 12_957), 13_000)
        XCTAssertEqual(ReminderPlanner.knownSteps(read: 3_400, savedToday: nil), 3_400)
        XCTAssertNil(ReminderPlanner.knownSteps(read: nil, savedToday: nil))
        XCTAssertNil(ReminderPlanner.knownSteps(read: 0, savedToday: nil))
    }

    /// Known and reached: no reminder tonight (and the pending one goes, nothing kept).
    func testReachedFromTheSavedCountNoReminder() {
        let known = ReminderPlanner.knownSteps(read: nil, savedToday: 12_957)!
        let plan = ReminderPlanner.plan(now: date(8, 20, 5), minutesFromMidnight: 20 * 60 + 30,
                                        today: Plan(goal: 10_000, steps: known, speed: 4), calendar: cal)
        XCTAssertNil(plan.keep)
        XCTAssertFalse(plan.requests.contains { $0.id == "stepteller.reminder.2026-10-08" })
        XCTAssertEqual(plan.requests.count, 6)          // the next days, generic
        XCTAssertTrue(plan.requests.allSatisfy { $0.message == .generic })
    }

    /// Not known: today's notification is neither rewritten nor removed; the following days as always.
    func testUnknownLeavesTodayAsItIs() {
        let plan = ReminderPlanner.plan(now: date(8, 20, 5), minutesFromMidnight: 20 * 60 + 30, today: nil, calendar: cal)
        XCTAssertEqual(plan.keep?.id, "stepteller.reminder.2026-10-08")
        XCTAssertEqual(plan.keep?.fire, DateComponents(year: 2026, month: 10, day: 8, hour: 20, minute: 30))
        XCTAssertFalse(plan.requests.contains { $0.id == plan.keep?.id })
        // time moved to 21:15: the kept one follows; moved to a time already past: it goes
        XCTAssertEqual(ReminderPlanner.plan(now: date(8, 20, 5), minutesFromMidnight: 21 * 60 + 15, today: nil,
                                            calendar: cal).keep?.fire?.hour, 21)
        XCTAssertNil(ReminderPlanner.plan(now: date(8, 20, 5), minutesFromMidnight: 19 * 60, today: nil,
                                          calendar: cal).keep?.fire)
        XCTAssertFalse(plan.requests.contains { if case .precise = $0.message { return true } else { return false } })
        XCTAssertEqual(plan.requests.count, 6)
        // known: as `schedule`, today's precise message with the numbers
        let open = Plan(goal: 10_000, steps: 7_200, speed: 4)
        let known = ReminderPlanner.plan(now: date(8, 20, 5), minutesFromMidnight: 20 * 60 + 30, today: open, calendar: cal)
        XCTAssertNil(known.keep)
        XCTAssertEqual(known.requests, ReminderPlanner.schedule(now: date(8, 20, 5), minutesFromMidnight: 20 * 60 + 30,
                                                                plan: open, calendar: cal))
        XCTAssertEqual(known.requests.first?.message,
                       .precise(minutes: open.minutes, speed: 4, goal: 10_000, remaining: 2_800,
                                inTenMinutes: SloDay.inTenMinutes(stepsPerMinute: open.cadence), warning: nil))
    }
}
