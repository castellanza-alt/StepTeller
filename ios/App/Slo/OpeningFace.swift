import RiveRuntime
import StepTellerCore
import SwiftUI

/// Slo's big face at every launch from nothing (T-059), over the Home: the launch screen's blue melts onto it, she laughs, steps back and is
/// in her place, two seconds in all (`FaceFilm`). It is the close-up of her first entrance (`IntroScene`), from where the face is already there, a
/// little faster on the way back. The Home is under it: the days in a row and the steps come in while she goes, her words when she is there. New
/// steps are counted from there, as at every opening.
@MainActor
@Observable
final class OpeningFace {
    /// `waiting`: under the blue. `back`: she steps back, the signs come in. `near`: almost in her place, the Home begins its story.
    /// `under`: the Slo of the Home is there too, still.
    enum Stage: Int { case waiting, big, back, near, under, done }
    private(set) var stage = Stage.waiting
    /// Ended by a touch, or by who has to come before her: it fades.
    private(set) var cut = false
    let scene = IntroScene()

    /// The blue goes.
    static let melts = 0.25

    @ObservationIgnored private var link: CADisplayLink?
    /// Seconds of the film gone by more than the usual ones.
    @ObservationIgnored private var ahead = 0.0
    @ObservationIgnored private var night = false
    @ObservationIgnored private var wear = Feast.Wear.nothing
    @ObservationIgnored private var ending: CheckedContinuation<Void, Never>?
    /// 0 while she is close, 1 in her place: told at every frame.
    @ObservationIgnored var moved: (Double) -> Void = { _ in }

    /// Something of it is on screen, or about to be.
    var isOn: Bool { stage != .done }
    /// Nothing of it is left on screen.
    var isGone: Bool { stage == .done && scene.closeUp == nil }
    /// The Home's signs are there.
    var showsSigns: Bool { stage.rawValue >= Stage.back.rawValue }
    /// The Home is still under it: nobody walks, waves or speaks.
    var covers: Bool { stage.rawValue < Stage.near.rawValue }
    /// The Slo of the Home is not there yet.
    var hidesSlo: Bool { stage.rawValue < Stage.under.rawValue }

    /// Not for an app woken up in the background, where nobody sees anything: then `isReady` asks again.
    func load(night: Bool, wear: Feast.Wear) {
        self.night = night
        self.wear = wear
        guard stage == .waiting, scene.state == .empty, UIApplication.shared.applicationState != .background else { return }
        scene.load(night: night, wear: wear, from: FaceFilm.starts)
    }

    /// Drawn and with the app in front, in time (`Opening.patience`).
    func isReady() async -> Bool {
        let limit = CACurrentMediaTime() + Opening.patience(firstLaunch: Onboarding.isFirstLaunch)
        while stage == .waiting, scene.state != .failed {
            load(night: night, wear: wear)
            if scene.state == .ready, UIApplication.shared.applicationState == .active { return true }
            // after the look: with the phone busy a turn may be long, and she may have become ready in it
            if CACurrentMediaTime() >= limit { break }
            try? await Task.sleep(for: .milliseconds(16))
        }
        return false
    }

