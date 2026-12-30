import XCTest
@testable import StepTellerCore

/// The landscape of a feast (`piani.json`, T-089, T-090): whole or not at all.
final class SceneryTests: XCTestCase {
    private func plane(_ name: String, speed: Double = 0.5, width: Double = 300, tiles: Int = 2) -> String {
        #"{"name":"\#(name)","speed":\#(speed),"width":\#(width),"tiles":[\#((0..<tiles).map { #"{"y":\#($0),"h":100}"# }.joined(separator: ","))]}"#
    }
    private lazy var usual: [RoadPlane] = try! JSONDecoder().decode([RoadPlane].self, from: Data("[\(["cielo", "monte", "citta", "case", "strada"].map { plane($0) }.joined(separator: ","))]".utf8))
    private func read(_ json: String, without missing: String? = nil) -> Scenery? { Scenery.read(Data(json.utf8), over: usual) { $0 != missing } }
    private func city(_ planes: [String], _ rest: String = "") -> String { #"{"planes":[\#(planes.joined(separator: ","))]\#(rest)}"# }
    private let tower = #","monument":{"name":"torre","speed":0.12,"x":309,"base":404,"w":164,"h":302,"foot":296},"train":false,"water":false"#
    private var three: [String] { [plane("monte"), plane("citta"), plane("case")] }

    /// A list alone, of the two far planes: the usual houses, no monument, and the train and the stream run.
    func testTheOldForm() throws {
        let own = try XCTUnwrap(read("[\(plane("monte")),\(plane("citta"))]"))
        XCTAssertEqual(own.planes.map(\.name), ["monte", "citta"])
        XCTAssertNil(own.monument)
        XCTAssertTrue(own.train && own.water)
        XCTAssertEqual(own.pictures.count, 12)
    }

    func testTheNewForm() throws {
        let own = try XCTUnwrap(read(city(three, tower)))
        XCTAssertEqual(own.planes.map(\.name), ["monte", "citta", "case"])
        XCTAssertEqual(own.monument?.picture(.evening), "torre_sera")
        XCTAssertFalse(own.train || own.water)
        XCTAssertEqual(own.pictures.count, 21)
        // what is not written is as always
        let bare = try XCTUnwrap(read(city(Array(three.prefix(2)))))
        XCTAssertTrue(bare.monument == nil && bare.train && bare.water)
    }

    /// Any one picture missing, in any light: nothing of the city.
    func testNeverHalfACity() throws {
        let json = city(three, tower), all = try XCTUnwrap(read(json)).pictures
        for name in ["monte_giorno_0", "citta_sera_1", "case_notte_1", "torre_giorno", "torre_sera", "torre_notte"] { XCTAssertTrue(all.contains(name), name) }
        for name in all { XCTAssertNil(read(json, without: name), name) }
        // a tile with nothing painted needs no picture
        let empty = json.replacingOccurrences(of: #"{"name":"case","speed":0.5,"width":300.0,"tiles":[{"y":0,"h":100}"#, with: #"{"name":"case","speed":0.5,"width":300.0,"tiles":[{"y":0,"h":0}"#)
        XCTAssertNotEqual(empty, json)
        XCTAssertNotNil(read(empty, without: "case_giorno_0"))
    }

    /// Planes that do not take the place of the usual ones.
    func testWhatDoesNotFit() {
        let monte = plane("monte"), citta = plane("citta")
        for planes in [[monte], [citta], [monte, citta, plane("cielo")], [monte, citta, plane("strada")], [monte, monte, citta], [monte, plane("citta", speed: 0.4)],
                       [monte, plane("citta", width: 299)], [monte, plane("citta", tiles: 1)], [monte, citta, plane("case", speed: 0.9)]] {
            XCTAssertNil(read(city(planes)), planes.joined())
        }
        XCTAssertNil(read(city(three, tower.replacingOccurrences(of: #""foot":296"#, with: #""foot":0"#))))
        for odd in ["", "{}", "[]", "{\"planes\":[]}", city(three, #","monument":{"name":"torre"}"#)] { XCTAssertNil(read(odd), odd) }
    }

    /// It keeps under the signs: it shrinks only if it must, and is never upside down.
    func testTheMonumentUnderTheSigns() throws {
        let one = try XCTUnwrap(read(city(three, tower))?.monument)
        XCTAssertEqual([500, 296, 148, 0, -50].map { one.share(room: $0) }, [1, 1, 0.5, 0, 0])
    }
}
