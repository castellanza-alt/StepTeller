import MetalKit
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
    private var swapping = false
    /// The animated Slo is the one on screen.
    private var shown = false
    /// Asked while she was loading: done as soon as she is there.
    private var waiting: Gesture?
    /// Still a picture, the animated one is coming (or not: then this ends too).
    private(set) var isLoading = true

    var light = SloLight.day { didSet { if light != oldValue { apply() } } }
    /// What she has on for a feast (T-078). Her file changes it at once, so it is there before her first frame; later she changes with a fade.
    var wear = Feast.Wear.nothing { didSet { if wear != oldValue { change() } } }
    /// The one she is drawn with.
    private var worn = Feast.Wear.nothing
    var walking = false { didSet { if walking != oldValue { apply() } } }
    /// Counts only while walking: long stretches at the opening.
    var running = false { didSet { if running != oldValue { apply() } } }
    /// On the ground, or on her way (T-085). `dorme`, her sleep of before, standing, is not asked for any more.
    var shell = SloBed.Shell.up { didSet { if shell != oldValue { lie(from: oldValue) } } }
    var talking = false { didSet { if talking != oldValue { apply() } } }
    /// Off screen or in the background: nothing moves.
    var paused = true { didSet { rest(); swapIfReady(); change() } }
    /// Not seen yet, behind the opening face: once ready she keeps still, since two of her moving together make the other one jerk.
    var waits = false { didSet { if waits != oldValue { rest(); change() } } }
    /// Reduce Motion: she only breathes; asleep she is a picture.
    var calm = false { didSet { if calm != oldValue, shell.isDown { apply(); present() } } }
    private var isPicture: Bool { calm && shell.isDown }
    /// Which change from the picture to the animated one is on.
    private var turn = 0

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

    /// Her files. Debug: `-stepteller.debugRive <folder>`, others, from the Mac.
    nonisolated static func file(_ name: String) -> URL? {
        #if DEBUG
        if let folder = UserDefaults.standard.string(forKey: "stepteller.debugRive") { return URL(fileURLWithPath: folder).appending(path: name + ".riv") }
        #endif
        return Bundle.main.url(forResource: name, withExtension: "riv")
    }

    private func load() async {
        await FirstFrame.drawn()            // the engine's start keeps the main thread busy: the picture is on screen first
        // the road does not wait for ever, whatever the engine does: she goes on as a picture
        Task { [weak self] in try? await Task.sleep(for: .seconds(4)); self?.loaded() }
        defer { if stage == nil { loaded() } }
        guard let url = Self.file("slo"), let data = try? Data(contentsOf: url) else { return }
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
            #if DEBUG
            // `-stepteller.debugLateSlo 3`: no surface to draw on, so Rive's first frame comes that many seconds late.
            let late = UserDefaults.standard.double(forKey: "stepteller.debugLateSlo")
            if late > 0 {
                view.frame = .zero
                view.autoresizingMask = []
                Task { [weak self, weak view] in try? await Task.sleep(for: .seconds(late)); if let self { view?.frame = self.bounds } }
            }
            #endif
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

    /// The animated Slo takes the picture's place once she has really been drawn, in the same pose. Rive draws on another
    /// thread and on a busy phone its first frame may come seconds later; if the engine never answers, the picture stays.
    private func swapIfReady() {
        guard let stage, let inputs, !swapping, !paused else { return }
        swapping = true
        let turn = turn
        Task { [weak self] in
            let ready = await stage.firstFrame(asking: { _ = try await inputs.value(of: NumberProperty(path: "luce")) }) { self?.paused == false }
            try? await Task.sleep(for: .seconds(Self.blend + 0.1))
            guard let self, turn == self.turn else { return }
            // covered meanwhile: again, now or at the next time
            if self.paused || !ready { self.swapping = false; self.swapIfReady(); return }
            self.shown = true
            self.present()
            self.loaded()
        }
    }

    private func rest() { stage?.isPaused = paused || (waits && shown) || (isPicture && shown) }

    /// The one or the other, together: one frame with both would show double outlines.
    private func present() {
        let animated = shown && !isPicture
        stage?.alpha = animated ? 1 : 0.01
        still.isHidden = animated
        rest()
    }

    private func lie(from old: SloBed.Shell) {
        if calm, window != nil, !paused, shell.isDown != old.isDown {
            UIView.transition(with: self, duration: 0.3, options: .transitionCrossDissolve) { self.apply(); self.present() }
            return
        }
        // away, and about to come back: the animated one would still show how she was
        if shown, paused, UIApplication.shared.applicationState != .active { shown = false; swapping = false; turn += 1 }
        apply()
        present()
    }

    private func loaded() {
        guard isLoading else { return }
        isLoading = false
        if let gesture = waiting { waiting = nil; perform(gesture) }
    }

    private func change() {
        guard worn != wear else { return }
        // asleep with «Riduci movimento» what is seen is the picture
        guard shown, !isPicture, let stage, let inputs else { worn = wear; apply(); return }
        // covered or away: when she is seen again
        guard !stage.isPaused else { return }
        worn = wear
        var taken = false
        let before = UIImageView(frame: bounds)
        before.image = UIGraphicsImageRenderer(bounds: bounds).image { _ in taken = stage.drawHierarchy(in: bounds, afterScreenUpdates: false) }
        apply()
        guard taken else { return }
        addSubview(before)
        stage.alpha = 0.01
        var begun = false
        // first the new one under the old, then the old goes: never see-through
        let fade = {
            guard !begun else { return }
            begun = true
            UIView.animate(withDuration: 0.2, delay: 0, options: .curveEaseInOut) { stage.alpha = 1 } completion: { _ in
                UIView.animate(withDuration: 0.25, delay: 0, options: .curveEaseInOut) { before.alpha = 0 } completion: { _ in before.removeFromSuperview() }
            }
        }
        // the engine draws on another thread: once it has answered, a few frames; without an answer, all the same
        Task {
            _ = try? await inputs.value(of: NumberProperty(path: "luce"))
            try? await Task.sleep(for: .milliseconds(80))
            fade()
        }
        Task { try? await Task.sleep(for: .seconds(1)); fade() }
    }

    private func apply() {
        if shell.isDown { poseTask?.cancel(); poseTask = nil }
        if poseTask == nil, !still.isHidden || !shown || isPicture { still.image = shell.isDown ? WorldArt.shell(light, worn) : WorldArt.slo(walking ? .walking : .still, light, worn) }
        guard let inputs else { return }
        inputs.setValue(of: NumberProperty(path: "accessorio"), to: Float(worn.rawValue))
        inputs.setValue(of: NumberProperty(path: "luce"), to: Float(light.number))
        inputs.setValue(of: BoolProperty(path: "cammina"), to: walking)
        inputs.setValue(of: BoolProperty(path: "corre"), to: running)
        inputs.setValue(of: BoolProperty(path: "parla"), to: talking && !calm && !shell.isDown)
        // last: from here the scene begins
        inputs.setValue(of: NumberProperty(path: "guscio"), to: Float(isPicture ? 0 : shell.rawValue))
    }

    func perform(_ gesture: Gesture) {
        // on the ground she only opens an eye
        if calm || (shell.isDown && (gesture != .touched || !shown)) { return }
        if isLoading { waiting = gesture; return }
        if shown, let inputs { inputs.fire(trigger: TriggerProperty(path: gesture.rawValue)); return }
        poseTask?.cancel()
        still.image = WorldArt.slo(gesture == .waves ? .waving : gesture == .cheers ? .cheering : .happy, light, worn)
        poseTask = Task { [weak self] in
            try? await Task.sleep(for: .seconds(1.8))
            guard !Task.isCancelled, let self else { return }
            self.poseTask = nil
            self.apply()
        }
    }
}

