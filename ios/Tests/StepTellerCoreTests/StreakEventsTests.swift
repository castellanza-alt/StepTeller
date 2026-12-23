import XCTest
@testable import StepTellerCore

/// Notifications and pop-ups of goal and Jollies (D-038): every event told once, never lost, never repeated.
final class StreakEventsTests: XCTestCase {
    var cal = Calendar(identifier: .gregorian)
    override func setUp() { cal.timeZone = TimeZone(identifier: "Europe/Rome")! }
    func day(_ d: Int) -> Date { cal.date(from: DateComponents(year: 2026, month: 11, day: d))! }
    func at(_ d: Int, _ hour: Int, _ minute: Int = 0) -> Date {
        cal.date(from: DateComponents(year: 2026, month: 11, day: d, hour: hour, minute: minute))!
    }
    let goals = GoalHistory(initialGoal: 10_000)

    /// Days from `start` with the given steps; `now` decides «today».
    func state(_ list: [Int], start: Int = 1, now: Date, calendar: Calendar? = nil, initialJolly: Int = 3) -> StreakState {
        let c = calendar ?? cal
        var steps: [Date: Int] = [:]
        let first = c.date(from: DateComponents(year: 2026, month: 11, day: start))!
        for (i, v) in list.enumerated() { steps[c.date(byAdding: .day, value: i, to: first)!] = v }
        return StreakEngine.compute(start: first, initialJolly: initialJolly, steps: steps, goals: goals, now: now, calendar: c)
    }

    func ids(_ events: [StreakEvent]) -> [String] { events.map(\.id) }

    // MARK: events

    func testGoalReachedToday() {
        let s = state([10_000, 10_000, 12_000], now: at(3, 18))
        XCTAssertEqual(ids(StreakEvents.events(in: s, now: at(3, 18), calendar: cal)), ["goal.2026-11-03"])
    }

    func testTodayInProgressHasNoGoalEvent() {
        let s = state([10_000, 10_000, 3_000], now: at(3, 18))
        XCTAssertTrue(StreakEvents.events(in: s, now: at(3, 18), calendar: cal).isEmpty)
    }

    func testJollyEarnedOnThe15thDay() {
        let s = state(Array(repeating: 10_000, count: 15), now: at(15, 19))
        let e = StreakEvents.events(in: s, now: at(15, 19), calendar: cal)
        XCTAssertEqual(ids(e), ["earned.2026-11-15", "goal.2026-11-15"])
        XCTAssertEqual(e.first?.jolly, 4)
        XCTAssertEqual(e.first?.streak, 15)
    }

    /// Earned yesterday on the 15th day, seen today with the goal already reached: the card says 15, not 16.
    func testEarnedJollyTellsTheStreakOfItsOwnDay() {
        let s = state(Array(repeating: 10_000, count: 16), now: at(16, 19))
        let e = StreakEvents.events(in: s, now: at(16, 19), calendar: cal)
        XCTAssertEqual(ids(e), ["earned.2026-11-15", "goal.2026-11-16"])
        XCTAssertEqual(e.map(\.streak), [15, 16])
    }

    /// The same if the streak broke in the meantime.
    func testEarnedJollyAfterABrokenStreak() {
        let s = state(Array(repeating: 10_000, count: 15) + [0, 0, 500], now: at(18, 19), initialJolly: 0)
        XCTAssertEqual(s.streak, 0)
        XCTAssertEqual(StreakEvents.events(in: s, now: at(18, 19), calendar: cal).first { $0.kind == .jollyEarned }?.streak, 15)
    }

    func testWouldEarnJollyFlagBeforeThe15thDay() {
        XCTAssertTrue(state(Array(repeating: 10_000, count: 14) + [500], now: at(15, 12)).todayWouldEarnJolly)
        XCTAssertFalse(state(Array(repeating: 10_000, count: 13) + [500], now: at(14, 12)).todayWouldEarnJolly)
    }

