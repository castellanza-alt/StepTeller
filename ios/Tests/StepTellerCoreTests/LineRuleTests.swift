import XCTest
@testable import StepTellerCore

/// Where a line may end (T-051).
final class LineRuleTests: XCTestCase {
    /// «_» a space that holds, «|» a sign that holds and is not seen.
    private func shown(_ text: String, japanese: Bool = false) -> String {
        LineRule.kept(text, japanese: japanese).replacingOccurrences(of: "\u{00A0}", with: "_").replacingOccurrences(of: "\u{2060}", with: "|")
    }

    func testANumberStaysWithItsWord() {
        XCTAssertEqual(shown("Prossimo Jolly tra *22* giorni"), "Prossimo Jolly tra *22*_giorni")
        XCTAssertEqual(shown("*22 Tage* in Folge, 1.000 Schritte mehr"), "*22_Tage* in Folge, 1.000_Schritte mehr")
        XCTAssertEqual(shown("*22* 天，22天，*22*天"), "*22*_天，22|天，*22*|天")
        XCTAssertEqual(shown("오늘 *12*걸음, 3 일"), "오늘 *12*|걸음, 3_일")
        XCTAssertEqual(shown("5,3 km · 21 – 27 dicembre alle 20:30. Poi basta"), "5,3_km · 21 – 27_dicembre alle 20:30. Poi basta")
        XCTAssertEqual(shown("Ein Joker hilft."), "Ein Joker hilft.")
        XCTAssertEqual(shown("Quinta-feira, 17 de dezembro: 12.345 passos"), "Quinta-feira, 17 de dezembro: 12.345_passos")
        XCTAssertEqual(LineRule.date("21 – 27 dicembre"), "21 – 27 dicembre")
        XCTAssertEqual(LineRule.date("12月21日～27日"), "12\u{2060}月21\u{2060}日～27\u{2060}日")
    }

    #if canImport(NaturalLanguage)
    func testJapaneseBreaksBetweenWords() {
        let text = "今日は歩数が見えないみたい。"
        let lines = shown(text, japanese: true)
        XCTAssertEqual(lines.replacingOccurrences(of: "|", with: ""), text)
        // the small words with the one before, no word in two
        for whole in ["今|日|は", "歩|数|が", "み|た|い|。"] { XCTAssertTrue(lines.contains(whole), "\(whole) in \(lines)") }
        XCTAssertTrue(lines.contains("は歩"), lines)
        let polite = shown("達成していたらお祝い", japanese: true)
        XCTAssertTrue(polite.contains("らお|祝"), polite)
        // a new sentence, and small words that begin something, may begin a line
        for free in ["。い|つ|も", "、あ|と"] {
            let text = "ペースだよ。いつもより多い。今日は、あと少し。"
            XCTAssertTrue(shown(text, japanese: true).contains(free), shown(text, japanese: true))
        }
        XCTAssertEqual(shown("いつもは*10,000*歩くらい。\n*7,000*歩から", japanese: true).filter { $0 == "*" }.count, 4)
    }
    #endif

    /// In every language, every text of the app: the number of a placeholder never alone at the end of a line, and nothing else changes.
    func testEveryText() {
        let alone = try! NSRegularExpression(pattern: "\\p{Nd}\\*?[ \\u202F](?!de )\\*?\\p{L}|\\p{Nd}\\*?\\*?[\\p{Han}\\p{Hiragana}\\p{Katakana}\\p{Hangul}]")
        for (key, languages) in Catalogs.shared.texts.values.flatMap({ $0 }) {
            for (language, text) in languages {
                for form in text.forms.values {
                    let written = form.replacingOccurrences(of: "%[0-9]+\\$@", with: "22", options: .regularExpression)
                    let kept = LineRule.kept(written, japanese: language == "ja")
                    XCTAssertEqual(alone.numberOfMatches(in: kept, range: NSRange(kept.startIndex..., in: kept)), 0, "\(key) \(language)")
                    XCTAssertEqual(LineRule.spoken(kept).replacingOccurrences(of: "\u{00A0}", with: " "), written.replacingOccurrences(of: "[\u{00A0}\u{202F}]", with: " ", options: .regularExpression), "\(key) \(language)")
                }
            }
        }
    }

    func testPieces() {
        XCTAssertEqual(LineRule.pieces("21 – 27 dicembre"), ["21", "–", "27", "dicembre"])
        XCTAssertEqual(LineRule.pieces(LineRule.kept("tra *22* giorni")), ["tra", "22\u{00A0}giorni"])
        XCTAssertEqual(LineRule.pieces(LineRule.kept("还有*22*天。")), ["还", "有", "22\u{2060}天。"])
    }
}
