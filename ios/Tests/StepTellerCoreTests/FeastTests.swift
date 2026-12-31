import XCTest
@testable import StepTellerCore

/// The feasts of the winter of 2027 (T-078, D-089): who sees which, and what Slo says.
final class FeastTests: XCTestCase {
    private static let west = ["it", "en", "es", "fr", "de", "pt-BR", "ja"], china = ["zh-Hans", "zh-Hant", "zh-Hant-HK", "zh_CN", "zh"], korea = ["ko", "ko-KR"]
    private static let noon: TimeInterval = 43_200

    private func calendar(_ zone: String, _ id: Calendar.Identifier = .gregorian) -> Calendar {
        var c = Calendar(identifier: id)
        c.timeZone = TimeZone(identifier: zone)!
        return c
    }
    private func day(_ month: Int, _ day: Int, _ cal: Calendar, year: Int = 2027) -> Date { cal.date(from: DateComponents(year: year, month: month, day: day))! }
    private func days(_ from: Date, _ count: Int, _ cal: Calendar) -> [Date] { (0..<count).map { cal.date(byAdding: .day, value: $0, to: from)! } }

    /// The table of the task, written here again day by day from the 20th of January to the 28th of February: C carnival, G goat, H hearts.
    private static let table = [("...CCCCCCCCCCCCCCCCCCHHHHHHHHHHHHHHH....", west), ("................GGGGGGGGGGGGGGGG........", china + korea)]
    private static let signs: [Character: Feast] = ["C": .carnival, "G": .goat, "H": .hearts]

    func testEveryDayFromItsFirstMinuteToItsLast() {
        // far east, west, and in between
        for zone in ["Pacific/Kiritimati", "Pacific/Honolulu", "Europe/Rome", "Asia/Seoul"] {
            let cal = calendar(zone)
            for (row, languages) in Self.table {
                XCTAssertEqual(row.count, 40)
                for (start, sign) in zip(days(day(1, 20, cal), 40, cal), row) {
                    let end = cal.date(byAdding: .day, value: 1, to: start)!
                    for moment in [start, start.addingTimeInterval(Self.noon), end.addingTimeInterval(-1)] { for language in languages {
                        XCTAssertEqual(Feast.on(moment, language: language, calendar: cal), Self.signs[sign], "\(moment) \(language) \(zone)")
                    } }
                }
            }
        }
    }

    /// The edges as they are written in the task.
    func testTheEdges() {
        let cal = calendar("Europe/Rome")
        func on(_ month: Int, _ d: Int, _ language: String) -> Feast? { Feast.on(day(month, d, cal), language: language, calendar: cal) }
        for l in Self.west {
            XCTAssertEqual([on(1, 22, l), on(1, 23, l), on(2, 9, l), on(2, 10, l), on(2, 24, l), on(2, 25, l)], [nil, .carnival, .carnival, .hearts, .hearts, nil], l)
        }
        for l in Self.china + Self.korea { XCTAssertEqual([on(1, 23, l), on(2, 4, l), on(2, 5, l), on(2, 20, l), on(2, 21, l)], [nil, nil, .goat, .goat, nil], l) }
    }

    /// The same instant is another day elsewhere: the phone's counts, for the feast and for the phrase.
    func testTheDayIsThePhones() {
        let noon = day(2, 9, calendar("UTC")).addingTimeInterval(Self.noon), east = calendar("Pacific/Kiritimati"), west = calendar("Pacific/Honolulu")
        XCTAssertEqual(Feast.on(noon, language: "it", calendar: east), .hearts)
        XCTAssertEqual(Feast.on(noon, language: "it", calendar: west), .carnival)
        XCTAssertEqual(Feast.Memory().due(noon, language: "it", calendar: east), .hearts)
        XCTAssertEqual(Feast.Memory().due(noon, language: "it", calendar: west), .carnival)
    }