extension RiveUIView {
    /// Waits until Rive has really drawn something: it draws on another thread, and on a busy phone the first frame may come
    /// seconds later. False if it ends early because `going` says no. `ask`: any question to the engine; after `limit` answers it is taken as drawn.
    @discardableResult
    func firstFrame(answers limit: Int = 75, asking ask: () async throws -> Void, while going: () -> Bool) async -> Bool {
        var answers = 0
        while going(), !Task.isCancelled {
            if isDrawn { return true }
            try? await Task.sleep(for: .milliseconds(40))
            // the engine has a surface and has answered for 3 s and more: it does draw, the pixels cannot be read
            guard let surface, surface.drawableSize.width > 0, (try? await ask()) != nil else { continue }
            answers += 1
            if answers > limit { return true }
        }
        return false
    }

    private var surface: MTKView? { subviews.lazy.compactMap { $0 as? MTKView }.first }

    /// Something is on the surface: its pixels, in small, are not all clear.
    private var isDrawn: Bool {
        guard let surface, surface.bounds.width > 0 else { return false }
        let side = 24
        var pixels = [UInt8](repeating: 0, count: side * side * 4)
        return pixels.withUnsafeMutableBytes { bytes in
            guard let context = CGContext(data: bytes.baseAddress, width: side, height: side, bitsPerComponent: 8, bytesPerRow: side * 4,
                                          space: CGColorSpaceCreateDeviceRGB(), bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue) else { return false }
            UIGraphicsPushContext(context)
            surface.drawHierarchy(in: CGRect(x: 0, y: 0, width: side, height: side), afterScreenUpdates: false)
            UIGraphicsPopContext()
            return stride(from: 3, to: bytes.count, by: 4).contains { bytes[$0] > 100 }
        }
    }
}
