import XCTest
@testable import StepTellerCore

/// The whole opening the first time, then only the face, in TestFlight as in the store (T-059, D-078).
final class OpeningTests: XCTestCase {
    /// Never at the first time: who installs, who updates, who met her before her entrance.
    func testFace() {
        for done in [true, false] { for met in [true, false] { for meets in [true, false] {
            XCTAssertEqual(Opening.showsFace(introDone: done, sloMet: met, meetsAgain: meets), done && met && !meets, "\(done) \(met) \(meets)")
        } } }
    }

    /// The Home is late by a second at most, and only at the first launch of an app just installed or updated.
    func testPatience() {
        XCTAssertEqual(Opening.patience(firstLaunch: true), 1)
        XCTAssertEqual(Opening.patience(firstLaunch: false), 0.35)
    }

    /// Two seconds at most from the face to the Home, never back and never a jump (T-059).
    func testFaceFilm() {
        XCTAssertEqual(FaceFilm.at(0), FaceFilm.starts)
        XCTAssertGreaterThan(FaceFilm.at(1.85), FaceFilm.stands)
        XCTAssertLessThan(FaceFilm.at(1.7), FaceFilm.stands)
        for i in 0..<240 {
            let step = (FaceFilm.at(Double(i + 1) / 120) - FaceFilm.at(Double(i) / 120)) * 120
            XCTAssertGreaterThan(step, 0.999)
            XCTAssertLessThan(step, 1 + FaceFilm.faster + 0.001)
        }
        // she laughs at her own pace
        XCTAssertEqual(FaceFilm.at(0.6), FaceFilm.starts + 0.6, accuracy: 1e-9)
    }

    /// One more row in Settings, never in the store (T-078).
    func testTestFlight() {
        XCTAssertTrue(Opening.isTestFlight(receipt: "sandboxReceipt", hasProfile: false))
        // the store; from Xcode; no answer, or one never seen: as in the store
        XCTAssertFalse(Opening.isTestFlight(receipt: "receipt", hasProfile: false))
        XCTAssertFalse(Opening.isTestFlight(receipt: "sandboxReceipt", hasProfile: true))
        for name in [nil, "", "SandboxReceipt", "testFlightReceipt"] { XCTAssertFalse(Opening.isTestFlight(receipt: name, hasProfile: false)) }
    }
}
