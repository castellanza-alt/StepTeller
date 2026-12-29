import XCTest
@testable import StepTellerCore

/// The fireworks (T-086): the numbers of the Designer's file, the calm of the flashes, and the sparks as in `fuochi.py`.
final class FireworkShowTests: XCTestCase {
    private static let folder = Catalogs.ios.appendingPathComponent("App/Strada/fuochi")
    private let show = try! JSONDecoder().decode(FireworkShow.self, from: Data(contentsOf: folder.appendingPathComponent("spettacolo.json")))

    private func burst(_ kind: String) -> FireworkShow.Burst { FireworkShow.Burst(time: 0, kind: kind, x: 0, y: 0, scale: 1, a: "rosa", b: "giallo") }

    func testEveryPictureIsThere() {
        let names = Set(show.pieces.keys).union(show.fixed.map(\.file))
        for name in names { XCTAssertTrue(FileManager.default.fileExists(atPath: Self.folder.appendingPathComponent(name + ".webp").path), name) }
        var all = show.bursts, last = all.last!, random = SystemRandomNumberGenerator()
        for _ in 0..<500 { last = show.next(after: last, using: &random); all.append(last) }
        for b in all {
            let sparks = show.sparks(b)
            XCTAssertFalse(sparks.isEmpty, b.kind)
            for piece in Set(sparks.map(\.piece)).union(["scia", "scoppio", "alone-" + b.a]) { XCTAssertNotNil(show.pieces[piece], "\(b.kind) \(piece)") }
        }
        XCTAssertEqual(show.fixed.count, 4)
        for kind in Set(show.after.kinds) { XCTAssertGreaterThanOrEqual(show.colours(of: kind).count, 3, kind) }
    }

    /// Never more than three flashes in a second (WCAG 2.3.1): here two at most, and after the show one every two seconds.
    func testFewFlashes() {
        let times = show.bursts.map(\.time)
        XCTAssertEqual(times, times.sorted())
        for t in times { XCTAssertLessThanOrEqual(times.filter { $0 >= t && $0 < t + 1 }.count, 2) }
        var random = SystemRandomNumberGenerator(), last = show.bursts.last!
        for n in 0..<2_000 {
            let next = show.next(after: last, using: &random)
            if n == 0 { XCTAssertEqual(next.time, show.length, accuracy: 0.001) } else { XCTAssertLessThanOrEqual(next.time - last.time, 4) }
            XCTAssertGreaterThanOrEqual(next.time - last.time, 2)
            XCTAssertGreaterThanOrEqual(hypot(next.x - last.x, next.y - last.y), 90)
            XCTAssertNotEqual(next.kind, "tartaruga")
            XCTAssertTrue((70...325).contains(next.x) && (130...185).contains(next.y) && (0.7...0.95).contains(next.scale))
            last = next
        }
    }

    /// The show ends with the tortoise, and lasts what it says.
    func testTheShow() {
        XCTAssertEqual(show.bursts.count, 11)
        XCTAssertEqual(show.bursts.last?.kind, "tartaruga")
        XCTAssertEqual(show.bursts.map { $0.time + show.life($0) }.max()!, show.length, accuracy: 0.001)
        XCTAssertTrue(show.crackles(burst("crepitio")))
        XCTAssertFalse(show.crackles(burst("peonia")))
    }

    func testTheSparks() {
        func check(_ kind: String, _ spark: Int, _ step: Int, _ piece: String, _ x: Double, _ y: Double, _ turn: Double, _ scale: Double, _ opacity: Double, line: UInt = #line) {
            let s = show.sparks(burst(kind))[spark], f = s.frames[step]
            XCTAssertEqual(s.piece, piece, line: line)
            for (got, want) in [(f.x, x), (f.y, y), (remainder(f.turn - turn, 2 * .pi), 0), (f.scale, scale), (f.opacity, opacity)] { XCTAssertEqual(got, want, accuracy: 0.0002, line: line) }
        }
        check("peonia", 0, 4, "goccia-rosa", 5.8853, -64.1681, -1.4713, 1, 1)
        check("peonia", 21, 8, "goccia-giallo", 19.4081, 39.5713, 1.175, 0.78, 1)
        check("salice", 5, 13, "lunga-rosa", 72.6881, 118.6863, 0.802, 0.5917, 0.6696)
        check("stella", 4, 2, "stella-giallo", 38.2083, -11.9331, 0, 1, 1)
        check("tartaruga", 39, 14, "stella-acqua", 62.1521, 1.181, 0, 0.4944, 0.4464)
        // of the crackle the first lights up at once: here, half way
        check("crepitio", 0, 8, "stella-giallo", 10.4232, 3, 0, 1, 1)
        XCTAssertEqual(["peonia", "salice", "stella", "tartaruga", "crepitio"].map { show.sparks(burst($0)).count }, [36, 31, 20, 53, 28])
    }

    /// They turn the short way: no drop spins on itself.
    func testNoneSpins() {
        for b in show.bursts { for s in show.sparks(b) { for (one, two) in zip(s.frames, s.frames.dropFirst()) { XCTAssertLessThan(abs(two.turn - one.turn), 0.9, b.kind) } } }
    }

    /// With little sky everything is closer to the top and still in order.
    func testTheLowSky() {
        XCTAssertEqual(show.low.y(110), 100, accuracy: 0.001)
        XCTAssertLessThan(show.low.y(FireworkShow.ground), 240)
        XCTAssertLessThan(show.low.scale, 1)
    }
}
