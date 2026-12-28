import XCTest
@testable import StepTellerCore

/// «Anteprima» (T-082, D-093): what is listed and when, the choice that stays, and nothing of it in the store.
final class ComingTests: XCTestCase {
    private let cal: Calendar = { var c = Calendar(identifier: .gregorian); c.timeZone = TimeZone(identifier: "Europe/Rome")!; return c }()
    private func day(_ month: Int, _ day: Int, year: Int = 2027) -> Date { cal.date(from: DateComponents(year: year, month: month, day: day, hour: 10))! }
    private func open(_ saved: String? = nil, testFlight: Bool = true) -> Coming { Coming(saved, isTestFlight: testFlight) }
    private func feasts(_ month: Int, _ d: Int, year: Int = 2027) -> [Feast] { open().items(day(month, d, year: year), calendar: cal).map(\.feast) }

    // MARK: the list

    /// By date; each stays until its last day.
    func testTheListByDate() {
        XCTAssertEqual(feasts(12, 28, year: 2026), [.carnival, .goat, .hearts])
        for (month, d) in [(1, 22), (1, 23), (2, 1), (2, 5), (2, 9)] { XCTAssertEqual(feasts(month, d), [.carnival, .goat, .hearts], "\(month)-\(d)") }
        for d in [10, 14, 20] { XCTAssertEqual(feasts(2, d), [.goat, .hearts], "\(d)") }
        for d in [21, 24] { XCTAssertEqual(feasts(2, d), [.hearts], "\(d)") }
        for (month, d) in [(2, 25), (3, 20), (12, 31)] { XCTAssertEqual(feasts(month, d), [], "\(month)-\(d)") }
    }

    /// The list is the table: every period of every language, once, with its days.
    func testTheListIsTheTable() {
        for language in ["it", "en", "de", "fr", "es", "pt-BR", "ja", "ko", "zh-Hans", "zh-Hant"] {
            for p in Feast.periods(language: language) {
                let items = Coming.all.filter { $0.id == p.id }
                XCTAssertEqual(items.map(\.feast), [p.feast], language)
                XCTAssertEqual(items.map(\.days), [p.days], language)
            }
        }
        XCTAssertEqual(Set(Coming.all.map(\.id)).count, Coming.all.count)
        // «in Chinese and Korean» is written of whatever is not for all the others
        for item in Coming.all where !item.languages.contains("it") { XCTAssertEqual(item.languages, ["zh", "ko"], item.id) }
    }

    func testTheWords() {
        XCTAssertEqual(Coming.all.map { "\($0.title("it")) · \($0.when("it"))" },
                       ["Carnevale a Venezia · dal 23 gennaio al 9 febbraio", "Anno della Capra · dal 5 al 20 febbraio, in cinese e coreano",
                        "San Valentino a Parigi · dal 10 al 24 febbraio"])
        for language in ["en", "fr", "ja", "zh-Hans"] {
            XCTAssertEqual(Coming.all.map { "\($0.title(language)) · \($0.when(language))" },
                           ["Carnival in Venice · January 23 to February 9", "Year of the Goat · February 5 to 20, in Chinese and Korean",
                            "Valentine's Day in Paris · February 10 to 24"], language)
        }
        // the days that change the article
        func when(_ days: ClosedRange<String>) -> String { Coming.Item(id: "", feast: .hearts, days: days, languages: ["it"]).when("it") }
        XCTAssertEqual(when("2027-05-08"..."2027-05-28"), "dall'8 al 28 maggio")
        XCTAssertEqual(when("2027-08-01"..."2027-09-11"), "dal 1° agosto all'11 settembre")
    }

    // MARK: the choice

    /// Off, the app is the one of the store; on, the next one is already chosen.
    func testOnAndOff() {
        var coming = open()
        XCTAssertFalse(coming.isOn)
        XCTAssertNil(coming.feast(day(1, 5), language: "it", calendar: cal))
        XCTAssertNil(coming.due(day(1, 5), language: "it", calendar: cal))
        coming.turn(true)
        XCTAssertEqual(coming.feast(day(1, 5), language: "it", calendar: cal), .carnival)
        coming.turn(false)
        XCTAssertNil(coming.feast(day(1, 5), language: "it", calendar: cal))
    }

    /// The next one is of those this app will show by itself.
    func testTheNextOne() {
        var coming = open()
        coming.turn(true)
        func next(_ month: Int, _ d: Int, _ language: String) -> Feast? { coming.feast(day(month, d), language: language, calendar: cal) }
        XCTAssertEqual([next(1, 5, "it"), next(2, 9, "it"), next(2, 10, "it"), next(2, 24, "it"), next(2, 25, "it")], [.carnival, .carnival, .hearts, .hearts, nil])
        XCTAssertEqual([next(1, 5, "ko"), next(2, 20, "ko"), next(2, 21, "ko"), next(2, 25, "ko")], [.goat, .goat, .hearts, nil])
    }