    func testJollyUsedIsYesterdayMorningAfter() {
        let s = state([10_000, 10_000, 2_000, 800], now: at(4, 9))
        let e = StreakEvents.events(in: s, now: at(4, 9), calendar: cal)
        XCTAssertEqual(ids(e), ["used.2026-11-03"])
        XCTAssertEqual(e.first?.jolly, 2)
    }

    /// Spent yesterday, seen today with the goal already reached: the days saved are those of yesterday.
    func testUsedJollyTellsTheStreakItSaved() {
        let s = state([10_000, 10_000, 2_000, 10_000], now: at(4, 19))
        let e = StreakEvents.events(in: s, now: at(4, 19), calendar: cal)
        XCTAssertEqual(ids(e), ["used.2026-11-03", "goal.2026-11-04"])
        XCTAssertEqual(e.map(\.streak), [2, 3])
    }

    /// One Jolly, two missed days: the streak is lost all the same, nobody says a Jolly took care of it.
    func testUsedJollyThatDidNotSaveTheStreakIsNotTold() {
        func told(_ steps: [Int], _ now: Date, jolly: Int = 1) -> [StreakEvent] {
            let s = state(steps, now: now, initialJolly: jolly)
            let events = StreakEvents.events(in: s, now: now, calendar: cal), ledger = EventLedger(since: "2026-11-01")
            let card = StreakEvents.toShow(events, ledger: ledger, now: now, calendar: cal)
            XCTAssertEqual(ids(card), ids(StreakEvents.toNotify(events, ledger: ledger, now: now, calendar: cal).filter { $0.isJolly }))
            return card
        }
        XCTAssertEqual(ids(told([10_000, 10_000, 0, 0, 500], at(5, 9))), [])
        // also with a new streak started today
        XCTAssertEqual(ids(told([10_000, 10_000, 0, 0, 10_000], at(5, 19))), [])
        // the morning after the first missed day it was true, and with a Jolly for each day it still is
        XCTAssertEqual(told([10_000, 10_000, 0, 500], at(4, 9)).map(\.streak), [2])
        XCTAssertEqual(StreakEvents.popups(told([10_000, 10_000, 0, 500], at(4, 9), jolly: 2)).map(\.count), [1])
        let both = state([10_000, 10_000, 0, 0, 500], now: at(5, 9), initialJolly: 2)
        XCTAssertEqual(StreakEvents.events(in: both, now: at(5, 9), calendar: cal).map(\.streak), [2, 2])
    }

    /// A streak lost before does not hide a Jolly that saves the new one.
    func testUsedJollyAfterAnOlderLostStreak() {
        let s = state([10_000, 0, 0] + Array(repeating: 10_000, count: 15) + [0, 500], now: at(20, 9), initialJolly: 1)
        XCTAssertEqual(s.streak, 15)
        XCTAssertEqual(ids(StreakEvents.events(in: s, now: at(20, 9), calendar: cal).filter { $0.kind == .jollyUsed }), ["used.2026-11-19"])
    }

    func testTwoJolliesTheSameMorningAreTwoEventsAndOnePopup() {
        // closed for two days, two Jollies spent: both notified once, one pop-up «used» counting 2
        let s = state([10_000, 10_000, 0, 0, 0], now: at(5, 9))
        var ledger = EventLedger(since: "2026-11-01")
        let events = StreakEvents.events(in: s, now: at(5, 9), calendar: cal)
        XCTAssertEqual(ids(events), ["used.2026-11-03", "used.2026-11-04"])
        // notifications: yesterday only (the one of the day before is old news)
        let notify = StreakEvents.toNotify(events, ledger: ledger, now: at(5, 9), calendar: cal)
        XCTAssertEqual(ids(notify), ["used.2026-11-04"])
        let show = StreakEvents.toShow(events, ledger: ledger, now: at(5, 9), calendar: cal)
        let popups = StreakEvents.popups(show)
        XCTAssertEqual(popups.count, 1)
        XCTAssertEqual(popups.first?.count, 2)
        XCTAssertEqual(popups.first?.event.day, "2026-11-04")
        ledger.notified.formUnion(ids(notify))
        ledger.shown.formUnion(ids(show))
        XCTAssertTrue(StreakEvents.toNotify(events, ledger: ledger, now: at(5, 10), calendar: cal).isEmpty)
        XCTAssertTrue(StreakEvents.toShow(events, ledger: ledger, now: at(5, 10), calendar: cal).isEmpty)
    }

