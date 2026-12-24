import Foundation

/// The keys of Slo's phrases (T-048-testi.md, D-064: no names of places). The words are in the catalogs, made from the sheets in
/// `localizzazione/` by `scripts/cataloghi.py`. One phrase for each stop: a quarter, half, three quarters, and the goal where it can be next.
enum SloTexts {
    static let stopTaken = ["slo.stop.quarter", "slo.stop.half", "slo.stop.three"]
    /// On the road, last stretch included: the steps, or the minutes, to the next stop.
    static let steps = ["slo.steps.quarter", "slo.steps.half", "slo.steps.three", "slo.steps.goal"]
    static let walk = ["slo.walk.quarter", "slo.walk.half", "slo.walk.three", "slo.walk.goal"]
    /// Only where a stop is still ahead.
    static let near = ["slo.near.quarter", "slo.near.half", "slo.near.three"]
    static let thereIsTime = ["slo.time.quarter", "slo.time.half", "slo.time.three"]
    /// Lines with the minutes to the goal, the same count as `HomeTexts.walk` and `left`.
    static let goalMinutes: Set = [walk[3], "slo.evening.near", "slo.push", "slo.push.last"]
    static let touch = ["slo.touch.slow", "slo.touch.step"]

    /// The road in stretches, from the first percent that is no longer inside: the stop that is near or just done (0 … 2), for Slo's phrases,
    /// and the end of a day without the goal in the History (nil: only the steps).
    static let stretches: [(below: Int, stop: Stretch, history: String?)] = [
        (15, .none, nil),
        (25, .near(0), "history.missed.quarter.near"),
        (40, .past(0), "history.missed.quarter"),
        (50, .near(1), "history.missed.half.near"),
        (65, .past(1), "history.missed.half"),
        (75, .near(2), "history.missed.three.near"),
        (90, .past(2), "history.missed.three"),
        (100, .none, "history.missed.almost"),
    ]
    enum Stretch: Equatable { case none, near(Int), past(Int) }
}

/// The words of the comic Home (T-042) and of the widgets.
public enum HomeTexts {
    public static let back = Phrase("home.back"), ahead = Phrase("home.ahead"), done = Phrase("notif.goal.title")
    /// «passi», beside the number.
    public static func word(_ steps: Int) -> Phrase { Phrase("unit.steps", plural: steps) }
    public static func goal(_ n: Int) -> Phrase { Phrase("w.of", .number(n)) }
    /// Under the road.
    public static func walk(_ p: Plan) -> Phrase { p.isDone ? done : Phrase("home.togo.walk", .number(p.minutes), plural: p.minutes) }
    /// In the widgets of the lock screen and with very large text, where there is less room.
    public static func left(_ p: Plan) -> Phrase { p.isDone ? done : Phrase("w.togo", .number(p.minutes)) }
    /// The only line of the widgets of the Home Screen: the goal once reached, else the comparison with the usual; nil where there is no usual.
    public static func widgetLine(_ p: Plan, _ standing: Usual.Standing?) -> Phrase? {
        if p.isDone { return done }
        return switch standing {
        case .behind(let n)?: Phrase("w.usual.less", .number(n))
        case .ahead(let n)?: Phrase("w.usual.more", .number(n))
        case .level?: Phrase("w.usual.level")
        case nil: nil
        }
    }
    /// The whole count for VoiceOver.
    public static func spoken(_ p: Plan) -> Phrase {
        if p.isDone { return Phrase("w.vo.reached", .number(p.steps), .number(p.goal)) }
        if p.steps == 1 { return Phrase("w.vo.togo.step", .number(p.goal), .number(p.minutes), plural: p.minutes) }
        return Phrase("w.vo.togo", .number(p.steps), .number(p.goal), .number(p.minutes), plural: p.minutes)
    }
}
