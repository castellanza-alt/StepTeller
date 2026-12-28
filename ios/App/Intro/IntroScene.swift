import Observation
import OSLog
import RiveRuntime
import StepTellerCore
import SwiftUI

/// Slo's entrance in close-up (T-040 D2, `slo-entrata.riv`), over the road of the Home: loads the file, starts it, keeps its
/// time. When it ends the Slo of the Home is under it, in the same pose. Its images take 40 MB and go away with it.
@MainActor
@Observable
final class IntroScene {
    /// She is in her place, and the one above can go; from here to the end the screen waits. `under`: the other one is there.
    static let entrance = 4.0, swap = 3.87, under = 3.8
    private static let log = Logger(subsystem: "it.castellanza.stepteller", category: "intro")

    enum State { case empty, loading, ready, failed }
    private(set) var state = State.empty
    private(set) var closeUp: RiveUIView?
    private(set) var running = false
    @ObservationIgnored private var inputs: ViewModelInstance?
    @ObservationIgnored private var machine: StateMachine?
    /// Restarts in order: one overtaken by a later one gives up.
    @ObservationIgnored private var turn = 0

    // MARK: time

    @ObservationIgnored private var began = 0.0
    @ObservationIgnored private var left: Double?
    /// Seconds from her start, without the time the screen was covered.
    var elapsed: Double { (left ?? CACurrentMediaTime()) - began }
    func hold(_ still: Bool) {
        let now = CACurrentMediaTime()
        if still { left = left ?? now } else if let from = left { began += now - from; left = nil }
        // at once: the views may not be updated before the app stops
        closeUp?.isPaused = still || !running
    }
    func go() {
        left = nil
        began = CACurrentMediaTime()
        running = true
    }

    // MARK: file

    /// Read ahead: at launch, before the introduction's view is there. Taken once.
    private static var ahead: Task<File, Error>?
    private static var prepared = false

    static func prepare() {
        // woken up in the background nobody sees anything
        guard !prepared, UIApplication.shared.applicationState != .background else { return }
        prepared = true
        ahead = Task { try await read() }
    }
    /// Nobody will look at it.
    static func drop() {
        ahead?.cancel()
        ahead = nil
    }
    /// With an engine of its own, so that letting go of it frees everything.
    private static func read() async throws -> File {
        guard let url = SloFigure.file("slo-entrata") else { throw CocoaError(.fileNoSuchFile) }
        return try await File(source: .data(Data(contentsOf: url)), worker: Worker())
    }

    /// Loads and draws the first frame: then `state` is `ready`. At the beginning there is nobody in it yet; `from`: that many seconds later.
    func load(night: Bool, wear: Feast.Wear = .nothing, from: Double = 0) {
        turn += 1
        let mine = turn
        state = .loading
        Task {
            do {
                let ahead = Self.ahead
                Self.ahead = nil
                let file: File
                if let ahead { file = try await ahead.value } else { file = try await Self.read() }
                let board = try await file.createArtboard("Entrata")
                let model = try await file.createViewModelInstance(.viewModelDefault(from: .artboardDefault(board)))
                model.setValue(of: BoolProperty(path: "notte"), to: night)
                if wear != .nothing { model.setValue(of: NumberProperty(path: "accessorio"), to: Float(wear.rawValue)) }
                let machine = try await board.createStateMachine("Entrata", binding: model)
                let view = RiveUIView(rive: try await Rive(file: file, artboard: board, stateMachine: machine, fit: .contain(alignment: .center)))
                guard mine == turn else { return }
                if from > 0 { machine.advance(by: 0); machine.advance(by: from) }
                view.isOpaque = false
                view.backgroundColor = .clear
                view.frameRate = .fps(60)
                view.isPaused = true
                inputs = model
                self.machine = machine
                closeUp = view
                // no pixels to look for: the engine's answers are enough
                await view.firstFrame(answers: 5, asking: { _ = try await model.value(of: BoolProperty(path: "notte")) }) { mine == self.turn }
                if mine == turn { state = .ready }
            } catch {
                Self.log.error("slo-entrata.riv: \(error.localizedDescription)")
                if mine == turn { drop(); state = .failed }
            }
        }
    }

    /// Nothing of it is left; what is still loading does not count any more.
    func drop() {
        turn += 1
        closeUp = nil
        inputs = nil
        machine = nil
        running = false
        left = nil
        state = .empty
    }

    /// Away while the Slo below takes her place.
    func fade(_ time: Double) {
        guard let going = closeUp else { drop(); return }
        UIView.animate(withDuration: time) { going.alpha = 0 } completion: { _ in
            Task { @MainActor in if self.closeUp === going { self.drop() } }
        }
    }

    /// Further on than the time that goes by.
    func advance(by time: Double) { machine?.advance(by: time) }

    func set(night: Bool) { inputs?.setValue(of: BoolProperty(path: "notte"), to: night) }
}

struct IntroStage: UIViewRepresentable {
    let view: RiveUIView
    let paused: Bool
    func makeUIView(context: Context) -> RiveUIView { view }
    func updateUIView(_ view: RiveUIView, context: Context) { if view.isPaused != paused { view.isPaused = paused } }
}
