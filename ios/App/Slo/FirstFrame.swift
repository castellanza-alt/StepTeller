import UIKit

/// The first frame of the launch is on screen: what can wait starts from here.
@MainActor
enum FirstFrame {
    private static var done = false
    private static var ticker: Ticker?
    private static var waiting: [CheckedContinuation<Void, Never>] = []

    static func drawn() async {
        // woken up in the background nothing is ever drawn
        if done || UIApplication.shared.applicationState == .background { return }
        await withCheckedContinuation { next in
            waiting.append(next)
            guard ticker == nil else { return }
            ticker = Ticker()
            // the display link stops if the app leaves the screen right away
            Task { try? await Task.sleep(for: .seconds(1)); finish() }
        }
    }

    fileprivate static func finish() {
        done = true
        ticker?.link?.invalidate()
        ticker = nil
        waiting.forEach { $0.resume() }
        waiting = []
    }

    @MainActor
    private final class Ticker {
        var link: CADisplayLink?
        private var ticks = 0
        init() {
            link = CADisplayLink(target: self, selector: #selector(tick))
            link?.add(to: .main, forMode: .common)
        }
        // the first tick comes before the frame is sent, the third after it was shown
        @objc private func tick() {
            ticks += 1
            if ticks == 3 { FirstFrame.finish() }
        }
    }
}
