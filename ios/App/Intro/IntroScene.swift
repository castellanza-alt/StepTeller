import Observation
import OSLog
import RiveRuntime
import SwiftUI

/// Slo's first launch in Rive (`primo-avvio.riv`, Designer, T-037): loads the file, starts from a screen, passes the
/// commands. Texts, fields and buttons are the app's, above.
@MainActor
@Observable
final class IntroScene {
    static let name = "PrimoAvvio"
    /// Slo's entrance in close-up (T-040 D2), before the first screen: this scene stays empty while `slo-entrata.riv` plays over
    /// it. From 3.77 s to the end the same Slo is in both, in the same pose: the one above can go.
    static let entrance = 4.0, swap = 3.87
    /// Her head comes up from 0.4 s to 0.52 s: left before this, the entrance has not been seen.
    static let head = 0.5
    /// At the end of its animation a screen blends into its waiting loop for 0.3 s and an «avanti» in the blend is lost
    /// (T-038): the command waits for it to be over.
    private static let blend = -0.2...0.6
    private static let log = Logger(subsystem: "it.castellanza.stepteller", category: "intro")

    private(set) var rive: Rive?
    private(set) var view: RiveUIView?
    private(set) var failed = false
    private(set) var stopped = false
    /// Slo's entrance, on a transparent ground: its images take 40 MB and go away with it.
    private(set) var closeUp: RiveUIView?
    /// Both scenes are still until both are ready, so that they leave together.
    private(set) var waiting = false
    /// The scene has drawn: from here on it can be shown.
    private(set) var seen = false
    @ObservationIgnored var calm = false
    @ObservationIgnored var existing = false
    @ObservationIgnored var night = false
    @ObservationIgnored private var file: File?
    @ObservationIgnored private var inputs: ViewModelInstance?
    @ObservationIgnored private var closeInputs: ViewModelInstance?
    @ObservationIgnored private var stop: Task<Void, Never>?
    @ObservationIgnored private var screen = 1
    @ObservationIgnored private var began = 0.0
    /// Restarts in order: one overtaken by a later one gives up.
    @ObservationIgnored private var turn = 0
    @ObservationIgnored private var noData = false

    /// How long the animation of a screen lasts; after that it waits.
    private var duration: Double { FaceTrack.of(screen, existing: existing)?.duration ?? 5 }
    /// Seconds from the start of the screen.
    var elapsed: Double { (left ?? CACurrentMediaTime()) - began }
    /// The app is covered or away: the scene is still, and so is its time.
    @ObservationIgnored private var left: Double?
    func hold(_ still: Bool) {
        let now = CACurrentMediaTime()
        if still { left = left ?? now } else if let from = left { began += now - max(from, min(began, now)); left = nil }
    }

    /// The files, read ahead: at launch, before the introduction's view is there. Each is taken once.
    private static var ahead: [String: Task<File, Error>] = [:]
    private static var prepared = false

    static func prepare(entrance: Bool) {
        // woken up in the background nobody sees anything
        guard !prepared, UIApplication.shared.applicationState != .background else { return }
        prepared = true
        for name in entrance ? ["primo-avvio", "slo-entrata"] : ["primo-avvio"] { ahead[name] = Task { try await read(name) } }
    }
    private static func open(_ name: String) async throws -> File {
        if let task = ahead.removeValue(forKey: name) { return try await task.value }
        return try await read(name)
    }
    /// Each file with an engine of its own, so that letting go of it frees everything of it.
    private static func read(_ name: String) async throws -> File {
        guard let url = Bundle.main.url(forResource: name, withExtension: "riv") else { throw CocoaError(.fileNoSuchFile) }
        return try await File(source: .data(Data(contentsOf: url)), worker: Worker())
    }

