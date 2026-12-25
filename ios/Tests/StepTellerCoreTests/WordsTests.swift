import XCTest
@testable import StepTellerCore

/// «Obiettivo», never «bandierina» nor «tappa» (D-067, T-042-testi.md).
final class WordsTests: XCTestCase {
    func testLastScreenOfTheFirstLaunch() {
        let ahead = "L'obiettivo di oggi è a 9.000 passi. Io sono già sulla strada."
        // 0: also not known yet
        for steps in [0, 2_250, 6_750, 8_999] { XCTAssertEqual(it(SloVoice.readyRoad(goal: 9_000, steps: steps)), ahead) }
        for steps in [9_000, 9_200] {
            XCTAssertEqual(it(SloVoice.readyRoad(goal: 9_000, steps: steps)), "L'obiettivo di oggi è già raggiunto. Ti aspetto al traguardo.")
        }
    }

    func testNewPhrases() {
        func day(_ steps: Int) -> SloDay { SloDay(steps: steps, goal: 10_000, stepsPerMinute: 100, minuteOfDay: 15 * 60) }
        XCTAssertEqual(SloVoice.lines(day(10_600), name: nil, address: .neutral).map { it($0) }, ["*600* passi in più. Ehi, aspettami!"])
        XCTAssertEqual(it(SloVoice.flagShout), "Obiettivo!")
        let plan = Plan(goal: 10_000, steps: 7_200, speed: 8.3)
        XCTAssertEqual(it(HomeTexts.left(plan)), "19 min all'obiettivo")
        XCTAssertEqual(it(HomeTexts.spoken(plan)), "7.200 passi su 10.000, 19 minuti all'obiettivo")
        XCTAssertEqual(it(HomeTexts.spoken(Plan(goal: 10_000, steps: 9_999, speed: 4))), "9.999 passi su 10.000, 1 minuto all'obiettivo")
        XCTAssertTrue(it(HomeTexts.spoken(Plan(goal: 10_000, steps: 1, speed: 4))).hasPrefix("1 passo su 10.000, "))
        XCTAssertEqual(it(HomeTexts.spoken(Plan(goal: 10_000, steps: 11_000, speed: 4))), "11.000 passi su 10.000, obiettivo raggiunto")
        XCTAssertEqual([0, 1, 2].map { it(HomeTexts.word($0)) }, ["passi", "passo", "passi"])
        XCTAssertEqual(it(HomeTexts.walk(plan)), "19 minuti di camminata all'obiettivo")
        XCTAssertEqual(it(HomeTexts.walk(Plan(goal: 10_000, steps: 9_999, speed: 4))), "1 minuto di camminata all'obiettivo")
        XCTAssertEqual(it(HomeTexts.walk(Plan(goal: 10_000, steps: 11_000, speed: 4))), "Obiettivo raggiunto!")
        XCTAssertEqual([it(HomeTexts.goal(9_000)), it(HomeTexts.back), it(HomeTexts.ahead), it(HomeTexts.done)], ["su 9.000", "Torna da Slo", "Guarda avanti", "Obiettivo raggiunto!"])
        XCTAssertEqual(plain(SloVoice.historyDay(.text("Sabato"), steps: 11_000, goal: 10_000, status: .reached, isToday: false)), "Sabato: 11.000 passi. Obiettivo raggiunto!")
        XCTAssertEqual(it(SloVoice.reminder(.generic)), ReminderContent(title: "Quanto manca all'obiettivo?", body: "Vieni a vedere."))
        XCTAssertEqual(it(SloVoice.goalNotice), ReminderContent(title: "Obiettivo raggiunto!", body: "Vieni a festeggiare con me."))
        XCTAssertEqual(it(SloVoice.event(StreakEvent(kind: .goalReached, day: "2026-12-23", streak: 3, jolly: 0), steps: 10_240)),
                       ReminderContent(title: "Obiettivo raggiunto!", body: "10.240 passi. Vieni a festeggiare con me."))
    }

    /// The only line of the widgets: also when the difference is more than the steps still to do.
    func testWidgetLine() {
        func line(_ steps: Int, _ standing: Usual.Standing?) -> String? { HomeTexts.widgetLine(Plan(goal: 10_000, steps: steps, speed: 4), standing).map { it($0) } }
        XCTAssertEqual([line(328, .behind(2_300)), line(9_500, .behind(1_200)), line(6_240, .ahead(800)), line(3_465, .level), line(3_465, nil)],
                       ["2.300 meno del solito", "1.200 meno del solito", "800 più del solito", "Come al solito", nil])
        for standing in [nil, Usual.Standing.level, .behind(600)] { XCTAssertEqual(line(10_000, standing), "Obiettivo raggiunto!") }
    }

    /// Notifications already waiting, written by the first builds of 2.0.
    func testWaitingNotificationsGetTheNewWords() {
        let generic = it(SloVoice.reminder(.generic))
        func renewed(_ title: String, _ body: String) -> ReminderContent? { OldVoicePlan.renewed(ReminderContent(title: title, body: body), generic: generic) }
        XCTAssertEqual(renewed("Bandierina presa!", "10.240 passi. Vieni a festeggiare con me."),
                       ReminderContent(title: "Obiettivo raggiunto!", body: "10.240 passi. Vieni a festeggiare con me."))
        XCTAssertEqual(renewed("Due passi insieme?", "Quanto manca alla bandierina? Vieni a vedere."), generic)
        XCTAssertEqual(renewed("Due passi insieme?", "Quanto manca all'obiettivo? Vieni a vedere."), generic)
        XCTAssertNil(renewed(generic.title, generic.body))
    }

    /// No text of the app, the widgets and the notifications: read from the code, comments aside.
    func testNoOldWordAnywhere() throws {
        let ios = URL(fileURLWithPath: #filePath).deletingLastPathComponent().deletingLastPathComponent().deletingLastPathComponent()
        let old = try NSRegularExpression(pattern: "bandierin|\\btapp[ae]\\b", options: .caseInsensitive)
        for folder in ["App", "Shared", "LiveActivity", "Sources"] {
            var read = 0
            let files = try XCTUnwrap(FileManager.default.enumerator(at: ios.appendingPathComponent(folder), includingPropertiesForKeys: nil))
            for case let file as URL in files where ["swift", "xcstrings", "strings", "plist"].contains(file.pathExtension) {
                // the one place that knows the old words, to replace them
                if file.lastPathComponent == "OldVoicePlan.swift" { continue }
                read += 1
                for (n, line) in try String(contentsOf: file, encoding: .utf8).components(separatedBy: "\n").enumerated() {
                    let code = file.pathExtension == "swift" ? line.components(separatedBy: "// ")[0].components(separatedBy: "///")[0] : line
                    XCTAssertNil(old.firstMatch(in: code, range: NSRange(code.startIndex..., in: code)), "\(file.lastPathComponent):\(n + 1)")
                }
            }
            XCTAssertGreaterThan(read, folder == "LiveActivity" ? 0 : 5, folder)
        }
    }
}