    func testPopupOrderUsedThenEarned() {
        let events = [StreakEvent(kind: .jollyEarned, day: "2026-11-02", streak: 15, jolly: 4),
                      StreakEvent(kind: .jollyUsed, day: "2026-11-09", streak: 21, jolly: 3),
                      StreakEvent(kind: .jollyUsed, day: "2026-11-08", streak: 21, jolly: 3)]
        let popups = StreakEvents.popups(events)
        XCTAssertEqual(popups.map(\.event.kind), [.jollyUsed, .jollyEarned])
        XCTAssertEqual(popups.map(\.count), [2, 1])
        XCTAssertEqual(popups.first?.event.day, "2026-11-09")
    }

    func testReachForTheWidget() {
        // in progress on the 15th day: reaching it gives streak 15 and a Jolly
        let before = state(Array(repeating: 10_000, count: 14) + [500], now: at(15, 12))
        let r = StreakEvents.reach(before, now: at(15, 12), calendar: cal)
        XCTAssertEqual(r, StreakEvents.Reach(day: "2026-11-15", streak: 15, jolly: 4, earnsJolly: true))
        // already reached: the same numbers
        let after = state(Array(repeating: 10_000, count: 15), now: at(15, 19))
        XCTAssertEqual(StreakEvents.reach(after, now: at(15, 19), calendar: cal), r)
        // streak broken yesterday without Jollies: reaching today starts from 1
        let broken = state([10_000, 0, 300], now: at(3, 12), initialJolly: 0)
        XCTAssertEqual(StreakEvents.reach(broken, now: at(3, 12), calendar: cal).streak, 1)
        XCTAssertEqual(StreakEvents.Reach(encoded: r.encoded), r)
        XCTAssertNil(StreakEvents.Reach(encoded: "rotto"))
    }

    // MARK: once

    func testNotifiedOnceAcrossLaunches() {
        let s = state([10_000, 10_000, 12_000], now: at(3, 18))
        var ledger = EventLedger()
        StreakEvents.start(&ledger, now: at(3, 18), calendar: cal)
        let first = StreakEvents.toNotify(StreakEvents.events(in: s, now: at(3, 18), calendar: cal), ledger: ledger, now: at(3, 18), calendar: cal)
        XCTAssertEqual(ids(first), ["goal.2026-11-03"])
        ledger.notified.formUnion(ids(first))
        let later = state([10_000, 10_000, 15_000], now: at(3, 21))
        XCTAssertTrue(StreakEvents.toNotify(StreakEvents.events(in: later, now: at(3, 21), calendar: cal),
                                            ledger: ledger, now: at(3, 21), calendar: cal).isEmpty)
    }

    func testGoalOfYesterdayIsNeverNotifiedToday() {
        let events = [StreakEvent(kind: .goalReached, day: "2026-11-02", streak: 2, jolly: 3)]
        XCTAssertTrue(StreakEvents.toNotify(events, ledger: EventLedger(since: "2026-11-01"), now: at(3, 9), calendar: cal).isEmpty)
    }

