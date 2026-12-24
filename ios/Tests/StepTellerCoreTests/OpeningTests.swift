import XCTest
@testable import StepTellerCore

/// Slo's opening again in TestFlight, once in the store (D-076).
final class OpeningTests: XCTestCase {
    func testTestFlight() {
        XCTAssertTrue(Opening.isTestFlight(receipt: "sandboxReceipt", hasProfile: false))
        // the store; from Xcode; no answer, or one never seen: as in the store
        XCTAssertFalse(Opening.isTestFlight(receipt: "receipt", hasProfile: false))
        XCTAssertFalse(Opening.isTestFlight(receipt: "sandboxReceipt", hasProfile: true))
        for name in [nil, "", "SandboxReceipt", "testFlightReceipt"] { XCTAssertFalse(Opening.isTestFlight(receipt: name, hasProfile: false)) }
    }

    func testAgain() {
        func again(_ testFlight: Bool, done: Bool = true, met: Bool = true, meets: Bool = false) -> Bool {
            Opening.comesAgain(testFlight: testFlight, introDone: done, sloMet: met, meetsAgain: meets)
        }
        XCTAssertTrue(again(true))
        XCTAssertFalse(again(false))
        // the first time is the same in both: who installs, who updates, who met her before her entrance
        for testFlight in [true, false] {
            XCTAssertFalse(again(testFlight, done: false, met: false))
            XCTAssertFalse(again(testFlight, met: false))
            XCTAssertFalse(again(testFlight, meets: true))
        }
    }

    /// The short face at every launch without an opening of its own (T-059): never both, never at the first time.
    func testFace() {
        XCTAssertTrue(Opening.showsFace(testFlight: false, introDone: true, sloMet: true, meetsAgain: false))
        for t in [true, false] { for done in [true, false] { for met in [true, false] { for meets in [true, false] {
            let face = Opening.showsFace(testFlight: t, introDone: done, sloMet: met, meetsAgain: meets)
            XCTAssertEqual(face, !t && done && met && !meets, "\(t) \(done) \(met) \(meets)")
        } } } }
    }
}
