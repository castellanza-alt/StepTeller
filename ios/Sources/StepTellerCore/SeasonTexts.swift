/// The phrases of this season (T-047, D-071): a seasonal update replaces them, here and in the catalogs (`season.…`), with the pictures of the
/// world and Slo's files. Now winter, and the feasts of February (T-078).
enum SeasonTexts {
    /// Said when Slo is touched.
    static let touch = ["season.touch.cold", "season.touch.scarf"]

    /// Said by herself at the first opening of each day of the feast.
    static func day(_ feast: Feast) -> String {
        switch feast {
        case .carnival: "season.carnival.day"
        case .goat: "season.goat.day"
        case .hearts: "season.hearts.day"
        }
    }
    /// On those days, instead of the season's. Where the feast has none the season's stay.
    static func touch(_ feast: Feast?) -> [String] {
        switch feast {
        case .carnival: ["season.carnival.touch"]
        case .goat: ["season.goat.touch"]
        case .hearts, nil: touch
        }
    }
}
