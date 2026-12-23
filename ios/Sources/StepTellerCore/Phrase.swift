import Foundation

/// A whole text of the app, without its words: the key of the catalogs and what goes in the placeholders (T-048). The core chooses what to say,
/// the app writes it in the phone's language (`L10n.text`), the tests in Italian from the same catalogs. Never two pieces joined: in another
/// language the order changes.
public struct Phrase: Sendable, Equatable {
    public enum Value: Sendable, Equatable {
        /// Written as the language does: «10.000».
        case number(Int)
        case text(String)
        /// «domenica», or with the date «domenica 13 dicembre»; at the start of the phrase with a capital letter.
        case day(Date, dated: Bool)
    }

    public let key: String
    /// In the order of the placeholders in the translation sheet.
    public let values: [Value]
    /// The number that chooses singular or plural; it is among `values` too, if it is written.
    public let plural: Int?

    public init(_ key: String, _ values: Value..., plural: Int? = nil) {
        self.key = key; self.values = values; self.plural = plural
    }

    /// Texts of widgets and notifications are in the catalog of both the app and the extension.
    public var table: String { Self.table(of: key) }
    public static func table(of key: String) -> String {
        ["w.", "n.", "notif."].contains { key.hasPrefix($0) } ? "Widget" : "Localizable"
    }
}

/// A text with the parts in red between asterisks («mancano *1.200* passi»).
public struct MarkedText: Sendable, Equatable {
    public let marked: String
    public init(_ marked: String) { self.marked = marked }

    public var plain: String { marked.replacingOccurrences(of: "*", with: "") }
    /// Pieces in order, red or not.
    public var runs: [(text: String, red: Bool)] {
        marked.split(separator: "*", omittingEmptySubsequences: false).enumerated()
            .map { (String($0.element), $0.offset % 2 == 1) }.filter { !$0.0.isEmpty }
    }
}

/// Title and body of a notification, still without words.
public struct Notice: Sendable, Equatable {
    public let title, body: Phrase
    public init(title: Phrase, body: Phrase) { self.title = title; self.body = body }
}
