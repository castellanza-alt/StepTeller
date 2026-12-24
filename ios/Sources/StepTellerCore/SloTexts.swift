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
    /// Lines with the minutes to the goal, the same count as `HomeTexts.left`.
    static let goalMinutes: Set = [walk[3], "slo.evening.near", "slo.push", "slo.push.last"]
    static let touch = ["slo.touch.slow", "slo.touch.step"]

    /// The red line before and after each stop: Slo's own phrases on the stops go with these.
    static let stopNear = ["road.quarter.near", "road.half.near", "road.three.near"]
    static let stopDone = ["road.quarter", "road.half", "road.three"]

    /// Where the road is, from the first percent that is no longer inside: the red line under the days, and the end of a day without the goal
    /// in the History (nil: only the steps).
    static let stretches: [(below: Int, now: String, history: String?)] = [
        (1, "road.start", nil),
        (15, "road.beginning", nil),
        (25, stopNear[0], "history.missed.quarter.near"),
        (40, stopDone[0], "history.missed.quarter"),
        (50, stopNear[1], "history.missed.half.near"),
        (65, stopDone[1], "history.missed.half"),
        (75, stopNear[2], "history.missed.three.near"),
        (90, stopDone[2], "history.missed.three"),
        (100, "road.almost", "history.missed.almost"),
    ]
    static let flagTaken = "home.done.vo"
}

/// The words of the comic Home (T-042) and of the widgets.
public enum HomeTexts {
    public static let back = Phrase("home.back"), ahead = Phrase("home.ahead"), done = Phrase("notif.goal.title")
    /// «passi», beside the number.
    public static func word(_ steps: Int) -> Phrase { Phrase("unit.steps", plural: steps) }
    public static func goal(_ n: Int) -> Phrase { Phrase("w.of", .number(n)) }
    public static func days(_ n: Int) -> Phrase { Phrase("home.days", .number(n), plural: n) }
    /// Under the road, and in the widgets.
    public static func left(_ p: Plan) -> Phrase { p.isDone ? done : Phrase("w.togo", .number(p.minutes)) }
    /// The whole count for VoiceOver.
    public static func spoken(_ p: Plan) -> Phrase {
        if p.isDone { return Phrase("w.vo.reached", .number(p.steps), .number(p.goal)) }
        if p.steps == 1 { return Phrase("w.vo.togo.step", .number(p.goal), .number(p.minutes), plural: p.minutes) }
        return Phrase("w.vo.togo", .number(p.steps), .number(p.goal), .number(p.minutes), plural: p.minutes)
    }
}
