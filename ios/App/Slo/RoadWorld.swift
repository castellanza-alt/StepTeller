import StepTellerCore
import SwiftUI
import UIKit

/// The Home's road (T-042): the painted world (`PaintedRoad`) with Slo on it, moved by the finger (a scroll view with nothing
/// in it) and by her walk. SwiftUI never redraws while it moves: per frame only the position of the planes changes.
/// Horizontal measures in points of the painted world, times `z`.
@MainActor
final class RoadWorld: UIView, UIScrollViewDelegate {
    struct Scene: Equatable {
        var light = SloLight.day
        var stops: [Double] = []
        /// Line of the feet, from the top.
        var feet: CGFloat = 640
        /// Whether the moon has room over the mountain.
        var moon = true
        var asleep = false
        /// A celebration is on: Slo at the centre and larger.
        var party = false
        var partyAtFlag = false
        var partyScale: CGFloat = 1.25
        /// Where she was left and where she is going (0…1): the first frame is already there.
        var start = 0.0, end = 0.0
        var still = false            // Reduce Motion
    }

    // events
    var onAway: (Bool) -> Void = { _ in }
    var onTouchSlo: () -> Void = {}
    var onArrive: () -> Void = {}
    /// How much of the walk is done, 0…1, and the seconds she has been walking (nil: there at once).
    var onWalk: (Double, CFTimeInterval?) -> Void = { _, _ in }

    let slo = SloFigure(frame: CGRect(origin: .zero, size: SloFigure.size))
    private let scroll = UIScrollView()
    private let art = UIView()
    private let painted = PaintedRoad()
    private let flag = CALayer()

    private(set) var scene = Scene()
    private var laid = false
    private var flagLook: (light: SloLight, k: CGFloat, waves: Bool)?
    private var flagWaves: CAKeyframeAnimation?
    private var waving = false
    private var k: CGFloat { max(bounds.width, 1) / 393 }
    private var z: CGFloat { k * PaintedRoad.zoom }
    /// In a celebration Slo stands at the centre and the road moves under her; for the goal the flag stays beside her.
    private var partyShift: CGFloat { !scene.party ? 0 : scene.partyAtFlag ? -7 : (screenX - 196.5) / PaintedRoad.zoom }
    private var road: CGFloat { painted?.map.road ?? 2107 }
    private var screenX: CGFloat { painted?.map.slo ?? 112 }
    /// The view ends where the world is painted: at home on one side, with Slo beside the flag on the other.
    private var cameras: ClosedRange<CGFloat> { -(painted?.map.before ?? 0)...road + (painted?.map.after ?? 0) }

    /// Slo along the road and left edge of the view, in points from home.
    private var at: CGFloat = 0
    private var camera: CGFloat = 0
    private var away = false
    /// The finger, or a look ahead, holds the view: it does not go along with her until it comes back.
    private var loose = false
    /// Back to Slo: how far the view still is from her, wherever she is by now.
    private var homing: Move?
    /// Coming home from a celebration: nobody had gone away.
    private var afterParty = false
    /// Where the view stays with her.
    private var home: CGFloat { scene.party ? clamped(at + partyShift) : at }
    /// The finger starts from what is on screen, also when the scroll view was left behind (a finger resting while she walks).
    private var fingerShift: CGFloat = 0
    private var driving = false                    // `scroll` moved by code, not by the finger
    private var link: CADisplayLink?
    /// Time of the last frame: a phone busy for a moment stops her, it does not throw her ahead where nothing is painted yet.
    private var last: CFTimeInterval = 0
    private static let longestFrame: CFTimeInterval = 0.05
    private var walk: Move?
    private var glide: Move?
    private var comeBack: Task<Void, Never>?
    private var active = false
    /// The launch screen is still fading: she waits, and with her the number and the strip.
    var held = false
    /// Where she goes when the launch screen is gone.
    private var waiting: (start: Double, target: Double)?
    #if DEBUG
    private var touring: Task<Void, Never>?
    #endif

