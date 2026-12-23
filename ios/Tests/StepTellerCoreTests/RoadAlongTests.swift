import XCTest
@testable import StepTellerCore

/// What the last screen of the first launch may say of the day (QA of T-042, minor 2).
final class RoadAlongTests: XCTestCase {
    func testFourCases() {
        let r = Road(goal: 9_000)
        XCTAssertEqual(r.along(steps: 0), .beforeFirst(r.stops[0]))
        XCTAssertEqual(r.along(steps: 2_249), .beforeFirst(r.stops[0]))
        XCTAssertEqual(r.along(steps: 2_250), .between(next: r.stops[1]))
        XCTAssertEqual(r.along(steps: 6_749), .between(next: r.stops[2]))
        XCTAssertEqual(r.along(steps: 6_750), .lastStretch)
        XCTAssertEqual(r.along(steps: 8_999), .lastStretch)
        XCTAssertEqual(r.along(steps: 9_200), .flag)
        XCTAssertEqual(Road(goal: 0).along(steps: 0), .flag)
    }
}