    /// `entrance`: the first screen waits for Slo to come in; false in return if she cannot.
    @discardableResult
    func start(from first: Int, entrance: Bool = false) async -> Bool {
        var enters = false
        turn += 1
        let mine = turn
        if !entrance { dropCloseUp(); Self.ahead["slo-entrata"] = nil }
        do {
            let coming = entrance ? Task { await loadCloseUp() } : nil           // the two together
            let file: File
            if let own = self.file { file = own } else { file = try await Self.open("primo-avvio") }
            let near = await coming?.value
            guard mine == turn, !Task.isCancelled else { return false }
            self.file = file
            enters = near != nil
            let board = try await file.createArtboard(Self.name)
            let model = try await file.createViewModelInstance(.viewModelDefault(from: .artboardDefault(board)))
            model.setValue(of: BoolProperty(path: "gia_utente"), to: existing)
            model.setValue(of: NumberProperty(path: "schermata"), to: Float(first))
            model.setValue(of: BoolProperty(path: "notte"), to: night)
            model.setValue(of: BoolProperty(path: "senza_dati"), to: noData)
            model.setValue(of: BoolProperty(path: "interfaccia"), to: false)
            model.setValue(of: BoolProperty(path: "entrata"), to: enters)
            let machine = try await board.createStateMachine(Self.name, binding: model)
            let new = try await Rive(file: file, artboard: board, stateMachine: machine, fit: .cover(alignment: .center))
            // loaded while the app is away: nothing is put on screen until it is all back, not while it is still coming in
            if UIApplication.shared.applicationState == .background {
                while UIApplication.shared.applicationState != .active, mine == turn, !Task.isCancelled { try? await Task.sleep(for: .seconds(0.05)) }
            }
            guard mine == turn, !Task.isCancelled else { return false }
            // the light may have changed while it loaded
            for model in [model, near?.inputs].compactMap({ $0 }) { model.setValue(of: BoolProperty(path: "notte"), to: night) }
            inputs = model
            closeUp = near?.view
            closeInputs = near?.inputs
            waiting = enters
            screen = first
            began = CACurrentMediaTime()
            rive = new
            if let view { view.rive = new } else {
                let first = RiveUIView(rive: new)
                first.frameRate = .fps(60)
                view = first
            }
            settle()
        } catch {
            guard mine == turn else { return false }
            Self.log.error("primo-avvio.riv: \(error.localizedDescription)")
            failed = rive == nil
            enters = false
        }
        return enters
    }

    private func loadCloseUp() async -> (view: RiveUIView, inputs: ViewModelInstance)? {
        do {
            // everything of hers is held by her view only
            let file = try await Self.open("slo-entrata")
            let board = try await file.createArtboard("Entrata")
            let model = try await file.createViewModelInstance(.viewModelDefault(from: .artboardDefault(board)))
            model.setValue(of: BoolProperty(path: "notte"), to: night)
            let machine = try await board.createStateMachine("Entrata", binding: model)
            let view = RiveUIView(rive: try await Rive(file: file, artboard: board, stateMachine: machine, fit: .cover(alignment: .center)))
            view.isOpaque = false
            view.backgroundColor = .clear
            view.frameRate = .fps(60)
            view.isPaused = true
            return (view, model)
        } catch {
            Self.log.error("slo-entrata.riv: \(error.localizedDescription)")
            return nil
        }
    }

    /// The app was away before her head came up: what was drawn, or half drawn, while it left is not trusted. Everything is
    /// made again, with new engines, and leaves when it has drawn.
    func reset() {
        turn += 1
        dropCloseUp()
        inputs = nil
        file = nil
        rive = nil
        view = nil
        seen = false
        waiting = true
        left = nil
    }

    /// The engine never answered: the introduction goes on with the still Slo, as without the file.
    func giveUp() {
        turn += 1
        Self.log.error("primo-avvio.riv: no answer")
        dropCloseUp()
        waiting = false
        failed = true
        seen = true
    }

    func dropCloseUp() {
        closeUp = nil
        closeInputs = nil
    }

    /// Waits for the first frame, 8 s at most, also when the engine does not answer: before it there is nobody to speak.
    func drawn() async {
        guard let inputs, let view else { if failed { seen = true }; return }
        let mine = turn, end = CACurrentMediaTime() + 8
        var done = false
        // the close-up starts with nobody in it: no pixels to look for, the engine's answers are enough
        let near = Task { await self.closeUpDrawn(by: end) }
        let work = Task {
            await view.firstFrame(asking: { _ = try await inputs.value(of: NumberProperty(path: "schermata")) }) { CACurrentMediaTime() < end }
            await near.value
            done = true
        }
        while !done, mine == turn, !Task.isCancelled, CACurrentMediaTime() < end { try? await Task.sleep(for: .milliseconds(20)) }
        near.cancel()
        work.cancel()
        // overtaken by a new start: that one says when
        if mine == turn { seen = true }
    }

