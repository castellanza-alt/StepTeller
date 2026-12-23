import SwiftUI

/// The one clock of a celebration (T-041 M4-2): `now` goes from beat to beat, and the world, the Home and the party look at it.
@MainActor @Observable
final class PartyShow {
    /// Seconds from the start.
    struct Score: Equatable {
        var shout = Double.infinity, leap = Double.infinity, open = 0.0, first = 0.0, second = 0.0, plate = 0.0
        var card = Double.infinity, caption = 0.0, button = 0.0, ready = 0.0, gesture = 0.0

        /// Slo has just got to the flag: her word becomes the title.
        static let taken = Score(shout: 0.1, leap: 0.25, open: 1, first: 1, second: 1.35, plate: 1.6, button: 1.55, ready: 1.9, gesture: 0.05)
        /// She was already there.
        static let there = Score(leap: 0.35, open: 0, first: 0.2, second: 0.35, plate: 0.6, button: 0.55, ready: 0.9, gesture: 0.2)
        static let jolly = Score(open: 0, first: 0.3, second: 0.45, card: 0.45, caption: 0.8, button: 1, ready: 1.35, gesture: 0.45)
        /// Right after another one, without going back to the Home.
        static let thereNext = Score(leap: 0.3, open: 0, first: 0, second: 0.15, plate: 0.3, button: 0, ready: 0.6, gesture: 0.15)
        static let jollyNext = Score(open: 0, first: 0, second: 0.15, card: 0.15, caption: 0.15, button: 0, ready: 0.6, gesture: 0.15)

        var beats: [Double] { Array(Set([shout, leap, open, first, second, plate, card, caption, button, ready].filter { $0 > 0 && $0 < .infinity })).sorted() }
    }

    private(set) var score = Score()
    private(set) var now = -1.0
    /// Her shout flies up to become the title.
    private(set) var shouts = false
    /// The goal was celebrated right before: Slo is still beside the pole.
    private(set) var afterGoal = false
    private var task: Task<Void, Never>?
    private var gestures: Task<Void, Never>?

    /// The confetti and the falls are not repeated for who comes back.
    private(set) var ended = false

    func past(_ beat: Double) -> Bool { beat < .infinity && now >= beat }

    func begin(_ item: PartyItem, shouts: Bool, after previous: PartyItem?, still: Bool, remote: WorldRemote) {
        stop()
        ended = false
        afterGoal = previous?.isGoal == true
        self.shouts = shouts && !still
        var rests = false
        switch item {
        case .goal: score = shouts ? .taken : previous == nil ? .there : .thereNext
        case .jolly(let j): score = previous == nil ? .jolly : .jollyNext; rests = j.kind == .used
        }
        if still {
            // with Reduce Motion the party is there at once; the touches stay
            now = .infinity
            item.isGoal ? Haptic.success() : Haptic.light()
            return
        }
        now = 0
        let start = Date(), score = score, goal = item.isGoal
        func wait(_ t: Double) async -> Bool {
            let left = t - Date().timeIntervalSince(start)
            if left > 0 { try? await Task.sleep(for: .seconds(left)) }
            return !Task.isCancelled
        }
        task = Task {
            for beat in score.beats {
                guard await wait(beat) else { return }
                now = beat
                if beat == score.shout { Haptic.light() }
                if goal, beat == score.second { Haptic.success() }
            }
            // the card has landed
            if score.card < .infinity, await wait(score.card + 0.55) { Haptic.light() }
        }
        gestures = Task {
            // the goal: three times at most, five seconds apart
            for i in 0..<(goal ? 3 : 1) {
                guard await wait(score.gesture + Double(i) * 5) else { return }
                remote.gesture(rests ? .waves : .cheers)
            }
        }
    }

    /// The app left halfway: who comes back finds the party as it ends.
    func finish() {
        stop()
        now = .infinity
        ended = true
    }
    func stop() { task?.cancel(); gestures?.cancel() }
}