    func testOnlyIn2027() {
        let cal = calendar("Europe/Rome")
        for (language, count) in [("it", 33), ("zh-Hans", 16), ("ko", 16)] {
            // 2026, 2027 and 2028
            let seen = days(day(1, 1, cal, year: 2026), 1_096, cal).filter { Feast.on($0, language: language, calendar: cal) != nil }
            XCTAssertEqual(seen.count, count)
            XCTAssertTrue(seen.allSatisfy { cal.component(.year, from: $0) == 2027 })
        }
    }

    /// A phone that counts the years in another way.
    func testOtherCalendars() {
        let day = day(2, 6, calendar("Asia/Tokyo")).addingTimeInterval(Self.noon)
        for id in [Calendar.Identifier.japanese, .buddhist, .chinese, .islamicUmmAlQura] {
            XCTAssertEqual(Feast.on(day, language: "ja", calendar: calendar("Asia/Tokyo", id)), .carnival)
            XCTAssertEqual(Feast.Memory().due(day, language: "ja", calendar: calendar("Asia/Tokyo", id)), .goat)
        }
    }

    /// The table in every language: days that exist, one feast at a time, at least fifteen days (D-088), something to say from the first day, and
    /// nothing outside.
    func testTheTableIsInOrder() {
        let cal = calendar("UTC"), real = Set(days(day(1, 1, cal), 365, cal).map { DayKey.of($0, calendar: cal) })
        for language in Self.west + Self.china + Self.korea {
            let periods = Feast.periods(language: language)
            for (i, p) in periods.enumerated() {
                let spoken = Set(p.says.keys).union(p.hello.keys)
                XCTAssertTrue(spoken.union([p.days.lowerBound, p.days.upperBound]).isSubset(of: real), "\(language) \(p)")
                XCTAssertTrue(spoken.allSatisfy(p.days.contains), "\(language) \(p)")
                XCTAssertGreaterThanOrEqual(real.filter(p.days.contains).count, 15, "\(language) \(p)")
                XCTAssertNotNil(p.hello(on: p.days.lowerBound), "\(language) \(p)")
                XCTAssertTrue(p.hello.values.allSatisfy { $0.feast == p.feast }, "\(language) \(p)")
                XCTAssertLessThanOrEqual(p.says.count, 3, "\(language) \(p)")
                if i > 0 { XCTAssertLessThan(periods[i - 1].days.upperBound, p.days.lowerBound, language) }
            }
        }
    }

    // MARK: what she says, and when

    /// Whoever opens the app every day from that one to the end of February, twice a day: what she says, by day.
    private func told(from first: (Int, Int), _ language: String, skipping: Set<String> = []) -> [String: Feast.Words] {
        let cal = calendar("Europe/Rome")
        var saved: String?, said: [String: Feast.Words] = [:]
        for start in days(day(first.0, first.1, cal), 60, cal) {
            let key = String(DayKey.of(start, calendar: cal).dropFirst(5))
            guard !skipping.contains(key) else { continue }
            for hour in [9.0, 18.0] {
                let now = start.addingTimeInterval(hour * 3_600)
                var memory = Feast.Memory(saved)          // read again at every launch
                guard let words = memory.due(now, language: language, calendar: cal) else { continue }
                XCTAssertNil(said[key], "twice in a day")
                said[key] = words
                memory.told(words, now, language: language, calendar: cal)
                saved = memory.saved
            }
        }
        return said
    }

    func testWhoOpensItEveryDay() {
        for l in Self.west {
            XCTAssertEqual(told(from: (1, 10), l), ["01-23": .mask, "02-04": .carnival, "02-06": .goat, "02-09": .carnival, "02-10": .hearts, "02-14": .hearts], l)
        }
        for l in Self.china { XCTAssertEqual(told(from: (1, 10), l), ["02-05": .goat, "02-06": .goat], l) }
        for l in Self.korea { XCTAssertEqual(told(from: (1, 10), l), ["02-05": .goat, "02-07": .goat], l) }
    }

