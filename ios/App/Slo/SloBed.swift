import StepTellerCore
import SwiftUI

/// Slo's sleep as it is seen in the Home (T-085): standing, lying down, asleep in her shell, getting up. When she does what is the core's (`Bedtime`);
/// here is where she is now, and how long a scene has still to go.
@MainActor @Observable
final class SloBed {
    /// What is still to be done, with the Home in sight.
    enum Call { case lie, rise, stand }

    /// The numbers are those of her file (`guscio`). `up` from the ground: quickly. `upAtOnce`, `asleep`: no movement.
    enum Shell: Int { case up = 0, liesDown = 1, asleep = 2, getsUp = 3, upAtOnce = 4
        /// She is on the ground, or on her way to it.
        var isDown: Bool { self == .liesDown || self == .asleep }
        /// Seconds in her file; standing up quickly includes the breath before a celebration.
        var time: Double { switch self { case .up: 1.2; case .liesDown: 5.45; case .getsUp: 4.4; case .asleep, .upAtOnce: 0 } }
    }

    private(set) var shell = Shell.up
    /// In the middle of a scene: her bubble is not there, a touch does nothing, she does not walk.
    private(set) var isMoving = false
    /// She cannot walk, wave or cheer: on the ground, or not up yet.
    var isDown: Bool { shell.isDown || (shell == .getsUp && isMoving) }
    /// «Anteprima», «Slo si addormenta»: a nap for each time the Home comes back. To be taken away in 2.4 (`Coming.sleep`).
    var napDue = false

    /// Covered or away: the scene stops with her, and goes on when she is seen again.
    @ObservationIgnored var paused = false
    /// The last time the Home was opened with her in it (the phone's clock).
    @ObservationIgnored var opened: Date?
    @ObservationIgnored private var scene: Task<Void, Never>?

    /// There at once.
    func set(_ new: Shell) {
        scene?.cancel()
        // she is already up
        if new != .upAtOnce || shell.isDown || isMoving, shell != new { shell = new }
        if isMoving { isMoving = false }
    }

    func play(_ new: Shell) {
        scene?.cancel()
        shell = new
        isMoving = true
        scene = Task {
            var left = new.time, last = Date()
            while left > 0 {
                try? await Task.sleep(for: .seconds(min(0.05, left)))
                guard !Task.isCancelled else { return }
                let now = Date()
                // a phone busy for a moment stops her too
                if !paused { left -= min(0.1, now.timeIntervalSince(last)) }
                last = now
            }
            isMoving = false
        }
    }
}

extension StepsStore {
    private var bedtime: Bedtime {
        get { Bedtime(defaults.string(forKey: Keys.bed)) }
        set { defaults.set(newValue.saved, forKey: Keys.bed) }
    }
    /// «Slo si addormenta» is chosen in «Anteprima»: she naps at any hour, and does not go to bed. To be taken away in 2.4.
    func naps(_ now: Date = AppClock.now()) -> Bool { coming.sleeps(now, language: L10n.language, calendar: .current) }

    /// Asleep at this hour; in a nap, for as long as it lasts.
    func isSloAsleep(now: Date = AppClock.now()) -> Bool {
        guard !lacksData else { return false }          // she is asking for something: awake at any hour
        if naps(now) { return bed.isDown }
        return Bedtime.sleeps(now, done: plan.isDone, fireworks: newYearNight(now) != nil, calendar: .current)
    }

    /// The app comes in sight: before she is seen she is already where she has to be. What there is to watch comes later (`bedCall`).
    func openBed(now: Date = AppClock.now()) {
        bed.opened = Date()
        guard !naps(now) else { bed.set(.upAtOnce); bed.napDue = true; return }
        let still = UIAccessibility.isReduceMotionEnabled
        // at a launch Health has not answered yet: as it was the last time
        let hasData = !lacksData && (steps > 0 || !defaults.bool(forKey: Keys.lacking))
        switch bedtime.act(now, done: plan.isDone, hasData: hasData, fireworks: newYearNight(now) != nil, calendar: .current) {
        case .awake: bed.set(.upAtOnce)
        case .asleep: bed.set(.asleep)
        case .liesDown:
            if still { bedtime.liesDown(now, calendar: .current) }
            bed.set(still ? .asleep : .upAtOnce)
        case .getsUp:
            // a card is waiting for her: she is up, and today there is nothing to watch
            let up = still || !popups.isEmpty
            if up { bedtime.getsUp(now, calendar: .current) }
            bed.set(up ? .upAtOnce : .asleep)
        }
    }

    /// What she has to do now, in the Home; nil: she is as she should be.
    func bedCall(now: Date = AppClock.now()) -> SloBed.Call? {
        guard !bed.isMoving else { return nil }
        if naps(now) { return bed.isDown ? .rise : bed.napDue && knowsToday && !lacksData ? .lie : nil }
        let asleep = isSloAsleep(now: now)
        guard asleep != bed.isDown else { return nil }
        if asleep { return knowsToday ? .lie : nil }
        return bedtime.act(now, done: plan.isDone, hasData: !lacksData, fireworks: newYearNight(now) != nil, calendar: .current) == .getsUp ? .rise : .stand
    }

    /// Told at the beginning: with the app closed halfway it has been seen.
    func answerBed(_ call: SloBed.Call, still: Bool, now: Date = AppClock.now()) {
        let naps = naps(now)
        switch call {
        case .lie:
            bed.napDue = false
            touchLineUntil = nil
            if !naps { bedtime.liesDown(now, calendar: .current) }
            still ? bed.set(.asleep) : bed.play(.liesDown)
        case .rise:
            if !naps { bedtime.getsUp(now, calendar: .current) }
            still ? bed.set(.upAtOnce) : bed.play(.getsUp)
        case .stand: standUp(still: still, now: now)
        }
        updateSloLine()
    }

    /// Quickly: a celebration waits, or she is not to sleep any more.
    func standUp(still: Bool, now: Date = AppClock.now()) {
        guard bed.isDown else { return }
        if !naps(now), !isSloAsleep(now: now) { bedtime.getsUp(now, calendar: .current) }
        still ? bed.set(.upAtOnce) : bed.play(.up)
    }

    /// She has just been met, awake: today she does not get up again.
    func metAwake(now: Date = AppClock.now()) {
        bedtime.getsUp(now, calendar: .current)
        bed.set(.upAtOnce)
    }
}