    private func closeUpDrawn(by end: Double) async {
        guard let closeUp, let closeInputs else { return }
        await closeUp.firstFrame(answers: 5, asking: { _ = try await closeInputs.value(of: BoolProperty(path: "notte")) }) { self.closeUp === closeUp && CACurrentMediaTime() < end }
    }

    /// Her time starts here, for both scenes together.
    func go() {
        waiting = false
        left = nil
        began = CACurrentMediaTime()
    }

    /// A touch during the entrance: Slo is in her place at once, on the same screen.
    func endEntrance() {
        // almost over: it ends by itself, and an «avanti» now could count for the next screen
        guard elapsed < Self.swap else { entranceEnded(); return }
        inputs?.fire(trigger: TriggerProperty(path: "avanti"))
        began = CACurrentMediaTime()
        guard let going = closeUp else { return }
        UIView.animate(withDuration: 0.15) { going.alpha = 0 } completion: { _ in
            Task { @MainActor in if self.closeUp === going { self.dropCloseUp() } }
        }
    }

    /// The entrance came to its end: the first screen's own time starts.
    func entranceEnded() {
        dropCloseUp()
        began += Self.entrance
    }

    /// Touched in its last instants: until the scene is out of the entrance an «avanti» would only end that.
    private func entranceOver() async {
        if elapsed < 0 { try? await Task.sleep(for: .seconds(0.1 - elapsed)) }
    }

    /// To the next screen of the path.
    func advance(to next: Int) async {
        guard let inputs else { return }
        if calm { await start(from: next); return }
        await entranceOver()
        let elapsed = self.elapsed - duration
        if Self.blend.contains(elapsed) {
            try? await Task.sleep(for: .seconds(Self.blend.upperBound - elapsed))
            guard !Task.isCancelled, self.inputs === inputs else { return }
        }
        screen = next
        began = CACurrentMediaTime()
        inputs.fire(trigger: TriggerProperty(path: "avanti"))
    }

    /// The last screen: at the touch Slo runs off the road, and the screen is free after 1.45 s.
    func leave() async {
        guard let inputs, !calm else { return }
        await entranceOver()
        let elapsed = self.elapsed - duration
        if Self.blend.contains(elapsed) { try? await Task.sleep(for: .seconds(Self.blend.upperBound - elapsed)) }
        inputs.fire(trigger: TriggerProperty(path: "avanti"))
        try? await Task.sleep(for: .seconds(1.45))
    }

    /// Reactions are only movement: none with Reduce Motion.
    func cheer() { if !calm { inputs?.fire(trigger: TriggerProperty(path: "esulta")) } }
    func nod() { if !calm { inputs?.fire(trigger: TriggerProperty(path: "annuisce")) } }

    func set(night: Bool) {
        guard night != self.night else { return }
        self.night = night
        closeInputs?.setValue(of: BoolProperty(path: "notte"), to: night)
        if calm { Task { await start(from: screen) } } else { inputs?.setValue(of: BoolProperty(path: "notte"), to: night) }
    }
    func set(noData: Bool) {
        self.noData = noData
        inputs?.setValue(of: BoolProperty(path: "senza_dati"), to: noData)
    }

    /// Reduce Motion: the end of the screen's animation, drawn and still.
    private func settle() {
        stop?.cancel()
        stopped = false
        guard calm, let machine = rive?.stateMachine else { return }
        for _ in 0..<Int((duration + 0.4) * 10) { machine.advance(by: 0.1) }
        stop = Task {
            try? await Task.sleep(for: .milliseconds(300))
            if !Task.isCancelled { stopped = true }
        }
    }
}

/// The scene's view, kept by `IntroScene` so that it can tell when it has drawn.
struct IntroStage: UIViewRepresentable {
    let view: RiveUIView
    let paused: Bool
    func makeUIView(context: Context) -> RiveUIView { view }
    func updateUIView(_ view: RiveUIView, context: Context) { if view.isPaused != paused { view.isPaused = paused } }
}