    func testWidgetAndAppTogetherMergeWithoutRepeats() {
        // both processes read the same ledger, both notice the goal; the second write merges the first
        let base = EventLedger(since: "2026-11-01")
        var app = base, widget = base
        app.notified.insert("goal.2026-11-03")
        widget.notified.insert("goal.2026-11-03")
        widget.notified.insert("earned.2026-11-03")
        let stored = widget.merged(with: app)
        XCTAssertEqual(stored.notified, ["goal.2026-11-03", "earned.2026-11-03"])
        XCTAssertEqual(app.merged(with: widget), stored)
        let s = state(Array(repeating: 10_000, count: 3), now: at(3, 18))
        XCTAssertTrue(StreakEvents.toNotify(StreakEvents.events(in: s, now: at(3, 18), calendar: cal),
                                            ledger: stored, now: at(3, 18), calendar: cal).isEmpty)
    }

    func testMergeKeepsTheEarliestStart() {
        XCTAssertEqual(EventLedger(since: "2026-11-05").merged(with: EventLedger(since: "2026-11-02")).since, "2026-11-02")
        XCTAssertEqual(EventLedger().merged(with: EventLedger(since: "2026-11-02")).since, "2026-11-02")
    }

    func testTimeZoneChangeDoesNotRepeat() {
        // Jolly spent on 3 November seen in Rome, then the phone moves to New York: same day key, nothing new
        let rome = cal
        var ny = Calendar(identifier: .gregorian); ny.timeZone = TimeZone(identifier: "America/New_York")!
        let list = [10_000, 10_000, 500, 3_000]
        let nowRome = at(4, 20)
        var ledger = EventLedger(since: "2026-11-01")
        let seen = StreakEvents.toNotify(StreakEvents.events(in: state(list, now: nowRome), now: nowRome, calendar: rome),
                                         ledger: ledger, now: nowRome, calendar: rome)
        XCTAssertEqual(ids(seen), ["used.2026-11-03"])
        ledger.notified.formUnion(ids(seen))
        let nowNY = nowRome.addingTimeInterval(3 * 3600)          // 4 November, 17:00 in New York
        let again = StreakEvents.events(in: state(list, now: nowNY, calendar: ny), now: nowNY, calendar: ny)
        XCTAssertEqual(ids(again), ["used.2026-11-03"])
        XCTAssertTrue(StreakEvents.toNotify(again, ledger: ledger, now: nowNY, calendar: ny).isEmpty)
    }

    func testReinstallDoesNotTellThePast() {
        // fresh ledger today; iCloud then brings back the old streak start: older events are not news
        var ledger = EventLedger()
        StreakEvents.start(&ledger, now: at(10, 9), calendar: cal)
        XCTAssertEqual(ledger.since, "2026-11-10")
        let s = state(Array(repeating: 10_000, count: 6) + [0] + Array(repeating: 10_000, count: 2), now: at(10, 9))
        let events = StreakEvents.events(in: s, now: at(10, 9), calendar: cal)
        XCTAssertEqual(ids(events), ["used.2026-11-07"])
        XCTAssertTrue(StreakEvents.toNotify(events, ledger: ledger, now: at(10, 9), calendar: cal).isEmpty)
        XCTAssertTrue(StreakEvents.toShow(events, ledger: ledger, now: at(10, 9), calendar: cal).isEmpty)
        // a second start does not move the date
        StreakEvents.start(&ledger, now: at(12, 9), calendar: cal)
        XCTAssertEqual(ledger.since, "2026-11-10")
    }

    func testPopupWindowIsOneWeek() {
        let events = [StreakEvent(kind: .jollyUsed, day: "2026-11-02", streak: 5, jolly: 1),
                      StreakEvent(kind: .jollyEarned, day: "2026-11-08", streak: 15, jolly: 2)]
        let shown = StreakEvents.toShow(events, ledger: EventLedger(since: "2026-10-01"), now: at(10, 9), calendar: cal)
        XCTAssertEqual(ids(shown), ["earned.2026-11-08"])
    }

    func testGoalHasNoPopup() {
        let events = [StreakEvent(kind: .goalReached, day: "2026-11-10", streak: 5, jolly: 1)]
        XCTAssertTrue(StreakEvents.toShow(events, ledger: EventLedger(since: "2026-11-01"), now: at(10, 19), calendar: cal).isEmpty)
    }

