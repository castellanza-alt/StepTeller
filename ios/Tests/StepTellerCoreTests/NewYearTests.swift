import XCTest
@testable import StepTellerCore

/// New Year's Eve (T-086): when the sky is lit and until when the year can be read, what Slo says, and the numbers of the year.
final class NewYearTests: XCTestCase {
    private let cal: Calendar = { var c = Calendar(identifier: .gregorian); c.timeZone = TimeZone(identifier: "Europe/Rome")!; return c }()
    private func at(_ year: Int, _ month: Int, _ day: Int, _ hour: Int = 12, _ minute: Int = 0, _ second: Int = 0) -> Date {
        cal.date(from: DateComponents(year: year, month: month, day: day, hour: hour, minute: minute, second: second))!
    }

    // MARK: the hours

    func testTheNightOfTheFireworks() {
        func night(_ date: Date) -> NewYear? { NewYear.night(date, calendar: cal) }
        for year in [2026, 2027, 2031] {
            let eve = NewYear(ending: year, begun: false), day = NewYear(ending: year, begun: true)
            XCTAssertNil(night(at(year, 12, 31, 20, 59, 59)))
            XCTAssertEqual(night(at(year, 12, 31, 21)), eve)
            XCTAssertEqual(night(at(year, 12, 31, 23, 59, 59)), eve)
            XCTAssertEqual(night(at(year + 1, 1, 1, 0)), day)
            XCTAssertEqual(night(at(year + 1, 1, 1, 2, 59, 59)), day)
            XCTAssertNil(night(at(year + 1, 1, 1, 3)))
        }
        for other in [at(2026, 12, 30, 22), at(2027, 1, 1, 21), at(2027, 1, 2, 1), at(2026, 11, 30, 23), at(2026, 1, 31, 22)] { XCTAssertNil(night(other)) }
    }

    func testTheDaysOfTheRecap() {
        func recap(_ date: Date) -> Int? { NewYear.recap(date, calendar: cal)?.ending }
        XCTAssertNil(recap(at(2026, 12, 31, 20, 59)))
        for date in [at(2026, 12, 31, 21), at(2027, 1, 1), at(2027, 1, 1, 3, 1), at(2027, 1, 6, 23, 59, 59)] { XCTAssertEqual(recap(date), 2026) }
        XCTAssertNil(recap(at(2027, 1, 7)))
        XCTAssertNil(recap(at(2027, 6, 1)))
        // the year after, by itself
        XCTAssertEqual(recap(at(2028, 1, 3)), 2027)
    }

    /// The phone may count the years in another way: the days are the same.
    func testWhateverTheCalendarOfThePhone() {
        for id in [Calendar.Identifier.buddhist, .japanese, .islamicUmmAlQura, .hebrew, .chinese] {
            var other = Calendar(identifier: id)
            other.timeZone = cal.timeZone
            XCTAssertEqual(NewYear.night(at(2026, 12, 31, 21), calendar: other), NewYear(ending: 2026, begun: false), "\(id)")
            XCTAssertEqual(NewYear.recap(at(2027, 1, 6, 23), calendar: other), NewYear(ending: 2026, begun: true), "\(id)")
        }
        // the hours are of the place where the phone is
        var tokyo = cal
        tokyo.timeZone = TimeZone(identifier: "Asia/Tokyo")!
        XCTAssertEqual(NewYear.night(at(2026, 12, 31, 16), calendar: tokyo), NewYear(ending: 2026, begun: true))
        XCTAssertNil(NewYear.night(at(2026, 12, 31, 21), calendar: tokyo))
    }

    // MARK: Slo

