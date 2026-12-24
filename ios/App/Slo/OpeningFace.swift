import RiveRuntime
import StepTellerCore
import SwiftUI

/// Slo's big face at every launch from nothing (T-059), over the Home: the launch screen's blue melts onto it, she laughs, steps back and is
/// in her place, two seconds in all. It is the close-up of her first entrance (`IntroScene`), from where the face is already there, a little faster
/// on the way back; under it the Home gets ready, and the days, the steps and her words come in while she goes.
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

    /// Seconds she may ask for after the Home's first frame; later than this there is no face.
    static let patience = 0.35
    /// The blue goes.
    static let melts = 0.25
    /// Of `slo-entrata.riv`, in its seconds: the face is there, about to laugh; she is about to step back; she stands in her place.
    private static let starts = 1.45, leaves = 2.07, stands = 3.76
    /// How much faster on the way back, and how long to get there.
    private static let faster = 0.5, ramp = 0.15

    @ObservationIgnored private var link: CADisplayLink?
    /// Seconds of the film gone by more than the usual ones.
    @ObservationIgnored private var ahead = 0.0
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

    /// Where the film is, `t` seconds after the start.
    private static func film(_ t: Double) -> Double {
        let u = max(0, t - (leaves - starts))
        return starts + t + faster * (u < ramp ? u * u / (2 * ramp) : u - ramp / 2)
    }

    func load(night: Bool) {
        guard stage == .waiting, scene.state == .empty else { return }
        scene.load(night: night, from: Self.starts)
    }

    /// Drawn and with the app in front, in time.
    func isReady() async -> Bool {
        let limit = CACurrentMediaTime() + Self.patience
        while stage == .waiting, scene.state != .failed, CACurrentMediaTime() < limit {
            if scene.state == .ready, UIApplication.shared.applicationState == .active { return true }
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
        let t = scene.elapsed, film = Self.film(t), extra = film - Self.starts - t
        // the view goes on by itself at the usual pace: only what is more
        if extra > ahead { scene.advance(by: extra - ahead); ahead = extra }
        let way = min(1, max(0, (film - Self.leaves) / (Self.stands - 0.3 - Self.leaves)))
        moved(way * way * (3 - 2 * way))
        if stage == .big, film > Self.leaves + 0.2 { withAnimation(.easeOut(duration: 0.4)) { stage = .back } }
        if stage == .back, film > Self.stands - 0.6 { stage = .near }
        // some frames before the other goes
        if stage == .near, film > Self.stands - 0.06 { stage = .under }
        if stage == .under, film > Self.stands { finish(0.12) }
    }

    /// At once: a touch, a widget, the app covered. The Home is ready under it.
    func end() {
        guard isOn else { return }
        cut = true
        if stage == .waiting { scene.drop() }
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
            Color.clear.contentShape(Rectangle()).onTapGesture { face.end() }.allowsHitTesting(face.isOn)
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
