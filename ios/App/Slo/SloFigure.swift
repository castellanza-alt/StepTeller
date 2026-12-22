import OSLog
import RiveRuntime
import StepTellerCore
import UIKit

/// Slo herself, on a transparent ground: `slo.riv` (Designer, T-039 D2) moved by its named inputs. Until the file is in the
/// app, or if Rive cannot open it, her still poses take her place: the names of the poses are those of the commands.
@MainActor
final class SloFigure: UIView {
    /// Her frame at scale 1 and where her feet are in it.
    static let size = CGSize(width: 280, height: 280)
    static let feet = CGPoint(x: 140, y: 256)
    /// Points per second at which the road goes by under her feet, walking and running, at scale 1 (spec §13); switching
    /// on and off takes `blend` seconds, and the road speeds up and slows down with it.
    static let walkingSpeed: CGFloat = 34.8, runningSpeed: CGFloat = 98.5
    static let blend = 0.24
    private static let log = Logger(subsystem: "it.castellanza.stepteller", category: "slo")

    private let still = UIImageView()
    private var stage: RiveUIView?
    private var inputs: ViewModelInstance?
    private var poseTask: Task<Void, Never>?
    private var loading: Task<Void, Never>?
    private var swapped = false
    /// Asked while she was loading: done as soon as she is there.
    private var waiting: Gesture?
    /// Still a picture, the animated one is coming (or not: then this ends too).
    private(set) var isLoading = true

    var light = SloLight.day { didSet { if light != oldValue { apply() } } }
    var walking = false { didSet { if walking != oldValue { apply() } } }
    /// Counts only while walking: long stretches at the opening.
    var running = false { didSet { if running != oldValue { apply() } } }
    var asleep = false { didSet { if asleep != oldValue { apply() } } }
    var talking = false { didSet { if talking != oldValue { apply() } } }
    /// Off screen or in the background: nothing moves.
    var paused = true { didSet { stage?.isPaused = paused; swapIfReady() } }
    /// Reduce Motion: she only breathes.
    var calm = false

    enum Gesture: String { case waves = "saluta", cheers = "esulta", nods = "annuisce", touched = "tocco" }

    override init(frame: CGRect) {
        super.init(frame: frame)
        still.frame = bounds
        still.autoresizingMask = [.flexibleWidth, .flexibleHeight]
        addSubview(still)
        isUserInteractionEnabled = false
        apply()
        loading = Task { [weak self] in await self?.load() }
    }
    required init?(coder: NSCoder) { fatalError() }

    private func load() async {
        await FirstFrame.drawn()            // the engine's start keeps the main thread busy: the picture is on screen first
        defer { if stage == nil { loaded() } }
        guard let url = Bundle.main.url(forResource: "slo", withExtension: "riv"), let data = try? Data(contentsOf: url) else { return }
        do {
            let worker = try await Worker()
            let file = try await File(source: .data(data), worker: worker)
            let board = try await file.createArtboard("Slo")
            let model = try await file.createViewModelInstance(.viewModelDefault(from: .artboardDefault(board)))
            let machine = try await board.createStateMachine("Slo", binding: model)
            let rive = try await Rive(file: file, artboard: board, stateMachine: machine, fit: .contain(alignment: .center))
            let view = RiveUIView(rive: rive)
            view.frame = bounds
            view.autoresizingMask = [.flexibleWidth, .flexibleHeight]
            view.isOpaque = false
            view.backgroundColor = .clear
            view.frameRate = .fps(60)
            view.isPaused = paused
            view.alpha = 0.01                  // drawn, not seen, until it is in the pose of the picture
            addSubview(view)
            stage = view
            inputs = model
            apply()
            swapIfReady()
        } catch {
            Self.log.error("slo.riv: \(error.localizedDescription)")
        }
    }

    /// The animated Slo takes the picture's place once she has been drawn in the same pose.
    private func swapIfReady() {
        guard let stage, !swapped, !paused else { return }
        swapped = true
        Task { [weak self] in
            try? await Task.sleep(for: .seconds(Self.blend + 0.1))
            guard let self else { return }
            if self.paused { self.swapped = false; return }        // covered meanwhile: at the next time
            stage.alpha = 1                    // together: one frame with both would show double outlines
            self.still.isHidden = true
            self.loaded()
        }
    }

    private func loaded() {
        isLoading = false
        if let gesture = waiting { waiting = nil; perform(gesture) }
    }

    private func apply() {
        if !still.isHidden, poseTask == nil { still.image = WorldArt.slo(asleep ? .asleep : walking ? .walking : .still, light) }
        guard let inputs else { return }
        inputs.setValue(of: NumberProperty(path: "luce"), to: Float(light.number))
        inputs.setValue(of: BoolProperty(path: "cammina"), to: walking)
        inputs.setValue(of: BoolProperty(path: "corre"), to: running)
        inputs.setValue(of: BoolProperty(path: "dorme"), to: asleep)
        inputs.setValue(of: BoolProperty(path: "parla"), to: talking && !calm)
    }

    func perform(_ gesture: Gesture) {
        if calm { return }
        if isLoading { waiting = gesture; return }
        if let inputs { inputs.fire(trigger: TriggerProperty(path: gesture.rawValue)); return }
        poseTask?.cancel()
        still.image = WorldArt.slo(gesture == .waves ? .waving : gesture == .cheers ? .cheering : .happy, light)
        poseTask = Task { [weak self] in
            try? await Task.sleep(for: .seconds(1.8))
            guard !Task.isCancelled, let self else { return }
            self.poseTask = nil
            self.apply()
        }
    }
}