    /// Awake all 31 December, and only then: any other day she goes to bed as in the widgets, which ask `sleeps`.
    func testSheStaysUp() {
        func up(_ date: Date) -> Bool { NewYear.staysUp(date, calendar: cal) }
        for date in [at(2026, 12, 31, 20, 30), at(2026, 12, 31, 22, 30), at(2026, 12, 31, 23, 59), at(2027, 1, 1, 2, 59)] { XCTAssertTrue(up(date)) }
        for date in [at(2026, 12, 30, 23, 59), at(2027, 1, 1, 3), at(2027, 1, 1, 22)] { XCTAssertFalse(up(date)) }
        XCTAssertTrue(SloDay.sleeps(minuteOfDay: 22 * 60, done: false))
        func situation(_ hour: Int, _ minute: Int, _ steps: Int, up: Bool) -> SloSituation {
            SloDay(steps: steps, goal: 10_000, stepsPerMinute: 100, minuteOfDay: hour * 60 + minute, staysUp: up).situation
        }
        XCTAssertEqual(situation(20, 45, 10_100, up: true), .done)
        XCTAssertEqual(situation(20, 45, 10_100, up: false), .night)
        XCTAssertEqual(situation(20, 45, 4_000, up: true), situation(20, 45, 4_000, up: false))
    }

    /// Until ten she still pushes who has not got there; then the words are those of the night.
    func testTheGreetingStays() {
        func greets(_ hour: Int, _ steps: Int, data: Bool = true) -> Bool {
            SloVoice.greets(SloDay(steps: steps, goal: 10_000, stepsPerMinute: 100, minuteOfDay: hour * 60, streak: 4, willBreak: true, hasData: data, staysUp: true))
        }
        XCTAssertFalse(greets(21, 4_000)); XCTAssertFalse(greets(21, 9_000))
        XCTAssertTrue(greets(21, 12_000)); XCTAssertTrue(greets(22, 4_000)); XCTAssertTrue(greets(23, 12_000)); XCTAssertTrue(greets(1, 0))
        XCTAssertFalse(greets(23, 0, data: false))
    }

    func testTheWords() {
        let eve = NewYear(ending: 2026, begun: false), day = NewYear(ending: 2026, begun: true)
        XCTAssertEqual([eve.greeting, day.greeting, eve.offer, day.offer, day.title].map { plain($0) },
                       ["È l'ultima sera del 2026. Guarda che cielo!", "Buon 2027! Si riparte da zero passi.", "Ho ripercorso tutto il tuo 2026. Vuoi vedere?",
                        "Ho ripercorso tutto il tuo 2026. Vuoi vedere?", "Il tuo 2026"])
        for line in [SloVoice.greeting(eve), SloVoice.greeting(day), SloVoice.offer(eve)] { XCTAssertTrue(line.isNews); XCTAssertFalse(line.isFeast) }
        // at midnight the words change, and the bubble with them
        XCTAssertNotEqual(SloVoice.greeting(eve).id, SloVoice.greeting(day).id)
        XCTAssertFalse(SloVoice.touched(day: 0).isNews)
        XCTAssertTrue(SloVoice.feast(.goat).isNews)
    }

    /// The offer is made once a year.
    func testTheOffer() {
        var memory = NewYear.Memory()
        let new = NewYear(ending: 2026, begun: false), after = NewYear(ending: 2026, begun: true)
        XCTAssertTrue(memory.offers(new, at(2026, 12, 31, 21), calendar: cal))
        memory.told(new, at(2026, 12, 31, 21), calendar: cal)
        memory = NewYear.Memory(memory.saved)
        XCTAssertFalse(memory.offers(after, at(2027, 1, 1), calendar: cal))
        XCTAssertFalse(memory.offers(after, at(2027, 1, 6), calendar: cal))
        XCTAssertTrue(memory.offers(NewYear(ending: 2027, begun: false), at(2027, 12, 31, 21), calendar: cal))
        // for «Anteprima», before its evening: that day no more, then once by itself
        var tried = NewYear.Memory()
        tried.told(nil, at(2026, 12, 31, 10), calendar: cal)
        XCTAssertFalse(tried.offers(new, at(2026, 12, 31, 21), calendar: cal))
        XCTAssertTrue(tried.offers(after, at(2027, 1, 1), calendar: cal))
        for odd in ["", "a", "a|b", "1|2|3"] { XCTAssertTrue(NewYear.Memory(odd).offers(new, at(2026, 12, 31, 21), calendar: cal), odd) }
    }

