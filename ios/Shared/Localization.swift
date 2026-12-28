import Foundation
import StepTellerCore

/// The texts of the app, in the phone's language. The keys are the IDs of the sheets in `localizzazione/`, from which `scripts/cataloghi.py`
/// makes the catalogs: `App/Localizable.xcstrings`, and `Shared/Widget.xcstrings` for widgets and notifications, in both the app and the
/// extension (`Phrase.table`). No text is written in the code, and `TextsTests` looks for them.
enum L10n {
    /// The language the app is in, among its own ten: not the phone's region.
    static let language = Bundle.main.preferredLocalizations.first ?? "it"

    static func text(_ key: String) -> String { text(Phrase(key)) }

    static func text(_ p: Phrase) -> String {
        let (words, locale) = find(p.key, p.table)
        var values: [CVarArg] = p.values.map {
            switch $0 {
            case .number(let n): LocalFormat.integer(n)
            case .text(let text): text
            case .day(let date, let dated): day(date, dated: dated, locale)
            }
        }
        // after the values already written, the number that chooses the plural
        if let n = p.plural { values.append(n) }
        func kept(_ text: String) -> String { L10n.kept(text, locale) }
        guard !values.isEmpty else { return kept(words) }
        let text = kept(String(format: words, locale: locale, arguments: values))
        guard p.values.contains(where: { if case .day = $0 { true } else { false } }) else { return text }
        return text.prefix(1).uppercased(with: locale) + text.dropFirst()
    }

    /// Where a line may end (`LineRule`). Kept in memory: the same few texts are asked again at every drawing, and Japanese is split into words.
    private static func kept(_ text: String, _ locale: Locale) -> String {
        if let known = lines.object(forKey: text as NSString) { return known as String }
        let new = LineRule.kept(text, japanese: locale.language.languageCode == .japanese)
        lines.setObject(new as NSString, forKey: text as NSString)
        return new
    }
    private static let lines: NSCache<NSString, NSString> = {
        let cache = NSCache<NSString, NSString>()
        cache.countLimit = 400
        return cache
    }()

    /// Without the marks of the red parts, to be read aloud.
    static func plain(_ key: String) -> String { plain(Phrase(key)) }
    static func plain(_ p: Phrase) -> String { LineRule.spoken(MarkedText(text(p)).plain) }

    /// In this language feminine, masculine and neutral are not the same words: only then there is something to choose (D-074).
    static let addressMatters = Set(Address.allCases.map { SloVoice.addressed($0).map(text) }).count > 1

    /// Between two labels side by side («passi · 17 giu 2026»): not a sentence.
    static let dot = " · "
    /// A title of two lines, in one: Japanese and Chinese have no spaces.
    static func oneLine(_ key: String) -> String {
        let (words, locale) = find(key, Phrase.table(of: key))
        return words.replacingOccurrences(of: "\n", with: ["ja", "zh"].contains(locale.language.languageCode?.identifier ?? "") ? "" : " ")
    }

    static func text(_ n: Notice) -> ReminderContent { ReminderContent(title: LineRule.spoken(text(n.title)), body: LineRule.spoken(text(n.body))) }

    /// A text still without translation is shown in Italian.
    private static func find(_ key: String, _ table: String) -> (String, Locale) {
        let text = Bundle.main.localizedString(forKey: key, value: nil, table: table)
        // where a text with placeholders is missing, Xcode itself writes the key in that language
        if text != key { return (text, .current) }
        return (italian?.localizedString(forKey: key, value: nil, table: table) ?? key, Locale(identifier: "it"))
    }
    private static let italian = Bundle.main.path(forResource: "it", ofType: "lproj").flatMap(Bundle.init(path:))

    private static func day(_ date: Date, dated: Bool, _ locale: Locale) -> String {
        let f = DateFormatter()
        f.locale = locale
        f.setLocalizedDateFormatFromTemplate(dated ? "EEEEdMMMM" : "EEEE")
        return f.string(from: date)
    }
}

/// Numbers in the phone's language. Italian keeps the usual format (`ItalianFormat`: «7.200», «8,3»),
/// because iOS in Italian does not group thousands below 10.000; the other languages follow iOS.
enum LocalFormat {
    static let isItalian = Locale.current.language.languageCode == .italian

    /// `10.000` / `10,000`, `8,3` / `8.3`.
    static func number(_ value: Double, decimals: Int = 0) -> String {
        if isItalian { return ItalianFormat.number(value, decimals: decimals) }
        // same rounding as `ItalianFormat` (half up), then only the language's spelling
        let scale = pow(10.0, Double(decimals))
        let rounded = (value * scale).rounded() / scale
        let text = formatter(decimals).string(from: NSNumber(value: rounded)) ?? ItalianFormat.number(value, decimals: decimals)
        // French: the narrow no-break space for thousands (U+202F) is not in Anton; the no-break space is
        return text.replacingOccurrences(of: "\u{202F}", with: "\u{00A0}")
    }

    static func integer(_ value: Int) -> String { number(Double(value)) }

    /// `20:30`, `8:30 PM`, from the minutes since midnight.
    static func time(_ minutes: Int) -> String {
        if isItalian { return String(format: "%d:%02d", minutes / 60, minutes % 60) }
        let date = Calendar.current.date(bySettingHour: minutes / 60, minute: minutes % 60, second: 0, of: Date()) ?? Date()
        return date.formatted(date: .omitted, time: .shortened)
    }

    /// `18`, or `6 PM` where the phone has 12 hours. 0 and 24 are both midnight.
    static func hour(_ hour: Int) -> String {
        guard hours12 != nil, let date = Calendar.current.date(bySettingHour: hour % 24, minute: 0, second: 0, of: Date()) else { return String(hour) }
        return hours12?.string(from: date) ?? String(hour)
    }
    private static let hours12: DateFormatter? = {
        let f = DateFormatter()
        f.locale = Locale.current
        f.setLocalizedDateFormatFromTemplate("j")
        return f.dateFormat.contains("a") || f.dateFormat.contains("b") || f.dateFormat.contains("B") ? f : nil
    }()

    /// Digits of a typed number, any separator («7.200», «7,200», «7 200» → 7200).
    static func digits(_ text: String) -> Int {
        Int(text.compactMap(\.wholeNumberValue).map(String.init).joined()) ?? 0
    }

    private static let formatters = [0, 1].map { decimals -> NumberFormatter in
        let f = NumberFormatter()
        f.locale = Locale.current
        f.numberStyle = .decimal
        f.minimumFractionDigits = decimals
        f.maximumFractionDigits = decimals
        f.roundingMode = .halfUp
        return f
    }

    private static func formatter(_ decimals: Int) -> NumberFormatter { formatters[min(max(decimals, 0), 1)] }
}
