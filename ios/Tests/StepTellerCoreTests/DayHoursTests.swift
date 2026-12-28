import XCTest
@testable import StepTellerCore

/// Today hour by hour in the Home (T-068, D-083).
final class DayHoursTests: XCTestCase {
    private var calendar: Calendar { var c = Calendar(identifier: .gregorian); c.timeZone = TimeZone(identifier: "Europe/Rome")!; return c }
    private func date(_ hour: Int, _ minute: Int = 0, day: Int = 28, month: Int = 12) -> Date {
        calendar.date(from: DateComponents(year: 2026, month: month, day: day, hour: hour, minute: minute))!
    }
    private func day(_ steps: [Int: Double], now: Date, read: Date? = nil) -> DayHours {
        DayHours(.init(steps: Dictionary(uniqueKeysWithValues: steps.map { (date($0.key), $0.value) }), at: read ?? now), now: now, calendar: calendar)
    }

    func testStates() {
        let d = day([8: 980, 13: 1_240, 17: 40], now: date(17, 41))
        XCTAssertEqual(d.first, 6)
        XCTAssertEqual(d.hours.count, 18)
        XCTAssertEqual([d[6], d[12]], [.still, .still])
        XCTAssertEqual(d[13], .walked(1))
        XCTAssertEqual(d[8], .walked(pow(980.0 / 1_240, 0.62)))
        XCTAssertEqual([d[18], d[23]], [.unknown, .unknown])
        XCTAssertEqual(d.current, 17)
        XCTAssertEqual(d.labels, [6, 12, 18, 24])
    }

    /// Under 1.000 the best hour does not fill the height.
    func testLeastHeight() {
        XCTAssertEqual(day([7: 40], now: date(7, 10))[7], .walked(pow(0.04, 0.62)))
        XCTAssertEqual(day([7: 1_000], now: date(7, 50))[7], .walked(1))
        // a crumb split by Health between two hours is not a step
        XCTAssertEqual(day([7: 0.4], now: date(7, 50))[7], .still)
    }

    /// Now is there also without steps.
    func testNowAtZero() {
        let d = day([:], now: date(9, 5))
        XCTAssertEqual(d[9], .still)
        XCTAssertEqual(d.current, 9)
        XCTAssertFalse(d.isBlank)
    }

    func testNightOnTheAxis() {
        XCTAssertEqual(day([0: 100, 5: 99], now: date(9)).first, 6)
        let d = day([0: 100, 5: 100], now: date(9))
        XCTAssertEqual(d.first, 0)
        XCTAssertEqual(d.hours.count, 24)
        XCTAssertEqual(d.labels, [0, 6, 12, 18, 24])
        // before six there is only the night
        XCTAssertEqual([day([:], now: date(0)).first, day([:], now: date(5, 59)).first, day([:], now: date(6)).first], [0, 0, 6])
    }

    /// Never an hour without steps where nobody has looked.
    func testNotRead() {
        let none = DayHours(nil, now: date(15), calendar: calendar)
        XCTAssertTrue(none.isBlank)
        XCTAssertNil(none.current)
        XCTAssertEqual(DayHours(nil, now: date(2), calendar: calendar).first, 0)
        // read at ten to ten, looked at after three: what is between is not known
        let old = day([8: 500], now: date(15, 2), read: date(9, 50))
        XCTAssertEqual([old[9], old[10], old[15]], [.still, .unknown, .unknown])
        XCTAssertNil(old.current)
        // yesterday's reading, or one from the future after the clock was moved
        XCTAssertTrue(day([8: 500], now: date(9, day: 29), read: date(23, 50)).isBlank)
        XCTAssertTrue(day([8: 500], now: date(9), read: date(11)).isBlank)
    }

    /// Other days in the answer stay out.
    func testOnlyToday() {
        let d = DayHours(.init(steps: [date(8, day: 27): 5_000, date(8): 500], at: date(9)), now: date(9), calendar: calendar)
        XCTAssertEqual(d[8], .walked(pow(0.5, 0.62)))
    }

    /// Hours of the clock: the repeated one counts twice, the skipped one is empty.
    func testClockChange() {
        // 25 October 2026: from two to three twice
        let start = date(0, day: 25, month: 10), first = start.addingTimeInterval(2 * 3_600), second = start.addingTimeInterval(3 * 3_600)
        XCTAssertEqual([first, second].map { calendar.component(.hour, from: $0) }, [2, 2])
        let now = date(9, day: 25, month: 10)
        let back = DayHours(.init(steps: [first: 400, second: 600], at: now), now: now, calendar: calendar)
        XCTAssertEqual([back[2], back[3]], [.walked(1), .still])
        // 29 March 2026: from two to three never
        let morning = date(0, day: 29, month: 3), spring = date(9, day: 29, month: 3)
        let ahead = DayHours(.init(steps: [morning.addingTimeInterval(2 * 3_600): 1_000], at: spring), now: spring, calendar: calendar)
        XCTAssertEqual([ahead[2], ahead[3]], [.still, .walked(1)])
    }

    func testManySteps() {
        let d = day([10: 30_000, 11: 70_000], now: date(12))
        XCTAssertEqual(d[11], .walked(1))
        XCTAssertEqual(d[10], .walked(pow(3.0 / 7, 0.62)))
    }
}
