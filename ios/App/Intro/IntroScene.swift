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
    /// How long each screen's animation lasts, in seconds; after that it waits.
    static let durations: [Int: Double] = [0: 12.6, 1: 8.65, 2: 4.15, 3: 7.7, 4: 4.4, 5: 5.2, 6: 5.2, 7: 4.4]
    /// How long Slo's entrance in close-up lasts, at the start of the first screen, in seconds. nil: this file has none (it
    /// comes with the Designer's scene, T-040).
    static var entrance: Double? {
        #if DEBUG
        // `-stepteller.debugEntrance 3`: tries the place of the entrance on the scene of now.
        let seconds = UserDefaults.standard.double(forKey: "stepteller.debugEntrance")
        if seconds > 0 { return seconds }
        #endif
        return nil
    }
    /// At the end of its animation a screen blends into its waiting loop for 0.3 s and an «avanti» in the blend is lost
    /// (T-038): the command waits for it to be over.
    private static let blend = -0.2...0.6
    private static let log = Logger(subsystem: "it.castellanza.stepteller", category: "intro")

    private(set) var rive: Rive?
    private(set) var view: RiveUIView?
    private(set) var failed = false
    private(set) var stopped = false
    @ObservationIgnored var calm = false
    @ObservationIgnored var existing = false
    @ObservationIgnored var night = false
    @ObservationIgnored private var file: File?
    @ObservationIgnored private var inputs: ViewModelInstance?
    @ObservationIgnored private var stop: Task<Void, Never>?
    @ObservationIgnored private var screen = 1
    @ObservationIgnored private var began = 0.0
    /// Restarts in order: one overtaken by a later one gives up.
    @ObservationIgnored private var turn = 0
    @ObservationIgnored private var noData = false

    func start(from first: Int) async {
        do {
            if file == nil {
                guard let url = Bundle.main.url(forResource: "primo-avvio", withExtension: "riv") else { failed = true; return }
                let worker = try await Worker()
                file = try await File(source: .data(Data(contentsOf: url)), worker: worker)
            }
            guard let file else { return }
            turn += 1
            let mine = turn
            let board = try await file.createArtboard(Self.name)
            let model = try await file.createViewModelInstance(.viewModelDefault(from: .artboardDefault(board)))
            model.setValue(of: BoolProperty(path: "gia_utente"), to: existing)
            model.setValue(of: NumberProperty(path: "schermata"), to: Float(first))
            model.setValue(of: BoolProperty(path: "notte"), to: night)
            model.setValue(of: BoolProperty(path: "senza_dati"), to: noData)
            model.setValue(of: BoolProperty(path: "interfaccia"), to: false)
            let machine = try await board.createStateMachine(Self.name, binding: model)
            let new = try await Rive(file: file, artboard: board, stateMachine: machine, fit: .cover(alignment: .center))
            guard mine == turn, !Task.isCancelled else { return }
            inputs = model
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
            Self.log.error("primo-avvio.riv: \(error.localizedDescription)")
            failed = rive == nil
        }
    }

    /// Waits for the first frame, 15 s at most: before it there is nobody to speak. Her times count from there.
    func drawn() async {
        guard let inputs, let view else { return }
        let end = CACurrentMediaTime() + 15
        await view.firstFrame(inputs, asking: NumberProperty(path: "schermata")) { CACurrentMediaTime() < end }
        began = CACurrentMediaTime()
    }

    /// A touch during the entrance: the scene goes straight to its end.
    func endEntrance() {
        guard let entrance = Self.entrance, let machine = rive?.stateMachine else { return }
        let left = entrance - (CACurrentMediaTime() - began)
        guard left > 0 else { return }
        for _ in 0..<Int((left * 30).rounded(.up)) { machine.advance(by: 1 / 30) }
        began -= left
    }

    /// To the next screen of the path.
    func advance(to next: Int) async {
        guard let inputs else { return }
        if calm { await start(from: next); return }
        let elapsed = CACurrentMediaTime() - began - (Self.durations[screen] ?? 0)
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
        let elapsed = CACurrentMediaTime() - began - (Self.durations[screen] ?? 0)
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
        for _ in 0..<Int(((Self.durations[screen] ?? 5) + 0.4) * 10) { machine.advance(by: 0.1) }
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
