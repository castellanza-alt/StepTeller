import XCTest
@testable import StepTellerCore

/// The usual, hour by hour (T-049, D-072).
final class UsualTests: XCTestCase {
    private var calendar: Calendar { var c = Calendar(identifier: .gregorian); c.timeZone = TimeZone(identifier: "Europe/Rome")!; c.locale = Locale(identifier: "it_IT"); return c }
    private func date(_ month: Int, _ day: Int, _ hour: Int = 0, _ minute: Int = 0) -> Date {
        calendar.date(from: DateComponents(year: 2026, month: month, day: day, hour: hour, minute: minute))!
    }
    /// The same day `count` times: 600 steps in each hour from 8 to 19.
    private func flat(_ count: Int, weekend: Bool = false, times: Int = 1) -> [Usual.Day] {
        Array(repeating: Usual.Day(weekend: weekend, hours: (0..<24).map { (8..<20).contains($0) ? 600 * times : 0 }), count: count)
    }

    func testAheadLevelBehind() {
        let u = Usual(days: flat(20))
        func now(_ steps: Int, _ hour: Int = 12, _ minute: Int = 0) -> Usual.Standing? { u.standing(steps: steps, minuteOfDay: hour * 60 + minute, weekend: false) }
        // at noon 2.400
        XCTAssertEqual(now(2_400), .level)
        XCTAssertEqual([now(2_899), now(1_901)], [.level, .level])
        XCTAssertEqual([now(2_900), now(1_900)], [.ahead(500), .behind(500)])
        // to the nearest hundred
        XCTAssertEqual([now(3_049), now(3_050), now(1_351), now(1_350)], [.ahead(600), .ahead(700), .behind(1_000), .behind(1_100)])
        // inside the hour, in proportion: 2.700 at half past twelve
        XCTAssertEqual([now(3_199, 12, 30), now(3_200, 12, 30), now(2_200, 12, 30)], [.level, .ahead(500), .behind(500)])
        // midnight and the last minute of the day
        XCTAssertEqual([now(0, 0), now(499, 0), now(500, 0)], [.level, .level, .ahead(500)])
        XCTAssertEqual([now(7_200, 23, 59), now(6_700, 24)], [.level, .behind(500)])
    }

    /// Far from the median, but where half of the days are: nothing to say.
    func testInsideTheMiddleHalf() {
        let u = Usual(days: [1_000, 2_000, 3_000, 4_000, 5_000, 6_000, 7_000, 8_000, 9_000, 10_000, 11_000].map { n in
            Usual.Day(weekend: false, hours: (0..<24).map { $0 == 9 ? n : 0 })
        })
        func now(_ steps: Int) -> Usual.Standing? { u.standing(steps: steps, minuteOfDay: 12 * 60, weekend: false) }
        // median 6.000, middle half from 3.500 to 8.500
        XCTAssertEqual([now(8_500), now(3_500)], [.level, .level])
        XCTAssertEqual([now(8_501), now(3_499)], [.ahead(2_500), .behind(2_500)])
    }

    func testFewDays() {
        XCTAssertNil(Usual(days: []).standing(steps: 9_000, minuteOfDay: 720, weekend: false))
        XCTAssertNil(Usual(days: flat(9)).standing(steps: 9_000, minuteOfDay: 720, weekend: false))
        XCTAssertNotNil(Usual(days: flat(10)).standing(steps: 9_000, minuteOfDay: 720, weekend: false))
        // a day with the phone at home does not count
        let empty = Usual.Day(weekend: false, hours: (0..<24).map { $0 == 9 ? 499 : 0 }), little = Usual.Day(weekend: false, hours: (0..<24).map { $0 == 9 ? 500 : 0 })
        XCTAssertNil(Usual(days: flat(9) + [empty, empty]).standing(steps: 0, minuteOfDay: 720, weekend: false))
        XCTAssertNotNil(Usual(days: flat(9) + [little]).standing(steps: 0, minuteOfDay: 720, weekend: false))
    }

    func testWeekendsApart() {
        // double steps on weekends
        let both = Usual(days: flat(40) + flat(10, weekend: true, times: 2))
        XCTAssertEqual(both.standing(steps: 4_800, minuteOfDay: 720, weekend: true), .level)
        XCTAssertEqual(both.standing(steps: 4_800, minuteOfDay: 720, weekend: false), .ahead(2_400))
        // nine weekend days are few: all the days together
        let few = Usual(days: flat(40) + flat(9, weekend: true, times: 2))
        XCTAssertEqual(few.standing(steps: 4_800, minuteOfDay: 720, weekend: true), .ahead(2_400))
        XCTAssertEqual(Usual(days: flat(10) + flat(9, weekend: true, times: 2)).standing(steps: 4_800, minuteOfDay: 720, weekend: true), .level)
        // from Health: 23 December 2026 is a Wednesday, so 56 days back there are 16 of weekend
        let u = Usual(hourly: UsualSample.office.hourly(now: date(12, 23, 15), calendar: calendar), now: date(12, 23, 15), calendar: calendar)
        XCTAssertEqual(u.days.count, 56)
        XCTAssertEqual(u.days.filter(\.weekend).count, 16)
    }

