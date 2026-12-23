import XCTest
@testable import StepTellerCore

/// «Obiettivo», never «bandierina» nor «tappa» (D-067, T-042-testi.md).
final class WordsTests: XCTestCase {
    func testLastScreenOfTheFirstLaunch() {
        let ahead = "L'obiettivo di oggi è a 9.000 passi. Io sono già sulla strada."
        // 0: also not known yet
        for steps in [0, 2_250, 6_750, 8_999] { XCTAssertEqual(SloVoice.readyRoad(goal: 9_000, steps: steps), ahead) }
        for steps in [9_000, 9_200] {
            XCTAssertEqual(SloVoice.readyRoad(goal: 9_000, steps: steps), "L'obiettivo di oggi è già raggiunto. Ti aspetto al traguardo.")
        }
    }

    func testNewPhrases() {
        func day(_ steps: Int) -> SloDay { SloDay(steps: steps, goal: 10_000, stepsPerMinute: 100, minuteOfDay: 15 * 60) }
        XCTAssertEqual(SloVoice.lines(day(10_600), name: nil, address: .neutral), ["*600* passi in più. Ehi, aspettami!"])
        XCTAssertEqual(SloVoice.flagShout, "Obiettivo!")
        XCTAssertEqual(HomeTexts.left("38"), "38 min all'obiettivo")
        XCTAssertEqual(SloVoice.historyDay(name: "Sabato", steps: 11_000, goal: 10_000, status: .reached, isToday: false).plain, "Sabato: 11.000 passi. Obiettivo raggiunto!")
        XCTAssertEqual(SloVoice.reminder(.generic), ReminderContent(title: "Quanto manca all'obiettivo?", body: "Vieni a vedere."))
        XCTAssertEqual(SloVoice.event(StreakEvent(kind: .goalReached, day: "2026-12-23", streak: 3, jolly: 0), steps: 10_240),
                       ReminderContent(title: "Obiettivo raggiunto!", body: "10.240 passi. Vieni a festeggiare con me."))
    }

    /// Notifications already waiting, written by the first builds of 2.0.
    func testWaitingNotificationsGetTheNewWords() {
        XCTAssertEqual(OldVoicePlan.renewed(ReminderContent(title: "Bandierina presa!", body: "10.240 passi. Vieni a festeggiare con me.")),
                       ReminderContent(title: "Obiettivo raggiunto!", body: "10.240 passi. Vieni a festeggiare con me."))
        XCTAssertEqual(OldVoicePlan.renewed(ReminderContent(title: "Due passi insieme?", body: "Quanto manca alla bandierina? Vieni a vedere.")),
                       SloVoice.reminder(.generic))
        XCTAssertEqual(OldVoicePlan.renewed(ReminderContent(title: "Due passi insieme?", body: "Quanto manca all'obiettivo? Vieni a vedere.")),
                       SloVoice.reminder(.generic))
        XCTAssertNil(OldVoicePlan.renewed(SloVoice.reminder(.generic)))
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