    /// The first time with the feast already on, on each of its days.
    func testWhoArrivesInTheMiddle() {
        let hearts: [String: Feast.Words] = ["02-10": .hearts, "02-14": .hearts]
        for d in 24...31 {
            var expected = hearts
            expected["01-\(d)"] = .mask
            expected["02-04"] = .carnival
            expected["02-06"] = .goat
            expected["02-09"] = .carnival
            XCTAssertEqual(told(from: (1, d), "it"), expected, "\(d)")
        }
        let carnival: [Int: [String: Feast.Words]] = [
            1: ["02-01": .mask, "02-04": .carnival, "02-06": .goat, "02-09": .carnival], 3: ["02-03": .mask, "02-04": .carnival, "02-06": .goat, "02-09": .carnival],
            4: ["02-04": .carnival, "02-06": .goat, "02-09": .carnival], 5: ["02-05": .carnival, "02-06": .goat, "02-09": .carnival],
            // on the day of the Goat the hello of Carnival waits for the next
            6: ["02-06": .goat, "02-07": .carnival, "02-09": .carnival], 7: ["02-07": .carnival, "02-09": .carnival],
            8: ["02-08": .carnival, "02-09": .carnival], 9: ["02-09": .carnival]]
        for (d, words) in carnival {
            let expected: [String: Feast.Words] = words.merging(hearts) { a, _ in a }
            XCTAssertEqual(told(from: (2, d), "it"), expected, "\(d)")
        }
        for d in 10...24 {
            var expected: [String: Feast.Words] = ["02-\(d)": .hearts]
            if d < 14 { expected["02-14"] = .hearts }
            XCTAssertEqual(told(from: (2, d), "it"), expected, "\(d)")
        }
        XCTAssertEqual(told(from: (2, 25), "it"), [:])

        for d in 6...20 {
            let key = String(format: "02-%02d", d)
            XCTAssertEqual(told(from: (2, d), "zh-Hans"), [key: .goat], key)
            var korean: [String: Feast.Words] = [key: .goat]
            if d == 6 { korean["02-07"] = .goat }
            XCTAssertEqual(told(from: (2, d), "ko"), korean, key)
        }
        XCTAssertEqual(told(from: (2, 21), "zh-Hant"), [:])
    }

    /// Days without opening the app: the hello waits, a day that counts does not come back.
    func testWhoSkipsSomeDays() {
        XCTAssertEqual(told(from: (1, 10), "it", skipping: ["01-23", "01-24", "02-04", "02-10", "02-14"]),
                       ["01-25": .mask, "02-06": .goat, "02-09": .carnival, "02-11": .hearts])
    }

    /// From Italian to Chinese with Carnival on: another feast, another hello.
    func testAnotherLanguage() {
        let cal = calendar("Europe/Rome")
        var memory = Feast.Memory()
        memory.told(.carnival, day(2, 8, cal), language: "it", calendar: cal)
        XCTAssertNil(memory.due(day(2, 8, cal), language: "zh-Hans", calendar: cal))          // once a day
        XCTAssertEqual(memory.due(day(2, 9, cal), language: "zh-Hans", calendar: cal), .goat)
    }

