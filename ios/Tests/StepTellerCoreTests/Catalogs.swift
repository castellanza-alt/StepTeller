import Foundation
import XCTest
@testable import StepTellerCore

/// The catalogs of the app as the tests read them, on Linux too: what iOS does with a `Phrase`, done strictly.
struct Catalogs: Sendable {
    static let ios = URL(fileURLWithPath: #filePath).deletingLastPathComponent().deletingLastPathComponent().deletingLastPathComponent()
    static let languages = ["it", "en", "es", "fr", "de", "pt-BR", "ja", "ko", "zh-Hans", "zh-Hant"]
    static let shared = try! Catalogs()

    struct Unit: Decodable, Sendable { let state, value: String }
    struct Text: Decodable, Sendable {
        struct Sub: Decodable, Sendable {
            struct Variations: Decodable, Sendable { let plural: [String: Text] }
            let argNum: Int, formatSpecifier: String, variations: Variations
        }
        let stringUnit: Unit
        let substitutions: [String: Sub]?
        /// The sentence, or its plural forms.
        var forms: [String: String] { substitutions?["n"]?.variations.plural.mapValues(\.stringUnit.value) ?? ["": stringUnit.value] }
    }
    private struct File: Decodable {
        struct Entry: Decodable { let localizations: [String: Text] }
        let strings: [String: Entry]
    }

    /// Table, key, language.
    let texts: [String: [String: [String: Text]]]

    init() throws {
        let paths = ["Localizable": "App/Localizable.xcstrings", "Widget": "Shared/Widget.xcstrings",
                     "App": "App/InfoPlist.xcstrings", "Extension": "LiveActivity/InfoPlist.xcstrings"]
        texts = try paths.mapValues {
            try JSONDecoder().decode(File.self, from: Data(contentsOf: Self.ios.appendingPathComponent($0))).strings.mapValues(\.localizations)
        }
    }

    /// The Italian of a phrase, with the red marks. Fails if the values are not the placeholders of the text.
    func italian(_ p: Phrase, calendar: Calendar = .current, file: StaticString = #filePath, line: UInt = #line) -> String {
        guard let text = texts[p.table]?[p.key]?["it"] else { XCTFail("manca \(p.key)", file: file, line: line); return "" }
        XCTAssertEqual(text.substitutions == nil, p.plural == nil, "plurale di \(p.key)", file: file, line: line)
        if let n = text.substitutions?["n"] { XCTAssertEqual(n.argNum, p.values.count + 1, "numero del plurale di \(p.key)", file: file, line: line) }
        guard var out = p.plural.map({ text.forms[$0 == 1 ? "one" : "other"] }) ?? text.forms[""] else { XCTFail("manca una forma di \(p.key)", file: file, line: line); return "" }
        let missing = Set(p.values.indices.map { $0 + 1 }).subtracting(placeholders(out)), number = p.plural.map { Phrase.Value.number($0) }
        XCTAssertTrue(Set(placeholders(out)).isSubset(of: Set(p.values.indices.map { $0 + 1 })), "valori di \(p.key)", file: file, line: line)
        // only the number of a «one» may be left out
        XCTAssertTrue(missing.isEmpty || (p.plural == 1 && missing.map { p.values[$0 - 1] } == [number]), "valori di \(p.key)", file: file, line: line)
        var starts = false
        for (i, value) in p.values.enumerated() {
            let written: String = switch value {
            case .number(let n): ItalianFormat.integer(n)
            case .text(let text): text
            case .day(let date, let dated): Self.day(date, dated: dated, calendar)
            }
            if case .day = value { starts = true }
            out = out.replacingOccurrences(of: "%\(i + 1)$@", with: written)
        }
        return starts ? out.prefix(1).uppercased() + out.dropFirst() : out
    }

    private static func day(_ date: Date, dated: Bool, _ calendar: Calendar) -> String {
        let f = DateFormatter()
        f.locale = Locale(identifier: "it_IT")
        f.calendar = calendar
        f.timeZone = calendar.timeZone
        f.dateFormat = dated ? "EEEE d MMMM" : "EEEE"
        return f.string(from: date)
    }
}

/// `%2$@` → 2, each time it is written.
func placeholders(_ text: String) -> [Int] {
    let all = try! NSRegularExpression(pattern: "%([0-9]+)\\$@")
    return all.matches(in: text, range: NSRange(text.startIndex..., in: text)).compactMap { Range($0.range(at: 1), in: text).flatMap { Int(text[$0]) } }
}

/// Italian words of a phrase, with the red marks; `plain` without.
func it(_ p: Phrase, file: StaticString = #filePath, line: UInt = #line) -> String { Catalogs.shared.italian(p, file: file, line: line) }
func plain(_ p: Phrase, file: StaticString = #filePath, line: UInt = #line) -> String { MarkedText(it(p, file: file, line: line)).plain }
func it(_ n: Notice, file: StaticString = #filePath, line: UInt = #line) -> ReminderContent {
    ReminderContent(title: it(n.title, file: file, line: line), body: it(n.body, file: file, line: line))
}