    /// Until she is in her place, or somebody has ended it.
    func play() async {
        guard stage == .waiting else { return }
        stage = .big
        scene.go()
        scene.closeUp?.isPaused = false
        let link = CADisplayLink(target: Tick(self), selector: #selector(Tick.tick))
        link.preferredFrameRateRange = CAFrameRateRange(minimum: 60, maximum: 60, preferred: 60)
        link.add(to: .main, forMode: .common)
        self.link = link
        await withCheckedContinuation { ending = $0 }
    }

    private func tick() {
        let t = scene.elapsed, film = FaceFilm.at(t), extra = film - FaceFilm.starts - t
        // the view goes on by itself at the usual pace: only what is more
        if extra > ahead { scene.advance(by: extra - ahead); ahead = extra }
        let way = min(1, max(0, (film - FaceFilm.leaves) / (FaceFilm.stands - 0.3 - FaceFilm.leaves)))
        moved(way * way * (3 - 2 * way))
        if stage == .big, film > FaceFilm.leaves + 0.2 { withAnimation(.easeOut(duration: 0.4)) { stage = .back } }
        if stage == .back, film > FaceFilm.stands - 0.6 { stage = .near }
        // some frames before the other goes
        if stage == .near, film > FaceFilm.stands - 0.06 { stage = .under }
        if stage == .under, film > FaceFilm.stands { finish(0.12) }
    }

    /// At once: a touch, a widget, the app covered. The Home is ready under it.
    func end() {
        guard isOn else { return }
        cut = true
        if stage == .waiting { scene.drop(); IntroScene.drop() }          // also what was read ahead and nobody took
        finish(0.15)
    }

    private func finish(_ time: Double) {
        link?.invalidate()
        link = nil
        withAnimation(.easeOut(duration: 0.2)) { stage = .done }
        scene.fade(time)
        ending?.resume()
        ending = nil
    }

    @MainActor
    private final class Tick {
        weak var face: OpeningFace?
        init(_ face: OpeningFace) { self.face = face }
        @objc func tick() { face?.tick() }
    }
}

/// The close-up in the Home: it ends with her feet and her head where those of the Home are.
struct OpeningFaceView: View {
    let face: OpeningFace
    let l: HomeLayout
    /// Where she stands, from the left, on a 393-wide screen.
    let x: CGFloat
    let light: SloLight

    /// The film's screen, her feet on it at the end and how tall she is there; the middle and the top of her face at the beginning.
    private static let size = CGSize(width: 393, height: 852), feet = CGPoint(x: 158, y: 626), tall: CGFloat = 175
    private static let middle: CGFloat = 180, top: CGFloat = 74

    var body: some View {
        let z = 187 / Self.tall * l.u
        let end = CGPoint(x: x * l.u - Self.feet.x * z, y: l.feet - Self.feet.y * z)
        // the whole face, in the middle, under the clock
        let start = CGPoint(x: l.size.width / 2 - Self.middle * z, y: max(end.y, l.safeTop + 20 * l.u - Self.top * z))
        ZStack(alignment: .topLeading) {
            if let closeUp = face.scene.closeUp {
                Stage(face: face, view: closeUp, start: start, end: end).id(ObjectIdentifier(closeUp))
                    .frame(width: Self.size.width * z, height: Self.size.height * z)
                    // the film has no evening: the light of the evening over the day
                    .colorMultiply(light == .evening ? Comic.eveningOverDay : .white)
            }
            Color.clear.contentShape(Rectangle()).gesture(DragGesture(minimumDistance: 0).onChanged { _ in face.end() }).allowsHitTesting(face.isOn)
        }
        .frame(width: l.size.width, height: l.size.height, alignment: .topLeading)
        .accessibilityHidden(true)
    }

    private struct Stage: UIViewRepresentable {
        let face: OpeningFace
        let view: RiveUIView
        let start, end: CGPoint

        func makeUIView(context: Context) -> Holder { Holder(view) }
        func updateUIView(_ holder: Holder, context: Context) {
            holder.start = start; holder.end = end
            face.moved = { [weak holder] in holder?.way = $0 }
        }
    }

    /// Moves it without SwiftUI, frame by frame.
    final class Holder: UIView {
        private let film: RiveUIView
        var start = CGPoint.zero { didSet { setNeedsLayout() } }
        var end = CGPoint.zero { didSet { setNeedsLayout() } }
        var way = 0.0 { didSet { place() } }
        init(_ film: RiveUIView) {
            self.film = film
            super.init(frame: .zero)
            isUserInteractionEnabled = false
            addSubview(film)
        }
        required init?(coder: NSCoder) { fatalError() }
        override func layoutSubviews() {
            film.bounds = CGRect(origin: .zero, size: bounds.size)
            place()
        }
        private func place() {
            film.center = CGPoint(x: bounds.midX + start.x + (end.x - start.x) * way, y: bounds.midY + start.y + (end.y - start.y) * way)
        }
    }
}
