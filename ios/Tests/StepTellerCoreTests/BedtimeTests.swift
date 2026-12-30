import XCTest
@testable import StepTellerCore

/// Slo's night in her shell (T-085, D-094, D-098): when she lies down, sleeps and gets up, and what is remembered of it.
final class BedtimeTests: XCTestCase {
    private let cal: Calendar = { var c = Calendar(identifier: .gregorian); c.timeZone = TimeZone(identifier: "Europe/Rome")!; return c }()
    private func at(_ month: Int, _ d: Int, _ hour: Int, _ minute: Int = 0, year: Int = 2027) -> Date {
        cal.date(from: DateComponents(year: year, month: month, day: d, hour: hour, minute: minute))!
    }
    private func act(_ b: Bedtime, _ date: Date, done: Bool = false, data: Bool = true, fireworks: Bool = false) -> Bedtime.Act {
        b.act(date, done: done, hasData: data, fireworks: fireworks, calendar: cal)
    }

    /// Never seen yet: every hour of a day, without the goal and with it.
    func testTheHours() {
        let new = Bedtime()
        for m in 0..<24 * 60 {
            let date = at(1, 14, m / 60, m % 60)
            for done in [false, true] {
                let bed = done ? 20 * 60 + 30 : 22 * 60
                XCTAssertEqual(act(new, date, done: done), m < 390 || m >= bed ? .liesDown : m < 720 ? .getsUp : .awake, "\(m) \(done)")
            }
            // without the steps of Health she is awake, and so under the fireworks of «Anteprima»
            XCTAssertEqual(act(new, date, data: false), .awake)
            XCTAssertEqual(act(new, date, fireworks: true), .awake)
        }
    }

    /// A whole night, opening the app at every hour: she lies down once and gets up once.
    func testOnceANight() {
        var bed = Bedtime(), seen: [String] = []
        for h in 0..<72 {
            let date = cal.date(byAdding: .hour, value: h, to: at(1, 14, 12))!
            let now = act(bed, date)
            if now == .liesDown { bed.liesDown(date, calendar: cal) }
            if now == .getsUp { bed.getsUp(date, calendar: cal) }
            if now == .liesDown || now == .getsUp { seen.append("\(now) \(DayKey.of(date, calendar: cal)) \(cal.component(.hour, from: date))") }
            // kept
            XCTAssertEqual(Bedtime(bed.saved), bed)
        }
        XCTAssertEqual(seen, ["liesDown 2027-01-14 22", "getsUp 2027-01-15 7", "liesDown 2027-01-15 22", "getsUp 2027-01-16 7", "liesDown 2027-01-16 22", "getsUp 2027-01-17 7"])
    }

    /// The night has the date of its evening.
    func testTheNightOfTheDayBefore() {
        var bed = Bedtime()
        bed.liesDown(at(1, 4, 22, 5), calendar: cal)
        XCTAssertEqual(bed.night, "2027-01-04")
        XCTAssertEqual([at(1, 4, 23, 59), at(1, 5, 0), at(1, 5, 1), at(1, 5, 6, 29)].map { act(bed, $0) }, Array(repeating: .asleep, count: 4))
        XCTAssertEqual(act(bed, at(1, 5, 6, 30)), .getsUp)
        XCTAssertEqual(act(bed, at(1, 5, 22)), .liesDown)
        // seen for the first time at one in the morning of the 5th: still the night of the 4th
        var late = Bedtime()
        late.liesDown(at(1, 5, 1), calendar: cal)
        XCTAssertEqual(late, bed)
        // the first of the month, and of the year
        bed.liesDown(at(3, 1, 2), calendar: cal)
        XCTAssertEqual(bed.night, "2027-02-28")
        bed.liesDown(at(1, 1, 3), calendar: cal)
        XCTAssertEqual(bed.night, "2026-12-31")
    }

    /// The goal lets her go to bed earlier; raised afterwards, she is up again until ten.
    func testWithTheGoal() {
        var bed = Bedtime()
        XCTAssertEqual([act(bed, at(1, 14, 20, 29), done: true), act(bed, at(1, 14, 20, 30), done: true), act(bed, at(1, 14, 20, 30))], [.awake, .liesDown, .awake])
        bed.liesDown(at(1, 14, 20, 30), calendar: cal)
        XCTAssertEqual([act(bed, at(1, 14, 21), done: true), act(bed, at(1, 14, 21)), act(bed, at(1, 14, 22))], [.asleep, .awake, .asleep])
    }

