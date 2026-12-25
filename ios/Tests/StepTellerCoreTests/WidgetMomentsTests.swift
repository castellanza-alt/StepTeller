import XCTest
@testable import StepTellerCore

final class WidgetMomentsTests: XCTestCase {
    private var rome: Calendar = {
        var c = Calendar(identifier: .gregorian)
        c.timeZone = TimeZone(identifier: "Europe/Rome")!
        return c
    }()
    private func at(_ y: Int, _ m: Int, _ d: Int, _ h: Int, _ min: Int = 0) -> Date {
        rome.date(from: DateComponents(year: y, month: m, day: d, hour: h, minute: min))!
    }

    func testMidnight() {
        XCTAssertEqual(WidgetMoments.midnight(after: at(2026, 12, 24, 14, 40), calendar: rome), at(2026, 12, 25, 0))
        XCTAssertEqual(WidgetMoments.midnight(after: at(2026, 12, 31, 23, 59), calendar: rome), at(2027, 1, 1, 0))
        // at midnight itself, the next one
        XCTAssertEqual(WidgetMoments.midnight(after: at(2026, 12, 24, 0), calendar: rome), at(2026, 12, 25, 0))
        // days of 23 and 25 hours
        XCTAssertEqual(WidgetMoments.midnight(after: at(2026, 3, 29, 1, 30), calendar: rome), at(2026, 3, 30, 0))
        XCTAssertEqual(WidgetMoments.midnight(after: at(2026, 10, 25, 1, 30), calendar: rome), at(2026, 10, 26, 0))
    }

    func testTheComparisonLastsTwoHours() {
        let counted = at(2026, 12, 24, 10)
        XCTAssertTrue(WidgetMoments.canCompare(counted: counted, now: counted))
        XCTAssertTrue(WidgetMoments.canCompare(counted: counted, now: at(2026, 12, 24, 11, 59)))
        XCTAssertFalse(WidgetMoments.canCompare(counted: counted, now: at(2026, 12, 24, 12)))
        // the clock was moved back
        XCTAssertFalse(WidgetMoments.canCompare(counted: counted, now: at(2026, 12, 24, 9)))
        XCTAssertEqual(WidgetMoments.comparisonEnds(counted: counted, now: at(2026, 12, 24, 10, 30), calendar: rome), at(2026, 12, 24, 12))
        // already over, or the day ends first
        XCTAssertNil(WidgetMoments.comparisonEnds(counted: counted, now: at(2026, 12, 24, 12), calendar: rome))
        XCTAssertNil(WidgetMoments.comparisonEnds(counted: at(2026, 12, 24, 22), now: at(2026, 12, 24, 22), calendar: rome))
        XCTAssertNil(WidgetMoments.comparisonEnds(counted: at(2026, 12, 24, 23), now: at(2026, 12, 24, 23), calendar: rome))
    }
}
