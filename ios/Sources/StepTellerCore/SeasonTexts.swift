/// The phrases of this season (T-047, D-071): a seasonal update replaces them, here and in the catalogs (`season.…`), with the pictures of the
/// world and Slo's files. Now winter, and the feasts of February (T-078): what she says of them by
/// herself is in `Feast.Words`.
enum SeasonTexts {
    /// Said when Slo is touched.
    static let touch = ["season.touch.cold", "season.touch.scarf"]

    /// As long as the feast lasts, instead of the season's. Where the feast has none the season's stay.
    static func touch(_ feast: Feast?) -> [String] {
        switch feast {
        case .carnival: ["season.carnival.touch"]
        case .goat: ["season.goat.touch"]
        case .hearts, nil: touch
        }
    }
}