    func testTheMemoryIsSaved() {
        var memory = Feast.Memory()
        XCTAssertEqual(Feast.Memory(memory.saved), memory)
        let cal = calendar("Europe/Rome")
        memory.told(.mask, day(1, 23, cal), language: "it", calendar: cal)
        XCTAssertEqual(Feast.Memory(memory.saved), memory)
        // what a trial version had saved, or anything else: as new
        for odd in ["2027-02-04", "", "a|b|c"] { XCTAssertEqual(Feast.Memory(odd), Feast.Memory()) }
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
        XCTAssertEqual(Feast.allCases.map { it(SloVoice.feast($0.words).phrase) }, ["È Carnevale: oggi si cammina in maschera.", "Arriva l'anno della Capra. Io resto tartaruga.",
                                                                              "Due passi con chi ti vuole bene? Vengo anch'io."])
        let always = ["Vado piano, ma arrivo sempre.", "Un passo tuo, un passo mio."], winter = ["Che freddo! Camminando passa.", "Ti piace la sciarpa?"]
        func touch(_ f: Feast?) -> [String] { SloVoice.touch(f).map { it($0) } }
        XCTAssertEqual(touch(nil), always + winter)
        XCTAssertEqual(touch(.carnival), always + ["Con la maschera non mi riconosce nessuno. Vero?"])
        XCTAssertEqual(touch(.goat), always + ["Anche da capra vado piano lo stesso."])
        XCTAssertEqual(touch(.hearts), always + winter)          // no words of its own at the touch
        XCTAssertEqual(it(SloVoice.feast(.mask).phrase), "Con la maschera non mi riconosce nessuno. Vero?")
        for words in Feast.Words.allCases {
            let line = SloVoice.feast(words)
            XCTAssertEqual(line.feastWords, words)
            XCTAssertTrue(line.isFeast)
            XCTAssertFalse(line.tellsGoalMinutes)          // the minutes under the road stay (D-076)
            // never taken for the phrase of a situation saved before
            XCTAssertNil(SloVoice.refreshed(line.id, SloDay(steps: 0, goal: 10_000, stepsPerMinute: 100, minuteOfDay: 600), name: nil, address: .neutral))
            // touched, she does not say again what she has just said
            for day in 0..<6 {
                let touched = SloVoice.touched(day: day, feast: words.feast, avoiding: line)
                XCTAssertFalse(touched.isFeast)
                XCTAssertNotEqual(touched.phrase, line.phrase)
            }
        }
    }

    // MARK: the pictures

    /// Every picture the app looks for on a feast is there, in the three lights, and none goes to the widgets: one missing and the app shows the usual
    /// landscape or Slo as always, with nobody noticing.
    func testThePicturesAreThere() throws {
        struct World: Decodable { let planes: [RoadPlane] }
        let road = Catalogs.ios.appendingPathComponent("App/Strada"), lights = ["giorno", "sera", "notte"]
        func isThere(_ path: String) -> Bool { FileManager.default.fileExists(atPath: road.appendingPathComponent(path).path) }
        func there(_ path: String) { XCTAssertTrue(isThere(path), path) }
        let world = try JSONDecoder().decode(World.self, from: Data(contentsOf: road.appendingPathComponent("mondo.json")))
        for (city, monument) in [("venezia", "campanile"), ("muraglia", "vetta"), ("parigi", "torre")] {
            let data = try Data(contentsOf: road.appendingPathComponent("\(city)/piani.json"))
            for picture in try JSONDecoder().decode(Scenery.self, from: data).pictures { there("\(city)/\(picture).webp") }
            // the same reading as the app
            let own = try XCTUnwrap(Scenery.read(data, over: world.planes) { isThere("\(city)/\($0).webp") }, city)
            XCTAssertEqual(own.planes.map(\.name), ["monte", "citta", "case"], city)
            XCTAssertEqual(own.monument?.name, monument)
            XCTAssertFalse(own.train || own.water, city)
            // and nothing else in the folder
            let files = try FileManager.default.contentsOfDirectory(atPath: road.appendingPathComponent(city).path).filter { !$0.hasPrefix(".") }
            XCTAssertEqual(Set(files), Set(own.pictures.map { "\($0).webp" } + ["piani.json"]), city)
        }
        for light in lights {
            for n in 1...3 { there("cade/stella-\(n)_\(light).webp") }
            for n in 1...4 { there("cade/cuore-\(n)_\(light).webp") }
            for pose in ["ferma", "cammina", "dorme", "felice", "esulta", "saluta"] { for wear in ["mascherina", "cappuccio"] { there("slo/\(pose)_\(light)_\(wear).webp") } }
        }
        let widgets = try FileManager.default.contentsOfDirectory(atPath: Catalogs.ios.appendingPathComponent("Shared/Mondo/slo").path)
        XCTAssertEqual(widgets.filter { $0.contains("mascherina") || $0.contains("cappuccio") }, [])
    }
}