    private struct Move {
        /// `steps`: constant, with the start and the stop as long as the change of her pose.
        enum Pace { case eased, steps(CFTimeInterval) }
        let from, to: CGFloat
        var start: CFTimeInterval
        let duration: CFTimeInterval
        let pace: Pace
        func value(_ now: CFTimeInterval) -> (CGFloat, Bool) {
            let t = min(duration, max(0, now - start)), f: Double
            switch pace {
            case .eased:
                let u = t / max(duration, 0.001)
                f = u * u * (3 - 2 * u)
            case .steps(let r):
                let v = 1 / (duration - r)
                f = t < r ? v * t * t / (2 * r) : t > duration - r ? 1 - v * pow(duration - t, 2) / (2 * r) : v * (t - r / 2)
            }
            return (from + (to - from) * f, t >= duration)
        }
        /// Her legs move from the start until the stop begins.
        @MainActor func steps(_ now: CFTimeInterval) -> Bool { now >= start && now < start + duration - SloFigure.blend }
    }

    override init(frame: CGRect) {
        super.init(frame: frame)
        clipsToBounds = true
        art.isUserInteractionEnabled = false
        addSubview(art)
        if let painted { art.layer.addSublayer(painted.layer) }
        art.layer.addSublayer(flag)
        addSubview(slo)
        scroll.delegate = self
        scroll.showsHorizontalScrollIndicator = false
        scroll.showsVerticalScrollIndicator = false
        scroll.alwaysBounceHorizontal = true
        scroll.contentInsetAdjustmentBehavior = .never
        scroll.scrollsToTop = false
        addSubview(scroll)
        scroll.addGestureRecognizer(UITapGestureRecognizer(target: self, action: #selector(tapped)))
        // VoiceOver: the world is hidden, Slo is a button in SwiftUI
        accessibilityElementsHidden = true
    }
    required init?(coder: NSCoder) { fatalError() }

    // MARK: state from SwiftUI

    func show(_ new: Scene) {
        guard new != scene || !laid else { return }
        let old = scene
        scene = new
        if !laid {
            let end = CGFloat(new.end) * road
            at = new.still ? end : CGFloat(new.start) * road
            camera = at
        }
        slo.light = new.light
        slo.asleep = new.asleep && !isWalking
        slo.calm = new.still
        build()
        if old.feet != new.feet || old.party != new.party {
            let move = { self.layoutSlo() }
            if laid, window != nil, !new.still { UIView.animate(withDuration: 0.45, delay: 0, options: .curveEaseInOut, animations: move) } else { move() }
        }
        if old.party != new.party {
            comeBack?.cancel()
            // a finger on the road lets go
            scroll.panGestureRecognizer.isEnabled = false
            scroll.panGestureRecognizer.isEnabled = true
            comeHome(time: 0.45)
            afterParty = true
            scroll.isUserInteractionEnabled = !new.party
        }
    }

    /// On screen, in the foreground, not covered: otherwise everything is still.
    func setActive(_ on: Bool) {
        guard on != active else { return }
        active = on
        painted?.alive = on && !scene.still
        slo.paused = !on
        #if DEBUG
        if on { tour() }
        #endif
        if on { runIfNeeded() } else {
            finishMoves()
            comeBack?.cancel()
            scroll.setContentOffset(scroll.contentOffset, animated: false)       // stops the finger's throw
            loose = false
            if camera != home { camera = home; settle() }
        }
    }

    /// Slo goes all the way from where she was to `target` (0…1): a short stretch walking, a longer one running, at the pace
    /// of her feet; what would take more than `longest` goes by faster.
    /// `news`: there is something to see, even without a step.
    func go(from start: Double, to target: Double, news: Bool) {
        let end = CGFloat(target) * road, begin = CGFloat(start) * road
        if held, active, news {
            waiting = (start, target)
            walk = nil
            if abs(begin - at) > 9, window != nil { fadeAway() }
            at = begin
            if !loose { camera = home }
            settle(now: true)
            run()
            return
        }
        waiting = nil
        guard !scene.still, active, end - begin > 9 else {
            // a new day, a new goal: she is elsewhere at once, and the landscape changes with a fade
            if abs(end - at) > (scene.still ? 0.5 : 9), window != nil { fadeAway() }
            walk = nil
            slo.walking = false
            slo.asleep = scene.asleep
            at = end
            if !loose { camera = home; glide = nil; homing = nil }
            settle(now: true)
            onWalk(1, nil)
            onArrive()
            return
        }
        // new steps while she walks: on from where she is
        let going = walk != nil && at < end - 9
        let from = going ? at : begin, wait = going ? 0 : 0.35
        let runs = end - from > 112
        let speed = runs ? SloFigure.runningSpeed : SloFigure.walkingSpeed
        if abs(from - at) > 9, window != nil { fadeAway() }          // a new day: back at home first
        at = from
        if !loose, homing == nil { camera = home }
        walk = Move(from: from, to: end, start: CACurrentMediaTime() + wait,
                    duration: min((end - from) / speed + SloFigure.blend, Self.longest - wait), pace: .steps(SloFigure.blend))
        slo.asleep = false
        slo.running = runs
        settle(now: !going)          // she may start far from the last picture
        onWalk(0, 0)
        run()
    }

    /// The next stop (or the flag) as it will be when she gets there; `nil`, the day is done: back at home.
    func lookAhead(to fraction: Double?) {
        loose = true
        moveCamera(to: clamped(fraction.map { max(at + 60, CGFloat($0) * road) } ?? 0), time: fraction == nil ? 1.6 : 0.9)
        returnLater()
    }
    private func clamped(_ x: CGFloat) -> CGFloat { min(cameras.upperBound, max(cameras.lowerBound, x)) }
    /// The next change comes in with a fade.
    private func fadeAway() {
        let fade = CATransition()
        fade.duration = 0.3
        art.layer.add(fade, forKey: "jump")
    }

    /// Seconds, the wait before the first step included.
    private static let longest: CFTimeInterval = 5

    var isWalking: Bool { walk != nil || waiting != nil }

    func returnToSlo() {
        comeBack?.cancel()
        comeHome(time: 0.7)
    }

    /// The view goes back to Slo and stays with her, also if she is walking.
    private func comeHome(time: Double) {
        scroll.setContentOffset(scroll.contentOffset, animated: false)       // stops the finger's throw
        loose = false
        afterParty = false
        glide = nil
        if scene.still || !active {
            homing = nil
            fadeAway()
            camera = home
            settle(now: true)
            return
        }
        homing = Move(from: camera - home, to: 0, start: CACurrentMediaTime(), duration: time, pace: .eased)
        run()
    }

    // MARK: moving

    private func moveCamera(to x: CGFloat, time: Double) {
        scroll.setContentOffset(scroll.contentOffset, animated: false)
        homing = nil
        if scene.still || !active {
            fadeAway()
            camera = x
            settle(now: true)
            return
        }
        glide = Move(from: camera, to: x, start: CACurrentMediaTime(), duration: time, pace: .eased)
        run()
    }

    private func returnLater() {
        comeBack?.cancel()
        comeBack = Task { [weak self] in
            try? await Task.sleep(for: .seconds(6))
            guard !Task.isCancelled else { return }
            self?.returnToSlo()
        }
    }

    private func run() {
        guard link == nil, active else { return }
        let new = CADisplayLink(target: WeakTick(self), selector: #selector(WeakTick.tick))
        new.preferredFrameRateRange = CAFrameRateRange(minimum: 60, maximum: 60, preferred: 60)
        new.add(to: .main, forMode: .common)
        link = new
        last = 0
    }
    private func runIfNeeded() { if isWalking || glide != nil || homing != nil { run() } }

    fileprivate func tick() {
        let now = link?.targetTimestamp ?? CACurrentMediaTime()
        if last > 0, now - last > Self.longestFrame {
            let lost = now - last - Self.longestFrame
            walk?.start += lost
            glide?.start += lost
            homing?.start += lost
        }
        last = now
        #if DEBUG
        let began = CACurrentMediaTime()
        defer { RoadMeter.shared.moved(CACurrentMediaTime() - began) }
        #endif
        if !held, let next = waiting { go(from: next.start, to: next.target, news: true) }
        var arrived = false
        // her legs first: at a cold launch the animated Slo may still be on her way
        if let w = walk, now < w.start + SloFigure.blend, slo.isLoading { walk?.start = now + 0.1 }
        if let walk {
            let (x, done) = walk.value(now)
            // the stops passed: she nods, if she is not about to stop
            if !scene.still, walk.to - x > 40, scene.stops.contains(where: { at < CGFloat($0) * road - 1 && x >= CGFloat($0) * road - 1 }) { slo.perform(.nods) }
            at = x
            slo.walking = walk.steps(now)
            onWalk(walk.to > walk.from ? Double((x - walk.from) / (walk.to - walk.from)) : 1, max(0, now - walk.start))
            if done { self.walk = nil; arrived = true }
        }
        if let homing {
            let (left, done) = homing.value(now)
            camera = home + left
            if done { self.homing = nil }
        } else if let glide {
            let (x, done) = glide.value(now)
            camera = x
            if done { self.glide = nil }
        } else if !loose { camera = home }
        settle()
        if arrived {
            slo.walking = false
            slo.asleep = scene.asleep
            onArrive()
        }
        if !isWalking, glide == nil, homing == nil { link?.invalidate(); link = nil }
    }

    private func finishMoves() {
        link?.invalidate(); link = nil
        if let end = walk?.to ?? waiting.map({ CGFloat($0.target) * road }) {
            at = end; walk = nil; waiting = nil
            if !loose { camera = home }
            slo.walking = false
            // it may come from SwiftUI, which does not want changes while it draws
            DispatchQueue.main.async { [weak self] in if let self, !self.isWalking { self.onWalk(1, nil) } }
            onArrive()
        }
        if let glide { camera = glide.to; self.glide = nil }
        if homing != nil { camera = home; homing = nil }
        settle()
    }

    /// Puts everything where `at` and `camera` say.
    private func settle(now: Bool = false) {
        CATransaction.begin()
        CATransaction.setDisableActions(true)
        painted?.place(camera, now: now)
        // it stands a little behind where Slo will be, at the end of the road
        flag.position = CGPoint(x: screenX * k + (road - camera) * z + 150 * k, y: scene.feet - k)
        CATransaction.commit()
        wave()
        if !scrolling {
            driving = true
            scroll.contentOffset = CGPoint(x: (camera - cameras.lowerBound) * z, y: 0)
            driving = false
        }
        if !scene.party { slo.center = sloCenter }
        let isAway = abs(camera - at) > 20 && !scene.party && (loose || (homing != nil && !afterParty))
        if isAway != away { away = isAway; onAway(isAway) }
    }

    private var scrolling: Bool { scroll.isTracking || scroll.isDecelerating }

    private var sloCenter: CGPoint {
        // her feet, not the centre of her frame, stand on the road
        let z = z * (scene.party ? scene.partyScale : 1)
        let x = scene.party ? 196.5 * k : screenX * k + (at - camera) * self.z
        return CGPoint(x: x, y: scene.feet + (SloFigure.size.height / 2 - SloFigure.feet.y) * z)
    }
    private func layoutSlo() {
        let z = z * (scene.party ? scene.partyScale : 1)
        slo.transform = CGAffineTransform(scaleX: z, y: z)
        slo.center = sloCenter
    }

    // MARK: finger

    func scrollViewWillBeginDragging(_ scrollView: UIScrollView) {
        glide = nil; homing = nil
        loose = true
        comeBack?.cancel()
        fingerShift = (camera - cameras.lowerBound) * z - scroll.contentOffset.x
    }
    func scrollViewDidScroll(_ scrollView: UIScrollView) {
        guard !driving, scrolling, loose, active else { return }
        camera = clamped((scroll.contentOffset.x + fingerShift) / z + cameras.lowerBound)
        settle()
    }
    func scrollViewDidEndDragging(_ scrollView: UIScrollView, willDecelerate: Bool) { if !willDecelerate { rested() } }
    func scrollViewDidEndDecelerating(_ scrollView: UIScrollView) { rested() }
    private func rested() {
        guard loose, active else { return }
        if away { returnLater() } else { returnToSlo() }
        // the scroll view back to what is on screen, for the next drag
        DispatchQueue.main.async { [weak self] in self?.settle() }
    }

    @objc private func tapped(_ tap: UITapGestureRecognizer) {
        let p = tap.location(in: self)
        let z = z * (scene.party ? scene.partyScale : 1)
        let feet = CGPoint(x: slo.center.x, y: scene.feet)
        if CGRect(x: feet.x - 62 * z, y: feet.y - 180 * z, width: 124 * z, height: 190 * z).contains(p) { onTouchSlo() }
        else if away { returnLater() }
    }

    // MARK: building

    override func layoutSubviews() {
        super.layoutSubviews()
        guard bounds.width > 0 else { return }
        art.frame = bounds
        scroll.frame = bounds
        build()
        layoutSlo()
        settle()
    }

    private func build() {
        guard bounds.width > 0 else { return }
        CATransaction.begin()
        CATransaction.setDisableActions(true)
        defer { CATransaction.commit() }
        scroll.contentSize = CGSize(width: bounds.width + (cameras.upperBound - cameras.lowerBound) * z, height: 1)
        painted?.lay(light: scene.light, at: PaintedRoad.Place(size: bounds.size, feet: scene.feet, k: k, moon: scene.moon), camera: camera)
        painted?.alive = active && !scene.still
        raiseFlag()
        laid = true
        settle()
    }

    /// The flag at the end of the road, as in the strip below; its waves are ready before she gets there.
    private func raiseFlag() {
        let waves = scene.end >= 1 && !scene.still
        guard flagLook == nil || flagLook! != (scene.light, k, waves) else { return }
        flagLook = (scene.light, k, waves)
        let box = CGRect(x: -8, y: -192, width: 130, height: 198), shade = scene.light
        func image(_ phase: CGFloat) -> CGImage? {
            ComicImage.make(box, u: k) { cg in
                cg.flag(0, 0, height: 176, cloth: CGSize(width: 112, height: 74), line: 3.2, phase: phase)
                guard shade != .day else { return }
                // the colour of the hour, on the flag only
                cg.setBlendMode(.sourceAtop)
                cg.setFillColor(UIColor(shade == .night ? Comic.nightTint : Comic.eveningTint).cgColor)
                cg.fill(box)
            }
        }
        let images = waves ? (0..<20).compactMap { image(CGFloat($0) / 20 * 2 * .pi) } : [image(0)].compactMap { $0 }
        flag.contents = images.first
        flag.bounds = CGRect(x: 0, y: 0, width: box.width * k, height: box.height * k)
        flag.anchorPoint = CGPoint(x: -box.minX / box.width, y: -box.minY / box.height)
        flag.removeAllAnimations()
        waving = false
        flagWaves = nil
        guard images.count > 1 else { return }
        let wave = CAKeyframeAnimation(keyPath: "contents")
        wave.values = images
        wave.calculationMode = .discrete
        wave.duration = 1.8
        wave.repeatCount = .infinity
        wave.isRemovedOnCompletion = false          // goes on after the background
        flagWaves = wave
    }

    /// It waves when Slo is there, not before.
    private func wave() {
        let there = flagWaves != nil && !isWalking && at >= road - 1
        guard there != waving else { return }
        waving = there
        if there, let flagWaves { flag.add(flagWaves, forKey: "wave") } else { flag.removeAnimation(forKey: "wave") }
    }
}

#if DEBUG
extension RoadWorld {
    /// The whole road in the ways the app moves on it, while `RoadMeter` counts (T-041).
    private func tour() {
        guard RoadMeter.name != nil, touring == nil else { return }
        let meter = RoadMeter.shared
        meter.state = { [weak self] in (self.map { $0.painted?.holes($0.camera) ?? 0 } ?? 0, self?.painted?.count ?? 0, self?.painted?.held ?? 0) }
        touring = Task { [weak self] in
            await FirstFrame.drawn()
            meter.note("primo_fotogramma")
            while let self, self.painted?.holes(self.camera) ?? 0 > 0 { try? await Task.sleep(for: .milliseconds(4)) }
            meter.note("mondo_intero")
            func pause(_ s: Double) async { try? await Task.sleep(for: .seconds(s)) }
            await pause(6)                                  // the opening is over, Slo is there
            meter.note("inizio_giro")
            meter.begin("ferma"); await pause(4)
            let day = self?.scene.light ?? .day
            for light in [SloLight.evening, .night, .day] {
                meter.begin("luce \(light.rawValue)"); self?.relight(light); await pause(2.5)
            }
            self?.relight(day)
            meter.begin("cammina"); await self?.stroll(to: 420, running: false)
            meter.begin("corre tutta la strada"); await self?.stroll(to: self?.road ?? 0, running: true)
            for i in 1...2 {
                meter.begin("guarda indietro \(i)"); self?.moveCamera(to: 0, time: 1.6); await pause(2.2)
                meter.begin("guarda avanti \(i)"); self?.moveCamera(to: self?.road ?? 0, time: 1.6); await pause(2.2)
            }
            meter.write(times: self?.painted?.times ?? [])
        }
    }
    private func relight(_ light: SloLight) { var s = scene; s.light = light; show(s) }
    private func stroll(to end: CGFloat, running: Bool) async {
        let speed = running ? SloFigure.runningSpeed : SloFigure.walkingSpeed
        let begin = running ? 0 : at
        loose = false; glide = nil; homing = nil
        at = begin; camera = begin
        slo.running = running
        walk = Move(from: begin, to: end, start: CACurrentMediaTime() + 0.35, duration: (end - begin) / speed + SloFigure.blend, pace: .steps(SloFigure.blend))
        run()
        while walk != nil, !Task.isCancelled { try? await Task.sleep(for: .milliseconds(50)) }
    }
}
#endif

/// The display link does not keep the view alive.
@MainActor
private final class WeakTick: NSObject {
    weak var world: RoadWorld?
    init(_ world: RoadWorld) { self.world = world }
    @objc func tick(_ link: CADisplayLink) {
        if let world { world.tick() } else { link.invalidate() }
    }
}

struct SeededRandom: RandomNumberGenerator {
    private var state: UInt64
    init(seed: UInt64) { state = seed &* 0x9E3779B97F4A7C15 }
    mutating func next() -> UInt64 {
        state &+= 0x9E3779B97F4A7C15
        var z = state
        z = (z ^ (z >> 30)) &* 0xBF58476D1CE4E5B9
        z = (z ^ (z >> 27)) &* 0x94D049BB133111EB
        return z ^ (z >> 31)
    }
}

/// Handle SwiftUI uses to talk to the world, and what goes along with Slo's walk: the strip of the day and its numbers.
@MainActor
final class WorldRemote {
    fileprivate(set) weak var world: RoadWorld?
    weak var strip: DayStrip?
    let count = DayCount()
    private var trip: (from: Double, to: Double, before: Int, after: Int) = (0, 0, 0, 0)
    private var tapped = false

    func gesture(_ g: SloFigure.Gesture) { world?.slo.perform(g) }
    func talk(_ on: Bool) { world?.slo.talking = on }
    var isWalking: Bool { world?.isWalking ?? false }
    func back() { world?.returnToSlo() }
    /// The next stop, the flag (1), or with the day done (`nil`) back at home.
    func ahead(to fraction: Double?) { world?.lookAhead(to: fraction) }

    /// Slo walks from one point of the road to another (0…1) while the steps count.
    func go(from: Double, to: Double, steps before: Int, _ after: Int) {
        if isWalking {
            // Health answers while she walks: the same place, only the count is new; another place, on from here
            if abs(to - trip.to) < 1e-6 { trip.after = after; return }
            let here = min(count.share ?? from, to)
            trip = (here, to, min(count.steps, after), after)
            world?.go(from: here, to: to, news: true)
            return
        }
        trip = (from, to, before, after)
        tapped = false
        world?.go(from: from, to: to, news: from != to || before != after)
    }

    /// `time` nil: there at once.
    fileprivate func walked(_ share: Double, _ time: CFTimeInterval?) {
        let there = share >= 1, x = there ? trip.to : trip.from + (trip.to - trip.from) * share
        let n = there ? trip.after : trip.before + Int(Double(trip.after - trip.before) * share)
        count.show(n, share: x, fades: world?.scene.still ?? false)
        let reached: Bool
        if let time {
            // up and down once a step
            reached = strip?.walk(to: x, bob: there || time <= 0 ? 0 : 1.5 * abs(sin(time * .pi * 2.6))) ?? false
        } else { reached = strip?.jump(to: x) ?? false }
        // one touch, even with more stops together; never for what was already there
        if reached, !tapped, trip.after > trip.before, UIApplication.shared.applicationState == .active { tapped = true; Haptic.light() }
    }
}

struct RoadWorldView: UIViewRepresentable {
    let scene: RoadWorld.Scene
    let active: Bool
    var held = false
    let remote: WorldRemote
    let onAway: (Bool) -> Void
    let onTouch: () -> Void
    let onArrive: () -> Void

    func makeUIView(context: Context) -> RoadWorld {
        let world = RoadWorld()
        remote.world = world
        return world
    }
    func updateUIView(_ world: RoadWorld, context: Context) {
        remote.world = world
        world.onAway = { away in DispatchQueue.main.async { onAway(away) } }
        world.onTouchSlo = onTouch
        world.onWalk = { [remote] share, time in remote.walked(share, time) }
        world.onArrive = { DispatchQueue.main.async { onArrive() } }
        world.held = held
        world.show(scene)
        world.setActive(active)
    }
    static func dismantleUIView(_ world: RoadWorld, coordinator: ()) { world.setActive(false) }
}
