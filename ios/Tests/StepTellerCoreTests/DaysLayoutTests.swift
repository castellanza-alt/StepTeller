import XCTest
@testable import StepTellerCore

/// The days on the road of History: whatever the phone, the oldest one on screen is entire (T-041 M4-3 §1).
final class DaysLayoutTests: XCTestCase {
    func testPhones() {
        for (width, seen, step) in [(375.0, 5, 48.4), (393, 5, 52), (440, 6, 51.166)] {
            let l = DaysLayout(width: width, known: 60)
            XCTAssertEqual(l.step, step, accuracy: 0.01)
            XCTAssertGreaterThanOrEqual(l.step, 48)
            // at rest: today 43 from the right, the oldest one seen 28 from the left
            XCTAssertEqual(l.x(60) - l.rest, width - 43, accuracy: 0.001)
            XCTAssertEqual(l.x(59 - seen) - l.rest, 28, accuracy: 0.001)
            // and one more would be out
            XCTAssertLessThan(l.x(58 - seen) - l.rest, 0)
        }
    }

    /// Wherever it stops, a day is 28 from the left: the road moves by whole days.
    func testStops() {
        for width in [375.0, 393, 402, 414, 430, 440] {
            let l = DaysLayout(width: width, known: 60), days = l.rest / l.step
            XCTAssertEqual(days, days.rounded(), accuracy: 0.0001)
        }
    }

    /// Who has just begun sees a whole road all the same.
    func testFewDays() {
        for width in [375.0, 393, 440] {
            let l = DaysLayout(width: width, known: 0)
            XCTAssertEqual(l.count, 7)
            XCTAssertGreaterThanOrEqual(l.length, width)
            XCTAssertEqual(l.x(0), 28)
        }
    }
}