    /// The day and the minute are the phone's: Slo and the widget ask in the same way.
    func testAtAMoment() {
        let u = Usual(days: flat(40) + flat(10, weekend: true, times: 2))
        // Thursday 24 and Saturday 26 December 2026, at half past twelve
        for (day, weekend) in [(24, false), (26, true)] {
            for steps in stride(from: 0, through: 9_000, by: 450) {
                XCTAssertEqual(u.standing(steps: steps, at: date(12, day, 12, 30), calendar: calendar), u.standing(steps: steps, minuteOfDay: 750, weekend: weekend))
            }
        }
    }

    func testOnlyTheWindowAndNotToday() {
        let now = date(12, 23, 15)
        XCTAssertEqual(Usual.start(now: now, calendar: calendar), date(10, 28))
        let hourly: [Date: Double] = [date(10, 27, 23): 900, date(10, 28, 0): 700, date(12, 22, 23): 800, date(12, 23, 0): 5_000, date(12, 23, 9): 5_000]
        let u = Usual(hourly: hourly, now: now, calendar: calendar)
        XCTAssertEqual(u.days.map { $0.hours.reduce(0, +) }, [700, 800])
        XCTAssertEqual(u.days.map { $0.hours[0] }, [700, 0])
        XCTAssertEqual(u.days.map { $0.hours[23] }, [0, 800])
    }

    /// Hours of the clock: 25 October 2026 has two hours at 2, 29 March none.
    func testClockChange() {
        func day(_ month: Int, _ day: Int) -> [Int] {
            let start = date(month, day), end = calendar.date(byAdding: .day, value: 1, to: start)!
            var hourly: [Date: Double] = [:], at = start
            while at < end { hourly[at] = 100; at = at.addingTimeInterval(3_600) }
            return Usual(hourly: hourly, now: end.addingTimeInterval(3_600), calendar: calendar).days.first?.hours ?? []
        }
        XCTAssertEqual(day(10, 25), (0..<24).map { $0 == 2 ? 200 : 100 })
        XCTAssertEqual(day(3, 29), (0..<24).map { $0 == 2 ? 0 : 100 })
        XCTAssertEqual(day(3, 28), Array(repeating: 100, count: 24))
    }

    /// Four kinds of person, each measured on their own usual: behind can only be the lowest quarter of the days, whatever
    /// the habit. With the old rule (a fifth of the goal under a steady day from 7 to 21) whoever walks in the evening was behind every day.
    func testFourPeople() {
        let now = date(12, 23, 15), today = calendar.startOfDay(for: now)
        for who in UsualSample.allCases {
            let u = Usual(hourly: who.hourly(now: now, calendar: calendar), now: now, calendar: calendar)
            var random = SeededRandom(seed: 99), behind = 0, ahead = 0, old = 0, days = 0
            for back in 0..<400 {
                let weekend = calendar.isDateInWeekend(calendar.date(byAdding: .day, value: -back, to: today)!)
                let day = Usual.Day(weekend: weekend, hours: who.hours(weekend: weekend, using: &random).map { Int($0) })
                // at 16
                days += 1
                if day.steps(until: 16 * 60) / 10_000 < 9.0 / 14 - 0.2 { old += 1 }
                switch u.standing(steps: Int(day.steps(until: 16 * 60)), minuteOfDay: 16 * 60, weekend: weekend) {
                case .behind: behind += 1
                case .ahead: ahead += 1
                case .level: break
                case nil: XCTFail("\(who)")
                }
            }
            print("solito, alle 16:", who.rawValue, "indietro", behind * 100 / days, "% avanti", ahead * 100 / days, "% regola vecchia", old * 100 / days, "%")
            XCTAssertLessThan(Double(behind) / Double(days), 0.3, "\(who)")
            XCTAssertLessThan(Double(ahead) / Double(days), 0.3, "\(who)")
            if who == .evening { XCTAssertGreaterThan(Double(old) / Double(days), 0.99) }
        }
        // a walk in the evening is not missing at 16, and is at 21
        let evening = Usual(hourly: UsualSample.evening.hourly(now: now, calendar: calendar), now: now, calendar: calendar)
        XCTAssertEqual(evening.standing(steps: 1_400, minuteOfDay: 16 * 60, weekend: false), .level)
        guard case .behind = evening.standing(steps: 1_400, minuteOfDay: 21 * 60, weekend: false) else { return XCTFail("evening") }
    }

    func testSavedAndReadAgain() throws {
        let u = Usual(days: flat(12) + flat(10, weekend: true))
        XCTAssertEqual(try JSONDecoder().decode(Usual.self, from: JSONEncoder().encode(u)), u)
    }
}