    // MARK: the numbers

    private func stats(_ days: [(Date, Int)], now: Date, km: Double = 0.00075, calendar: Calendar? = nil) -> HistoryStats {
        HistoryStats(records: days.map { DayRecord(day: $0.0, steps: $0.1, km: Double($0.1) * km) }, goals: GoalHistory(), now: now, calendar: calendar ?? cal)
    }
    /// Every day of the year, and some of the ones around it.
    private func year(_ year: Int, _ steps: (Int) -> Int) -> [(Date, Int)] {
        (-40..<400).map { n in (cal.date(byAdding: .day, value: n, to: at(year, 1, 1, 0))!, n < 0 || n >= 365 ? 50_000 : steps(n)) }
    }

    /// The same total as the History, that day and the days after.
    func testTheTotalIsTheOneOfTheHistory() throws {
        var random = SystemRandomNumberGenerator()
        let days = year(2026) { _ in Int.random(in: 0...20_000, using: &random) }
        for (now, offset) in [(at(2026, 12, 31, 21), 0), (at(2027, 1, 1, 1), 1), (at(2027, 1, 6, 23), 1)] {
            let stats = stats(days.filter { $0.0 <= now }, now: now), recap = try XCTUnwrap(YearRecap(stats, year: 2026, goal: 10_000)), history = stats.summary(.year, offset: offset)
            XCTAssertEqual(stats.title(.year, offset: offset), "2026")
            XCTAssertEqual(recap.steps, history.steps)
            XCTAssertEqual(try XCTUnwrap(recap.km), history.km, accuracy: 1e-6)
            XCTAssertEqual(recap.months, stats.bars(.year, offset: offset).map(\.steps))
            XCTAssertEqual(recap.months.reduce(0, +), recap.steps)
        }
    }

    func testTheBestOnes() throws {
        let recap = try XCTUnwrap(YearRecap(stats(year(2026) { $0 == 163 ? 31_000 : $0 % 2 == 0 ? 8_000 : 4_000 }, now: at(2027, 1, 2)), year: 2026, goal: 8_000))
        XCTAssertEqual(DayKey.of(recap.day.date, calendar: cal), "2026-06-13")
        XCTAssertEqual(recap.day.steps, 31_000)
        XCTAssertEqual(try XCTUnwrap(recap.month).date, at(2026, 6, 1, 0))
        XCTAssertEqual(recap.month?.steps, recap.months[5])
        XCTAssertEqual(recap.goalDays, 184)
        XCTAssertTrue(recap.hasOthers)
        // of two alike, the first
        let flat = try XCTUnwrap(YearRecap(stats(year(2026) { _ in 9_000 }, now: at(2027, 1, 2)), year: 2026, goal: 9_000))
        XCTAssertEqual(flat.day.date, at(2026, 1, 1, 0))
        XCTAssertEqual(flat.month?.date, at(2026, 1, 1, 0))
        XCTAssertEqual(flat.goalDays, 365)
        XCTAssertFalse(flat.hasOthers)
    }

    func testTooFewDays() {
        func recap(_ walked: Int) -> YearRecap? { YearRecap(stats(year(2026) { $0 >= 100 && $0 < 100 + walked ? 6_000 : 0 }, now: at(2027, 1, 1)), year: 2026, goal: 5_000) }
        XCTAssertNil(recap(29))
        XCTAssertNotNil(recap(30))
        XCTAssertNil(YearRecap(stats([], now: at(2026, 12, 31, 21)), year: 2026, goal: 5_000))
        // the days before and after do not count
        XCTAssertEqual(recap(30)?.steps, 180_000)
        // every day walked has the goal, but the others are those of the whole year (Director)
        XCTAssertEqual(recap(30)?.hasOthers, true)
    }

