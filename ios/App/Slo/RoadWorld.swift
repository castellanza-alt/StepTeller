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
        /// Standing, or in her shell (T-085). Who sets it knows that she is not walking.
        var shell = SloBed.Shell.up
        /// What comes down from the sky today (`Feast`).
        var falls = Feast.Falls.snow
        var wear = Feast.Wear.nothing
        /// The fireworks of this opening (`Fireworks`); nil: none.
        var fires: Int?
        /// Where the signs over the sky begin.
        var top: CGFloat = 0
        /// The mountain and the town of a feast; none: the usual ones.
        var backdrop: Feast.Backdrop?
        /// A celebration is on: the world comes closer around her feet.
        var focus: Focus?
        var party: Bool { focus != nil }
        /// How far Slo has gone on from where the road leaves her, towards the pole.
        var forward: CGFloat = 0
        /// White rays behind her.
        var rays = false
        /// The big flag would stand behind the Jolly card.
        var flagHidden = false
        var card: Card?
        /// The Jolly card of the Home, where the earned one flies.
        var ticket = CGPoint.zero
        /// Where she was left and where she is going (0…1): the first frame is already there.
        var start = 0.0, end = 0.0
        var still = false            // Reduce Motion
        // the introduction, on the same road
        /// How large she is: the world is not.
        var size: CGFloat = 1
        /// She has yet to come; then the seconds she takes to appear.
        var hidden = false
        var appears = 0.0
    }

    /// What stands at `anchor` on the usual screen goes to `x`, `zoom` times larger (points of a 393-wide screen).
    struct Focus: Equatable { var anchor: CGFloat, x: CGFloat, zoom: CGFloat }
    enum Card { case earned, used, gift }

    // events
    var onAway: (Bool) -> Void = { _ in }
    var onTouchSlo: () -> Void = {}
    var onArrive: () -> Void = {}
    /// The sky is worth a cheer.
    var onCheer: () -> Void = {}
    /// How much of the walk is done, 0…1, and the seconds she has been walking (nil: there at once).
    var onWalk: (Double, CFTimeInterval?) -> Void = { _, _ in }

    let slo = SloFigure(frame: CGRect(origin: .zero, size: SloFigure.size))
    private let scroll = UIScrollView()
    private let art = UIView()
    private let painted = PaintedRoad()
    private let flag = CALayer()
    private let rays = CAGradientLayer()
    private let card = CALayer(), bow = CALayer()
    /// Slo's steps towards the pole, and back when the party is over.
    private var forward: CGFloat = 0
    private var backing: Task<Void, Never>?
    private var mirrored = false
    /// She has run off the screen: how far.
    private var off: CGFloat = 0

    private(set) var scene = Scene()
    private var laid = false
    private var flagLook: (light: SloLight, k: CGFloat, waves: Bool)?
    private var flagWaves: CAKeyframeAnimation?
    private var waving = false
    private var k: CGFloat { max(bounds.width, 1) / 393 }
    private var z: CGFloat { k * PaintedRoad.zoom }
    private var road: CGFloat { painted?.map.road ?? 2107 }
    var length: CGFloat { road }
    /// Where she stands, 0…1.
    var place: Double { Double(at / road) }
    private var screenX: CGFloat { Self.sloX }
    /// Where Slo stands on the screen, from the left.
    static var sloX: CGFloat { PaintedRoad.map?.slo ?? 112 }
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
    private var home: CGFloat { at }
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
        if let painted {
            art.layer.addSublayer(painted.layer)
            painted.onCheer = { [weak self] in self?.onCheer() }
        }
        rays.opacity = 0
        art.layer.addSublayer(rays)
        art.layer.addSublayer(flag)
        addSubview(slo)
        card.isHidden = true
        card.addSublayer(bow)
        layer.insertSublayer(card, above: art.layer)          // in front of the world, behind Slo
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
        let old = scene, wasAt = (slo: slo.center, art: art.transform)
        scene = new
        if !laid {
            let end = CGFloat(new.end) * road
            at = new.still ? end : CGFloat(new.start) * road
            camera = at
        }
        slo.light = new.light
        slo.wear = new.wear
        slo.calm = new.still
        slo.shell = new.shell
        build()
        if old.feet != new.feet || old.focus != new.focus || old.forward != new.forward { arrange(from: old, wasAt) }
        if old.size != new.size {
            // `build` has already put her where the new size wants her: from where she was, or her feet leave the road
            if !isWalking, old.feet == new.feet, old.focus == new.focus { slo.center = wasAt.slo }
            UIView.animate(withDuration: window == nil || new.still ? 0 : 0.4, delay: 0, options: .curveEaseInOut) { self.layoutSlo() }
        }
        if old.hidden != new.hidden { UIView.animate(withDuration: new.hidden ? 0 : new.appears) { self.slo.alpha = new.hidden ? 0.01 : 1 } }          // drawn, not seen
        dress(from: old)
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
        painted?.seen = on
        slo.paused = !on
        #if DEBUG
        if on { tour() }
        #endif
        if on { runIfNeeded() } else {
            finishMoves()
            endStroll()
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
            if backing == nil { slo.walking = false }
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
        slo.running = runs
        settle(now: !going)          // she may start far from the last picture
        onWalk(0, 0)
        run()
    }

    /// She is there at once, with the whole landscape of now: for what changes behind a picture of the screen.
    func stand(at fraction: Double) {
        walk = nil; waiting = nil; glide = nil; homing = nil
        loose = false
        off = 0
        slo.walking = false
        at = CGFloat(fraction) * road
        camera = home
        painted?.renew(camera)
        settle(now: true)
        layoutSlo()
    }

    /// She runs out of the screen.
    func runOff(in time: Double) {
        guard active, !scene.still else { return }
        slo.running = true
        slo.walking = true
        UIView.animate(withDuration: time, delay: 0, options: .curveEaseIn) {
            self.off = self.bounds.width - self.slo.center.x + SloFigure.size.width * self.z / 2
            self.layoutSlo()
        }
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
    /// The finger, or a look ahead, has gone away from her.
    var isAway: Bool { away }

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
        slo.center = sloCenter
        let isAway = abs(camera - at) > 20 && !scene.party && (loose || (homing != nil && !afterParty))
        if isAway != away { away = isAway; onAway(isAway) }
    }

    private var scrolling: Bool { scroll.isTracking || scroll.isDecelerating }

    private var sloCenter: CGPoint {
        // her feet, not the centre of her frame, stand on the road
        var x = (screenX + forward) * k + (at - camera) * z + off
        if let f = scene.focus { x = f.x * k + (x - f.anchor * k) * f.zoom }
        return CGPoint(x: x, y: scene.feet + (SloFigure.size.height / 2 - SloFigure.feet.y) * z * zoom * scene.size)
    }
    private var zoom: CGFloat { scene.focus?.zoom ?? 1 }
    /// Slo and the world around her feet.
    private func layoutSlo() {
        let z = z * zoom * scene.size
        slo.transform = CGAffineTransform(scaleX: mirrored ? -z : z, y: z)
        slo.center = sloCenter
        guard let f = scene.focus else { art.transform = .identity; return }
        let c = CGPoint(x: bounds.midX, y: bounds.midY)
        art.transform = CGAffineTransform(a: f.zoom, b: 0, c: 0, d: f.zoom, tx: f.x * k - c.x - f.zoom * (f.anchor * k - c.x),
                                          ty: (scene.feet - c.y) * (1 - f.zoom))
    }

    // MARK: celebrations

    /// To the places of the new scene: the leap to the pole, the world closer or back, her walk home.
    private func arrange(from old: Scene, _ wasAt: (slo: CGPoint, art: CGAffineTransform)) {
        let over = old.party && !scene.party, before = forward, strolling = backing != nil
        endStroll()
        guard old.party || scene.party || old.forward != scene.forward else {
            // the panel of the Home moved, and at once: the world with it
            layoutSlo()
            return
        }
        guard laid, window != nil, active, !scene.still else {
            if laid, window != nil {
                let fade = CATransition()
                fade.duration = 0.3
                layer.add(fade, forKey: "party")
            }
            forward = scene.forward
            layoutSlo()
            return
        }
        // the painted world is already laid on the new line: everything starts from where it was seen
        if !strolling { slo.center = wasAt.slo }
        art.transform = wasAt.art.translatedBy(x: 0, y: old.feet - scene.feet)
        if !scene.rays {
            // the rays going away stay with the world
            CATransaction.begin()
            CATransaction.setDisableActions(true)
            rays.position.y += scene.feet - old.feet
            CATransaction.commit()
        }
        if over, before > 0 {
            forward = before
            UIView.animate(withDuration: 0.35, delay: 0, options: .curveEaseInOut) { self.layoutSlo() }
            strollBack()
            return
        }
        if scene.party, before - scene.forward > 20 {
            // from the goal to a Jolly where the world is not enlarged: she is at her place at once, with a fade
            let fade = CATransition()
            fade.duration = 0.3
            layer.add(fade, forKey: "party")
            forward = scene.forward
            layoutSlo()
            return
        }
        forward = scene.forward
        let leaps = old.focus == scene.focus && old.feet == scene.feet
        let time = leaps ? 0.47 : over ? 0.35 : old.party ? 0.3 : scene.flagHidden ? 0.45 : 0.4
        UIView.animate(withDuration: time, delay: 0, options: .curveEaseInOut) { self.layoutSlo() }
    }

    /// How long she takes to walk back from the pole.
    static func backTime(_ forward: CGFloat) -> Double { forward / (SloFigure.walkingSpeed * PaintedRoad.zoom) }
    private func strollBack() {
        backing = Task { [weak self] in
            try? await Task.sleep(for: .seconds(0.35))
            guard let self, !Task.isCancelled else { return }
            let time = Self.backTime(self.forward)
            // she turns, walks and turns again
            self.mirrored = true
            self.layoutSlo()
            self.slo.running = false
            self.slo.walking = true
            UIView.animate(withDuration: time, delay: 0, options: .curveLinear) { self.forward = 0; self.layoutSlo() }
            try? await Task.sleep(for: .seconds(time))
            if !Task.isCancelled { self.endStroll() }
        }
    }
    private func endStroll() {
        guard let backing else { return }
        backing.cancel()
        self.backing = nil
        mirrored = false
        forward = scene.forward
        slo.layer.removeAllAnimations()
        if walk == nil { slo.walking = false }
        layoutSlo()
    }

    /// Rays, flag and Jolly card.
    private func dress(from old: Scene) {
        if old.rays != scene.rays || old.focus != scene.focus {
            if scene.rays { layRays() }
            CATransaction.begin()
            CATransaction.setAnimationDuration(old.rays && !scene.rays ? 0.35 : 0.3)
            rays.opacity = scene.rays ? 1 : 0
            CATransaction.commit()
        }
        if old.flagHidden != scene.flagHidden {
            CATransaction.begin()
            CATransaction.setAnimationDuration(0.3)
            flag.opacity = scene.flagHidden ? 0 : 1
            CATransaction.commit()
        }
        if old.card != scene.card { if let new = scene.card { land(new) } else { dismiss(old) } }
    }

    /// 22 wedges from her, clear in the middle; still, on top of the painted world.
    private func layRays() {
        guard let f = scene.focus else { return }
        let reach: CGFloat = 900 * k
        CATransaction.begin()
        CATransaction.setDisableActions(true)
        if rays.mask == nil {
            var random = SeededRandom(seed: 4)
            let path = CGMutablePath(), c = CGPoint(x: reach, y: reach)
            for i in 0..<22 {
                let a = CGFloat(i) * 2 * .pi / 22 + .random(in: -0.05...0.05, using: &random), b = a + .random(in: 0.07...0.16, using: &random)
                path.addLines(between: [c, CGPoint(x: c.x + reach * cos(a), y: c.y + reach * sin(a)), CGPoint(x: c.x + reach * cos(b), y: c.y + reach * sin(b))])
                path.closeSubpath()
            }
            let wedges = CAShapeLayer()
            wedges.path = path
            rays.mask = wedges
            rays.type = .radial
            rays.startPoint = CGPoint(x: 0.5, y: 0.5)
            rays.endPoint = CGPoint(x: 1, y: 1)
            let white = UIColor(Comic.white)
            rays.colors = [white.withAlphaComponent(0).cgColor, white.withAlphaComponent(0.3).cgColor, white.withAlphaComponent(0.3).cgColor]
            rays.locations = [NSNumber(value: 86.0 / 900), NSNumber(value: 215.0 / 900), 1]
            rays.bounds = CGRect(x: 0, y: 0, width: 2 * reach, height: 2 * reach)
        }
        // the world is enlarged and they are not
        rays.transform = CATransform3DMakeScale(1 / f.zoom, 1 / f.zoom, 1)
        rays.position = CGPoint(x: (f.anchor + (scene.flagHidden ? 48 / f.zoom : 0)) * k, y: scene.feet - 165 * k / f.zoom)
        CATransaction.commit()
    }

    private static let cardBox = CGRect(x: -16, y: -22, width: 132, height: 172)
    private func land(_ kind: Card) {
        guard let f = scene.focus else { return }
        let box = Self.cardBox, size = CGSize(width: box.width * k, height: box.height * k), tilt = 9 * CGFloat.pi / 180, scale = 0.97 * f.zoom
        CATransaction.begin()
        CATransaction.setDisableActions(true)
        defer { CATransaction.commit() }
        card.removeAllAnimations()
        bow.removeAllAnimations()
        if card.contents == nil { card.contents = ComicImage.make(box, u: k * 1.18) { $0.bigJolly() } }
        if kind == .gift, bow.contents == nil { bow.contents = ComicImage.make(box, u: k * 1.18) { $0.bow() } }
        bow.isHidden = kind != .gift
        card.bounds = CGRect(origin: .zero, size: size)
        // the middle of the card in its box, and the knot in the bow's
        card.anchorPoint = CGPoint(x: (48 - box.minX) / box.width, y: (68 - box.minY) / box.height)
        bow.anchorPoint = CGPoint(x: (48 - box.minX) / box.width, y: (28 - box.minY) / box.height)
        bow.bounds = card.bounds
        bow.position = CGPoint(x: bow.anchorPoint.x * size.width, y: bow.anchorPoint.y * size.height)
        // the Designer gives the corner around which it is tilted
        let corner = CGPoint(x: f.x + 81 * f.zoom, y: -210 * f.zoom)
        let place = CGPoint(x: (corner.x + (48 * cos(tilt) - 68 * sin(tilt)) * scale) * k, y: scene.feet + (corner.y + (48 * sin(tilt) + 68 * cos(tilt)) * scale) * k)
        card.position = place
        card.opacity = 1
        card.isHidden = false
        card.setValue(scale, forKeyPath: "transform.scale")
        card.setValue(tilt, forKeyPath: "transform.rotation.z")
        guard active, !scene.still else { return }

        func animate(_ key: String, _ values: [CGFloat], _ times: [Double], _ duration: Double, on layer: CALayer) {
            let a = CAKeyframeAnimation(keyPath: key)
            a.values = values
            a.keyTimes = times.map { NSNumber(value: $0) }
            a.duration = duration
            a.timingFunctions = Array(repeating: CAMediaTimingFunction(name: .easeInEaseOut), count: values.count - 1)
            layer.add(a, forKey: key)
        }
        switch kind {
        case .earned:
            // once around, and a small bump when it stops
            animate("position.y", [-120 * k, place.y], [0, 1], 0.55, on: card)
            animate("transform.rotation.z", [tilt - 2 * .pi, tilt], [0, 1], 0.55, on: card)
            animate("transform.scale", [scale, scale, scale * 1.08, scale], [0, 0.75, 0.86, 1], 0.72, on: card)
        case .gift:
            let swing = 8 * CGFloat.pi / 180
            animate("position.y", [-120 * k, place.y], [0, 1], 0.55, on: card)
            animate("transform.rotation.z", [tilt - swing, tilt + swing, tilt - swing / 2, tilt], [0, 0.4, 0.75, 1], 0.7, on: card)
            animate("transform.scale.y", [1, 1, 0.7, 1.2, 1], [0, 0.6, 0.72, 0.86, 1], 0.9, on: bow)
        case .used:
            // slowly, from behind her
            animate("position.x", [sloCenter.x, place.x], [0, 1], 0.5, on: card)
            animate("position.y", [scene.feet - 85 * k * f.zoom, place.y], [0, 1], 0.5, on: card)
            animate("transform.scale", [scale * 0.5, scale], [0, 1], 0.5, on: card)
        }
    }

    /// Into the card of the Home, or away.
    private func dismiss(_ old: Scene) {
        let flies = !scene.party && old.card != .used && active && !scene.still
        CATransaction.begin()
        CATransaction.setAnimationDuration(flies ? 0.4 : 0.3)
        CATransaction.setAnimationTimingFunction(CAMediaTimingFunction(name: .easeIn))
        if flies {
            card.position = scene.ticket
            card.setValue(0.2, forKeyPath: "transform.scale")
            card.setValue(-4 * CGFloat.pi / 180, forKeyPath: "transform.rotation.z")
            let fade = CAKeyframeAnimation(keyPath: "opacity")
            fade.values = [1, 1, 0]
            fade.keyTimes = [0, 0.8, 1]
            fade.duration = 0.4
            card.add(fade, forKey: "opacity")
            CATransaction.setDisableActions(true)
        }
        card.opacity = 0
        CATransaction.commit()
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
        let z = z * zoom
        let feet = CGPoint(x: slo.center.x, y: scene.feet)
        // lying she is longer and lower
        let body = slo.shell.isDown ? CGRect(x: -86, y: -105, width: 154, height: 115) : CGRect(x: -62, y: -180, width: 124, height: 190)
        if body.applying(CGAffineTransform(scaleX: z, y: z)).offsetBy(dx: feet.x, dy: feet.y).contains(p) { onTouchSlo() }
        else if away { returnLater() }
    }

    // MARK: building

    override func layoutSubviews() {
        super.layoutSubviews()
        guard bounds.width > 0 else { return }
        art.bounds = bounds          // it may be enlarged: never its frame
        art.center = CGPoint(x: bounds.midX, y: bounds.midY)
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
        painted?.lay(light: scene.light, falls: scene.falls, backdrop: scene.backdrop, still: scene.still, at: PaintedRoad.Place(size: bounds.size, feet: scene.feet, k: k, moon: scene.moon, top: scene.top), camera: camera)
        painted?.fire(scene.fires, still: scene.still)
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

/// Handle SwiftUI uses to talk to the world, and what goes along with Slo's walk: the strip of the day and its numbers.
@MainActor
final class WorldRemote {
    fileprivate(set) weak var world: RoadWorld?
    /// The hours under the road.
    weak var hours: HourStrip?
    /// What the hours last showed: made again after a celebration, they are already there.
    var hoursShown: DayHours?
    let count = DayCount()
    private var trip: (from: Double, to: Double, before: Int, after: Int) = (0, 0, 0, 0)
    private var tapped = false

    func gesture(_ g: SloFigure.Gesture) { world?.slo.perform(g) }
    func talk(_ on: Bool) { world?.slo.talking = on }
    var isWalking: Bool { world?.isWalking ?? false }
    func back() { world?.returnToSlo() }
    var isAway: Bool { world?.isAway ?? false }
    /// Slo is still a picture, and the animated one is coming.
    var isLoading: Bool { world?.slo.isLoading ?? false }
    /// The next stop, the flag (1), or with the day done (`nil`) back at home.
    func ahead(to fraction: Double?) { world?.lookAhead(to: fraction) }

    var place: Double? { world?.place }
    func stand(at place: Double) { world?.stand(at: place) }

    // the introduction
    func runOff(in time: Double) { world?.runOff(in: time) }
    func hide() { world?.slo.alpha = 0.01 }
    /// Where she starts from, for that long a walk.
    func before(_ place: Double, _ seconds: Double) -> Double {
        place - max(0, seconds - SloFigure.blend) * Double(SloFigure.walkingSpeed / (world?.length ?? 2107))
    }
    /// What `count` gets to with the walk of the introduction: not steps of anybody, only how far she is.
    static let strollSteps = 1_000
    /// A few steps that end at `place`.
    func stroll(to place: Double, for seconds: Double) {
        guard let world else { return }
        let start = before(place, seconds)
        trip = (start, place, 0, Self.strollSteps)
        tapped = true          // no touch: nothing has been reached
        world.go(from: start, to: place, news: true)
    }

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
        let there = share >= 1, from = trip.from, x = there ? trip.to : from + (trip.to - from) * share
        let n = there ? trip.after : trip.before + Int(Double(trip.after - trip.before) * share)
        let before: Double = count.share ?? from, stops: [Double] = DayLine.quarters + [1]
        var reached = false
        for stop in stops {
            let near: Double = stop - 1e-6
            if before < near, x >= near { reached = true }
        }
        count.show(n, share: x, fades: world?.scene.still ?? false)
        if time == nil { hours?.alone() } else { hours?.follow(share) }
        // one touch, even with more stops together; never for what was already there
        if reached, !tapped, trip.after > trip.before, UIApplication.shared.applicationState == .active { tapped = true; Haptic.light() }
    }
}

struct RoadWorldView: UIViewRepresentable {
    let scene: RoadWorld.Scene
    let active: Bool
    var held = false
    /// The opening face is over it.
    var behind = false
    let remote: WorldRemote
    let onAway: (Bool) -> Void
    let onTouch: () -> Void
    let onArrive: () -> Void
    var onCheer: () -> Void = {}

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
        world.onCheer = onCheer
        world.held = held
        world.slo.waits = behind
        world.show(scene)
        world.setActive(active)
    }
    static func dismantleUIView(_ world: RoadWorld, coordinator: ()) { world.setActive(false) }
}
