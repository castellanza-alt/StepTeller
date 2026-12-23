import XCTest
@testable import StepTellerCore

/// When the widget changes by itself (T-041 M4-6 §1).
final class SloLightTurnsTests: XCTestCase {
    private var calendar: Calendar {
        var c = Calendar(identifier: .gregorian)
        c.timeZone = TimeZone(identifier: "Europe/Rome")!
        return c
    }
    private func at(_ day: Int, _ hour: Int, _ minute: Int = 0) -> Date {
        calendar.date(from: DateComponents(year: 2026, month: 12, day: day, hour: hour, minute: minute))!
    }

    func testNextLight() {
        XCTAssertEqual(SloLight.turns(.system, after: at(23, 12), calendar: calendar), [at(23, 18), at(24, 0)])
        XCTAssertEqual(SloLight.turns(.system, after: at(23, 18), calendar: calendar), [at(23, 20, 30), at(24, 0)])
        XCTAssertEqual(SloLight.turns(.clock, after: at(23, 18, 10), calendar: calendar), [at(23, 19), at(24, 0)])
    }

    /// Late in the evening midnight comes first: then the steps are 0.
    func testMidnightFirst() {
        XCTAssertEqual(SloLight.turns(.system, after: at(23, 22), calendar: calendar), [at(24, 0), at(24, 6, 30)])
        XCTAssertEqual(SloLight.turns(.night, after: at(23, 22), calendar: calendar), [at(24, 0)])
    }
}