    /// The one chosen stays after a new launch, until its last day; then the next.
    func testTheChoiceStays() {
        for (chosen, last, then) in [(Feast.carnival, (2, 9), Feast.hearts), (.goat, (2, 20), .hearts), (.hearts, (2, 24), nil)] as [(Feast, (Int, Int), Feast?)] {
            var coming = open()
            coming.turn(true)
            coming.choose(Coming.all.first { $0.feast == chosen }!)
            let again = open(coming.saved)
            XCTAssertEqual(again, coming)
            XCTAssertEqual(again.feast(day(1, 5), language: "it", calendar: cal), chosen)
            XCTAssertEqual(again.feast(day(last.0, last.1), language: "it", calendar: cal), chosen)
            XCTAssertEqual(again.feast(day(last.0, last.1).addingTimeInterval(86_400), language: "it", calendar: cal), then)
            // turned off and on again, the choice is still there
            coming.turn(false)
            coming = open(coming.saved)
            XCTAssertFalse(coming.isOn)
            coming.turn(true)
            XCTAssertEqual(coming.feast(day(1, 5), language: "it", calendar: cal), chosen)
        }
        // nothing saved, or something else: off
        for odd in [nil, "", "1", "1|a", "x|y|z", "1|a|b|c"] { XCTAssertFalse(open(odd).isOn, odd ?? "nil") }
    }

    /// When it is chosen, then at the first opening of every day; also chosen again.
    func testWhatSloSays() {
        var coming = open()
        func due(_ d: Int) -> Feast.Words? { coming.due(day(1, d), language: "it", calendar: cal) }
        coming.turn(true)
        XCTAssertEqual(due(5), .carnival)
        coming.said(day(1, 5), calendar: cal)
        XCTAssertNil(due(5))
        coming = open(coming.saved)
        XCTAssertNil(due(5))
        XCTAssertEqual(due(6), .carnival)
        coming.said(day(1, 6), calendar: cal)
        coming.choose(Coming.all.first { $0.feast == .hearts }!)
        XCTAssertEqual(due(6), .hearts)
    }

    /// Left on until the days come: from the first one Slo says what she says in the store's app, not the same words every day.
    func testWhenItsDaysCome() {
        var coming = open()
        coming.turn(true)
        func speaks(_ month: Int, _ d: Int, _ language: String = "it") -> Bool { coming.speaks(day(month, d), language: language, calendar: cal) }
        XCTAssertTrue(speaks(1, 22))
        coming.said(day(1, 22), calendar: cal)
        XCTAssertTrue(speaks(1, 22))
        for (month, d) in [(1, 23), (2, 6), (2, 9), (2, 10), (2, 24)] { XCTAssertFalse(speaks(month, d), "\(month)-\(d)") }
        // in Korean those days are of the Goat, which is next
        XCTAssertTrue(speaks(1, 23, "ko"))
        XCTAssertFalse(speaks(2, 5, "ko"))
        // in Italian the Goat never comes by itself
        coming.choose(Coming.all.first { $0.feast == .goat }!)
        coming.said(day(2, 5), calendar: cal)
        XCTAssertTrue(speaks(2, 6))
        // chosen in its days, she says it once all the same
        coming.choose(Coming.all.first { $0.feast == .carnival }!)
        XCTAssertTrue(speaks(2, 6))
        coming.said(day(2, 6), calendar: cal)
        XCTAssertFalse(speaks(2, 6))
        coming.turn(false)
        XCTAssertFalse(speaks(1, 22))
    }

    // MARK: never in the store

    /// From TestFlight to the store with everything on: nothing is listed, nothing is shown, and nothing turns on.
    func testNotInTheStore() {
        var tried = open()
        tried.turn(true)
        tried.choose(Coming.all[0])
        XCTAssertNotNil(open(tried.saved).feast(day(1, 5), language: "it", calendar: cal))
        var store = open(tried.saved, testFlight: false)
        XCTAssertEqual(store, open(testFlight: false))
        for _ in 0..<2 {
            XCTAssertFalse(store.isOn)
            XCTAssertEqual(store.items(day(1, 5), calendar: cal), [])
            XCTAssertNil(store.choice(day(1, 5), language: "it", calendar: cal))
            XCTAssertNil(store.feast(day(1, 5), language: "it", calendar: cal))
            XCTAssertNil(store.due(day(1, 5), language: "it", calendar: cal))
            XCTAssertFalse(store.speaks(day(1, 5), language: "it", calendar: cal))
            store.turn(true)
            store.choose(Coming.all[0])
        }
    }

    /// On this phone only: neither among the values of iCloud nor in the Backup. The app writes it, and reads it asking if it is from TestFlight.
    func testItStaysOnThisPhone() throws {
        func code(_ path: String) throws -> String { try String(contentsOf: Catalogs.ios.appendingPathComponent(path), encoding: .utf8) }
        let store = try code("App/StepsStore.swift"), key = "stepteller.slo.coming"
        XCTAssertEqual(store.components(separatedBy: "\"\(key)\"").count, 2)
        XCTAssertTrue(store.contains("Coming(defaults.string(forKey: Keys.coming), isTestFlight: Onboarding.isTestFlight)"))
        XCTAssertTrue(store.contains("defaults.set(coming.saved, forKey: Keys.coming)"))
        for path in ["App/CloudBackup.swift", "Shared/SharedStore.swift", "Sources/StepTellerCore/BackupFile.swift"] {
            XCTAssertFalse(try code(path).lowercased().contains("coming"), path)
        }
    }
}
