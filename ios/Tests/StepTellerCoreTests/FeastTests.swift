import XCTest
@testable import StepTellerCore

/// The feasts of February 2027 (T-078, D-087): who sees which, and what Slo says.
final class FeastTests: XCTestCase {
    /// The table of the task: from the 2nd to the 15th, C carnival, G goat, H hearts.
    private static let table = [("..CGGCCC....H.", ["it", "en", "es", "fr", "de", "pt-BR", "ja"]),
                                ("..CGGGGGGGGGH.", ["zh-Hans", "zh-Hant", "zh-Hant-HK", "zh_CN", "zh"]),
                                ("..CGGGGG....H.", ["ko", "ko-KR"])]
    private static let signs: [Character: Feast] = ["C": .carnival, "G": .goat, "H": .hearts]

    private func calendar(_ zone: String, _ id: Calendar.Identifier = .gregorian) -> Calendar {
        var c = Calendar(identifier: id)
        c.timeZone = TimeZone(identifier: zone)!
        return c
    }

    func testEveryDayFromItsFirstMinuteToItsLast() {
        // far east, west, and in between
        for zone in ["Pacific/Kiritimati", "Pacific/Honolulu", "Europe/Rome", "Asia/Seoul"] {
            let cal = calendar(zone)
            for (days, languages) in Self.table {
                XCTAssertEqual(days.count, 14)
                for (i, sign) in days.enumerated() { for language in languages {
                   
                    let start = cal.date(from: DateComponents(year: 2027, month: 2, day: i + 2))!, end = cal.date(byAdding: .day, value: 1, to: start)!
                    for moment in [start, start.addingTimeInterval(43_200), end.addingTimeInterval(-1)] {
                        XCTAssertEqual(Feast.on(moment, language: language, calendar: cal), Self.signs[sign], "\(i + 2) \(language) \(zone)")
                    }
                } }
            }
        }
    }

    /// The same instant is another day elsewhere: the phone's counts.
    func testTheDayIsThePhones() {
        let noon = calendar("UTC").date(from: DateComponents(year: 2027, month: 2, day: 13, hour: 12))!
        XCTAssertEqual(Feast.on(noon, language: "it", calendar: calendar("Pacific/Kiritimati")), .hearts)
        XCTAssertNil(Feast.on(noon, language: "it", calendar: calendar("Pacific/Honolulu")))
        XCTAssertEqual(Feast.on(noon, language: "zh-Hans", calendar: calendar("Pacific/Honolulu")), .goat)
    }

    func testOnlyIn2027() {
        let cal = calendar("Europe/Rome")
        for language in ["it", "zh-Hans", "ko"] {
            var seen = 0
            for back in 0..<1_096 {          // 2026, 2027 and 2028
                let day = cal.date(byAdding: .day, value: back, to: cal.date(from: DateComponents(year: 2026, month: 1, day: 1, hour: 12))!)!
                guard Feast.on(day, language: language, calendar: cal) != nil else { continue }
                seen += 1
                XCTAssertEqual(cal.dateComponents([.year, .month], from: day), DateComponents(year: 2027, month: 2))
            }
            XCTAssertEqual(seen, ["it": 7, "zh-Hans": 11, "ko": 7][language])
        }
    }

    /// A phone that counts the years in another way.
    func testOtherCalendars() {
        let day = calendar("Asia/Tokyo").date(from: DateComponents(year: 2027, month: 2, day: 6, hour: 9))!
        for id in [Calendar.Identifier.japanese, .buddhist, .chinese, .islamicUmmAlQura] {
            XCTAssertEqual(Feast.on(day, language: "ja", calendar: calendar("Asia/Tokyo", id)), .goat)
        }
    }

    func testWhatAFeastIs() {
        XCTAssertEqual(Feast.allCases.map(\.wear), [.mask, .hood, .nothing])
        XCTAssertEqual(Feast.allCases.map(\.falls), [.streamers, .snow, .hearts])
        XCTAssertEqual([Feast.Wear.nothing, .mask, .hood].map(\.rawValue), [0, 1, 2])
    }

    func testBackdrop() {
        for language in ["it", "en", "es", "fr", "de", "pt-BR", "ja", "zh-Hans", "zh-Hant", "ko"] {
            XCTAssertEqual(Feast.carnival.backdrop(language: language), .venice)
            XCTAssertEqual(Feast.hearts.backdrop(language: language), .paris)
            XCTAssertEqual(Feast.goat.backdrop(language: language), ["ko", "zh-Hant"].contains(language) ? nil : .wall, language)
        }
        // in doubt, not
        for language in ["ko-KR", "zh-Hant-HK", "zh_TW", "zh"] { XCTAssertNil(Feast.goat.backdrop(language: language), language) }
    }

    func testWords() {
        XCTAssertEqual(Feast.allCases.map { it(SloVoice.feast($0).phrase) }, ["È Carnevale: oggi si cammina in maschera.", "Arriva l'anno della Capra. Io resto tartaruga.",
                                                                              "Due passi con chi ti vuole bene? Vengo anch'io."])
        let always = ["Vado piano, ma arrivo sempre.", "Un passo tuo, un passo mio."], winter = ["Che freddo! Camminando passa.", "Ti piace la sciarpa?"]
        func touch(_ f: Feast?) -> [String] { SloVoice.touch(f).map { it($0) } }
        XCTAssertEqual(touch(nil), always + winter)
        XCTAssertEqual(touch(.carnival), always + ["Con la maschera non mi riconosce nessuno. Vero?"])
        XCTAssertEqual(touch(.goat), always + ["Anche da capra vado piano lo stesso."])
        XCTAssertEqual(touch(.hearts), always + winter)          // no words of its own at the touch
        for feast in Feast.allCases {
            let line = SloVoice.feast(feast)
            XCTAssertTrue(line.isFeast)
            XCTAssertFalse(line.tellsGoalMinutes)          // the minutes under the road stay (D-076)
            // never taken for the phrase of a situation saved before
            XCTAssertNil(SloVoice.refreshed(line.id, SloDay(steps: 0, goal: 10_000, stepsPerMinute: 100, minuteOfDay: 600), name: nil, address: .neutral))
            for day in 0..<6 { XCTAssertFalse(SloVoice.touched(day: day, feast: feast).isFeast) }
        }
    }
}