    func testPruneKeepsRecentOnly() {
        var ledger = EventLedger(since: "2026-09-01")
        ledger.notified = ["goal.2026-09-30", "used.2026-11-02"]
        ledger.shown = ["used.2026-09-30", "used.2026-11-02"]
        ledger.prune(before: "2026-10-15")
        XCTAssertEqual(ledger.notified, ["used.2026-11-02"])
        XCTAssertEqual(ledger.shown, ["used.2026-11-02"])
        XCTAssertEqual(EventLedger.decoded(ledger.encoded()), ledger)
    }

    // MARK: night

    func testNight() {
        XCTAssertTrue(StreakEvents.isNight(at(3, 23), calendar: cal))
        XCTAssertTrue(StreakEvents.isNight(at(3, 7, 59), calendar: cal))
        XCTAssertFalse(StreakEvents.isNight(at(3, 8), calendar: cal))
        XCTAssertFalse(StreakEvents.isNight(at(3, 21, 59), calendar: cal))
    }

    func testJollyAtNightMovesTo8() {
        XCTAssertNil(StreakEvents.morningDelivery(after: at(3, 12), calendar: cal))
        XCTAssertEqual(StreakEvents.morningDelivery(after: at(3, 0, 10), calendar: cal),
                       DateComponents(year: 2026, month: 11, day: 3, hour: 8, minute: 0))
        XCTAssertEqual(StreakEvents.morningDelivery(after: at(3, 23, 30), calendar: cal),
                       DateComponents(year: 2026, month: 11, day: 4, hour: 8, minute: 0))
    }

    func testDayKeyIsGregorianWhateverThePhoneCalendar() {
        var japanese = Calendar(identifier: .japanese); japanese.timeZone = cal.timeZone
        var buddhist = Calendar(identifier: .buddhist); buddhist.timeZone = cal.timeZone
        XCTAssertEqual(DayKey.of(at(3, 12), calendar: japanese), "2026-11-03")
        XCTAssertEqual(DayKey.of(at(3, 12), calendar: buddhist), "2026-11-03")
    }

    func testDayKeyAcrossZones() {
        var tokyo = Calendar(identifier: .gregorian); tokyo.timeZone = TimeZone(identifier: "Asia/Tokyo")!
        let instant = at(3, 23, 30)                     // 3 Nov 23:30 in Rome = 4 Nov 07:30 in Tokyo
        XCTAssertEqual(DayKey.of(instant, calendar: cal), "2026-11-03")
        XCTAssertEqual(DayKey.of(instant, calendar: tokyo), "2026-11-04")
        XCTAssertEqual(DayKey.of(instant, minusDays: 1, calendar: cal), "2026-11-02")
    }
}

/// Jolly counts along the pop-up queue (T-018): each pop-up shows the count at its point of the queue.
final class PopupStepCountTests: XCTestCase {
    func testGiftThenEarned() {
        // 4 Jollies now: the gift shows 3, then «earned» shows 4
        XCTAssertEqual(StreakEvents.stepCounts(final: 4, deltas: [1, 1]), [3, 4])
    }

    func testGiftThenUsed() {
        // the gift shows 4, then «used» shows 3 left
        XCTAssertEqual(StreakEvents.stepCounts(final: 3, deltas: [1, -1]), [4, 3])
    }

    func testGiftUsedEarned() {
        // order of the design: gift → used (2 days) → earned
        XCTAssertEqual(StreakEvents.stepCounts(final: 3, deltas: [1, -2, 1]), [4, 2, 3])
    }

    func testSingleAndEmpty() {
        XCTAssertEqual(StreakEvents.stepCounts(final: 5, deltas: [-1]), [5])
        XCTAssertEqual(StreakEvents.stepCounts(final: 5, deltas: []), [])
    }

    func testNeverNegative() {
        XCTAssertEqual(StreakEvents.stepCounts(final: 0, deltas: [1, 1]), [0, 0])
    }
}
