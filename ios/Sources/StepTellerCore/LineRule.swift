import Foundation
#if canImport(NaturalLanguage)
import NaturalLanguage
#endif

/// Where a written text may go to a new line (T-051): never between a number and its word («22 giorni», «22天»), and in Japanese, which has
/// no spaces, only between one word and the next. One rule for every text and language, applied where the text is composed (`L10n.text`):
/// nothing is put by hand in the translations.
public enum LineRule {
    /// No line ends here, and nothing is seen.
    static let joiner: Character = "\u{2060}"

    public static func kept(_ text: String, japanese: Bool = false) -> String {
        // the asterisks of the red parts may be in between; «17 de dezembro» is not a number with its word
        let spaced = text.replacingOccurrences(of: "(\\p{Nd}\\*?)[ \u{202F}]+(?!de )(\\*?\\p{L})", with: "$1\u{00A0}$2", options: .regularExpression)
        return japanese ? wordsWhole(date(spaced)) : date(spaced)
    }

    /// A date alone: «27日» holds, «21 – 27 dicembre» may go to a new line before the month.
    public static func date(_ text: String) -> String {
        text.replacingOccurrences(of: "(\\p{Nd}\\*?)(\\*?[\\p{Han}\\p{Hiragana}\\p{Katakana}\\p{Hangul}])", with: "$1\(joiner)$2", options: .regularExpression)
    }

    /// As it was, for who reads aloud.
    public static func spoken(_ text: String) -> String { text.replacingOccurrences(of: String(joiner), with: "") }

    /// The pieces no line may break: from them comes how small a text must be to stay whole.
    public static func pieces(_ text: String) -> [String] {
        var out: [String] = [], piece = ""
        func close() { if !piece.isEmpty { out.append(piece) }; piece = "" }
        var before: Character = " "
        for c in MarkedText(text).plain {
            if c == " " || c == "\n" { close() } else {
                if isEastern(c) || isEastern(before), c != joiner, before != joiner, !c.isPunctuation { close() }
                piece.append(c)
                if c == "-" || c == "–" { close() }
            }
            before = c
        }
        close()
        return out
    }

    /// Ideograms and kana: a line may end after any of them. Korean goes by its spaces.
    private static func isEastern(_ c: Character) -> Bool {
        c.unicodeScalars.contains { (0x2E80...0x9FFF).contains($0.value) || (0xF900...0xFAFF).contains($0.value) || (0xFF00...0xFFEF).contains($0.value) }
    }

    private static func wordsWhole(_ text: String) -> String {
        #if canImport(NaturalLanguage)
        let plain = String(text.filter { $0 != "*" && $0 != joiner })
        let tokens = NLTokenizer(unit: .word)
        tokens.string = plain
        tokens.setLanguage(.japanese)
        var starts: Set<Int> = [], polite = false
        tokens.enumerateTokens(in: plain.startIndex..<plain.endIndex) { range, _ in
            // «が», «まで»: small words go with the one before; «お» of «お祝い» with the one after; what follows a full stop is always new
            let word = plain[range], isPrefix = word == "お" || word == "ご"
            let first = range.lowerBound == plain.startIndex || plain[plain.index(before: range.lowerBound)].isPunctuation
            if first || !polite && (isPrefix || word.count > 2 || alone.contains(String(word)) || !word.allSatisfy(isHiragana)) {
                starts.insert(plain.distance(from: plain.startIndex, to: range.lowerBound))
            }
            polite = isPrefix
            return true
        }
        var out = "", at = 0, before: Character = " ", joined = false
        for c in text {
            if c == joiner { joined = true; out.append(c); continue }
            guard c != "*" else { out.append(c); continue }
            if !joined, !starts.contains(at), isEastern(c), isEastern(before) { out.append(joiner) }
            out.append(c)
            before = c
            at += 1
            joined = false
        }
        return out
        #else
        return text
        #endif
    }
    /// Small words that are not endings.
    private static let alone: Set<String> = Set("あと この その あの どの もう まだ また ここ そこ いつ いい よく ただ ほぼ すぐ".split(separator: " ").map(String.init))
    private static func isHiragana(_ c: Character) -> Bool { c.unicodeScalars.allSatisfy { (0x3040...0x309F).contains($0.value) } }
}