    func testWithoutTwoMonths() throws {
        let one = try XCTUnwrap(YearRecap(stats(year(2026) { $0 < 31 ? 6_000 : 0 }, now: at(2027, 1, 1)), year: 2026, goal: 5_000))
        XCTAssertNil(one.month)
        XCTAssertEqual(one.panels, [.cover, .total, .day, .goal])
        let two = try XCTUnwrap(YearRecap(stats(year(2026) { $0 < 32 ? 6_000 : 0 }, now: at(2027, 1, 1)), year: 2026, goal: 5_000))
        XCTAssertEqual(two.panels, YearRecap.Panel.allCases)
    }

    private func walked(km: Double) throws -> YearRecap {
        try XCTUnwrap(YearRecap(stats(year(2026) { $0 < 100 ? 1_000 : 0 }, now: at(2027, 1, 1), km: km / 100_000), year: 2026, goal: 5_000))
    }
    private func total(_ recap: YearRecap, _ distance: String?) -> [String?] {
        let words = recap.words(.total, distance: distance, monthName: "", dayName: "")
        return [words.text.map { plain($0) }, words.slo.map { plain($0) }]
    }
    func testDistanceAndMarathons() throws {
        let medal = "Nessuno ti ha dato la medaglia? Te la do io."
        XCTAssertNil(try walked(km: 0).km)
        XCTAssertEqual(total(try walked(km: 0), nil), [nil, nil])
        XCTAssertEqual(try walked(km: 42.1).marathons, 0)
        XCTAssertEqual(total(try walked(km: 42.1), "42,1 km"), ["Sono 42,1 km.", nil])
        XCTAssertEqual(total(try walked(km: 42.2), "42,2 km"), ["Sono 42,2 km: più o meno una maratona.", medal])
        XCTAssertEqual(total(try walked(km: 63), "63 km"), ["Sono 63 km: più o meno una maratona.", medal])
        XCTAssertEqual(total(try walked(km: 2_400), "2.400 km"), ["Sono 2.400 km: più o meno 57 maratone.", medal])
    }

    func testTheDaysWithTheGoal() throws {
        func words(_ days: Int, goal: Int = 7_000) throws -> [String?] {
            let recap = try XCTUnwrap(YearRecap(stats(year(2026) { $0 < days ? 7_000 : 3_000 }, now: at(2027, 1, 1)), year: 2026, goal: goal))
            XCTAssertEqual(plain(recap.end), "E nel 2027 si riparte. Un passo alla volta.")
            let words = recap.words(.goal, distance: nil, monthName: "", dayName: "")
            return [words.text.map { plain($0) }, words.slo.map { plain($0) }]
        }
        XCTAssertEqual(try words(180), ["180 giorni con almeno 7.000 passi.", "Gli altri restano tra noi."])
        XCTAssertEqual(try words(1), ["Un giorno con almeno 7.000 passi.", "Gli altri restano tra noi."])
        XCTAssertEqual(try words(363), ["363 giorni con almeno 7.000 passi.", "Gli altri restano tra noi."])
        XCTAssertEqual(try words(364), ["364 giorni con almeno 7.000 passi.", nil])
        XCTAssertEqual(try words(365), ["365 giorni con almeno 7.000 passi.", nil])
        XCTAssertEqual(try words(0), [nil, nil])
        XCTAssertEqual(try words(180, goal: 0), [nil, nil])
    }

    /// The months are the Gregorian ones, as the year.
    func testTheYearOnAnotherCalendar() throws {
        let days = year(2026) { 1_000 + $0 }
        var buddhist = Calendar(identifier: .buddhist)
        buddhist.timeZone = cal.timeZone
        XCTAssertEqual(YearRecap(stats(days, now: at(2027, 1, 1), calendar: buddhist), year: 2026, goal: 1_200), YearRecap(stats(days, now: at(2027, 1, 1)), year: 2026, goal: 1_200))
    }
}