    /// In the afternoon there is nothing to watch; before half past six it is not the morning.
    func testTheMorning() {
        var bed = Bedtime()
        bed.getsUp(at(1, 15, 1), calendar: cal)
        XCTAssertEqual(bed, Bedtime())
        XCTAssertEqual([act(bed, at(1, 15, 11, 59)), act(bed, at(1, 15, 12))], [.getsUp, .awake])
        bed.getsUp(at(1, 15, 9), calendar: cal)
        XCTAssertEqual([act(bed, at(1, 15, 9, 1)), act(bed, at(1, 16, 9))], [.awake, .getsUp])
    }

    /// The last night of the year she is up from the evening to three, then she lies down; the night before is like the others.
    func testNewYear() {
        let bed = Bedtime()
        for date in [at(12, 31, 20, 45, year: 2026), at(12, 31, 22, year: 2026), at(12, 31, 23, 59, year: 2026), at(1, 1, 0), at(1, 1, 2, 59)] {
            XCTAssertEqual(act(bed, date, done: true), .awake, "\(date)")
        }
        XCTAssertEqual([act(bed, at(1, 1, 3)), act(bed, at(1, 1, 6, 29)), act(bed, at(1, 1, 9)), act(bed, at(1, 1, 22))], [.liesDown, .liesDown, .getsUp, .liesDown])
        XCTAssertEqual([act(bed, at(12, 31, 1, year: 2026)), act(bed, at(12, 31, 9, year: 2026)), act(bed, at(12, 31, 15, year: 2026))], [.liesDown, .getsUp, .awake])
        XCTAssertFalse(Bedtime.staysUp(at(12, 31, 6, 29, year: 2026), calendar: cal))
        XCTAssertTrue(Bedtime.staysUp(at(12, 31, 6, 30, year: 2026), calendar: cal))
    }

    /// The hours are those of the place, the days Gregorian also where the phone counts them otherwise.
    func testOtherCalendars() {
        var buddhist = Calendar(identifier: .buddhist), bed = Bedtime()
        buddhist.timeZone = TimeZone(identifier: "Asia/Bangkok")!
        // 22:30 in Bangkok, 16:30 in Rome
        let date = at(1, 14, 16, 30)
        XCTAssertEqual(bed.act(date, done: false, hasData: true, calendar: buddhist), .liesDown)
        XCTAssertEqual(act(bed, date), .awake)
        bed.liesDown(date, calendar: buddhist)
        XCTAssertEqual(bed.saved, "2027-01-14|")
    }

    func testWhatIsSaved() {
        for odd in [nil, "", "a", "a|b|c"] { XCTAssertEqual(Bedtime(odd), Bedtime(), odd ?? "nil") }
        XCTAssertEqual(Bedtime("2027-01-14|2027-01-15").saved, "2027-01-14|2027-01-15")
    }

    /// On this phone only: neither among the values of iCloud nor in the Backup; and the widgets do not ask.
    func testItStaysOnThisPhone() throws {
        func code(_ path: String) throws -> String { try String(contentsOf: Catalogs.ios.appendingPathComponent(path), encoding: .utf8) }
        XCTAssertEqual(try code("App/StepsStore.swift").components(separatedBy: "\"stepteller.slo.bed\"").count, 2)
        for path in ["App/CloudBackup.swift", "Shared/SharedStore.swift", "Sources/StepTellerCore/BackupFile.swift"] {
            XCTAssertFalse(try code(path).contains("slo.bed"), path)
            XCTAssertFalse(try code(path).contains("Keys.bed"), path)
        }
        let files = FileManager.default.enumerator(at: Catalogs.ios, includingPropertiesForKeys: nil)!.compactMap { $0 as? URL }
            .filter { $0.pathExtension == "swift" && ["Shared", "LiveActivity"].contains($0.deletingLastPathComponent().lastPathComponent) }
        XCTAssertGreaterThan(files.count, 5)
        for file in files {
            let text = try String(contentsOf: file, encoding: .utf8)
            XCTAssertFalse(text.contains("Bedtime") || text.contains("SloDay.sleeps"), file.lastPathComponent)
        }
    }
}
