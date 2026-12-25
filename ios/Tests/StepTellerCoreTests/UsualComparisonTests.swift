import XCTest
@testable import StepTellerCore

final class UsualComparisonTests: XCTestCase {
    private var rome: Calendar = {
        var c = Calendar(identifier: .gregorian)
        c.timeZone = TimeZone(identifier: "Europe/Rome")!
        return c
    }()
    private func at(_ day: Int, _ h: Int, _ min: Int = 0) -> Date { rome.date(from: DateComponents(year: 2026, month: 12, day: day, hour: h, minute: min))! }
    /// 200 steps every hour, on every day.
    private let usual = Usual(days: (0..<14).map { Usual.Day(weekend: $0 % 7 > 4, hours: Array(repeating: 200, count: 24)) })

    private func after(_ steps: Int, _ now: Date, _ usual: Usual? = nil, saved: UsualComparison? = nil) -> UsualComparison? {
        UsualComparison.after(steps: steps, now: now, usual: usual, saved: saved, calendar: rome)
    }

    func testTheResultOfThisCount() {
        XCTAssertEqual(after(1_300, at(24, 10), usual), UsualComparison(steps: 1_300, counted: at(24, 10), standing: .behind(700)))
        XCTAssertEqual(after(2_000, at(24, 10), usual)?.standing, .level)
        // a new count replaces the old one; a usual that says nothing takes it away
        let old = after(1_300, at(24, 10), usual)
        XCTAssertEqual(after(1_300, at(24, 11), usual, saved: old), UsualComparison(steps: 1_300, counted: at(24, 11), standing: .behind(900)))
        XCTAssertNil(after(1_300, at(24, 11), Usual(days: []), saved: old))
    }

    func testWithThePhoneLocked() {
        let old = after(1_300, at(24, 10), usual)
        XCTAssertNotNil(old)
        XCTAssertNil(after(1_300, at(24, 10)))
        // the same steps: it keeps its own time, and does not last longer
        XCTAssertEqual(after(1_300, at(24, 11), saved: old), old)
        XCTAssertNil(after(1_300, at(24, 12), saved: old))
        // other steps: it was about another count
        XCTAssertNil(after(1_301, at(24, 11), saved: old))
    }

    func testHowLongItHolds() throws {
        let c = try XCTUnwrap(after(1_300, at(24, 23), usual))
        XCTAssertTrue(c.holds(steps: 1_300, now: at(24, 23, 59), calendar: rome))
        XCTAssertFalse(c.holds(steps: 1_300, now: at(25, 0), calendar: rome))
        XCTAssertFalse(c.holds(steps: 1_300, now: at(24, 22), calendar: rome))
        // already tomorrow where the phone has landed
        var tokyo = rome
        tokyo.timeZone = TimeZone(identifier: "Asia/Tokyo")!
        let before = UsualComparison(steps: 1_300, counted: at(24, 15, 30), standing: .level)
        XCTAssertTrue(before.holds(steps: 1_300, now: at(24, 16, 30), calendar: rome))
        XCTAssertFalse(before.holds(steps: 1_300, now: at(24, 16, 30), calendar: tokyo))
    }

    func testItIsKeptWhole() throws {
        for standing in [Usual.Standing.level, .ahead(600), .behind(1_200)] {
            let c = UsualComparison(steps: 4_100, counted: at(24, 10), standing: standing)
            XCTAssertEqual(try JSONDecoder().decode(UsualComparison.self, from: JSONEncoder().encode(c)), c)
        }
    }
}
