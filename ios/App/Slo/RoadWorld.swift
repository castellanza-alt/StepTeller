import StepTellerCore
import SwiftUI
import UIKit

/// The Home's road (T-039 §5): the painted world on Core Animation layers, moved by the finger (a scroll view with nothing
/// in it) and by Slo's walk. SwiftUI never redraws while it moves: per frame only the position of four groups changes.
/// Horizontal measures in points of a 393-wide screen, times `k`.
@MainActor
final class RoadWorld: UIView, UIScrollViewDelegate {
    struct Scene: Equatable {
        var light = SloLight.day
        var stops: [Double] = []
        /// Line of the feet, from the top.
        var feet: CGFloat = 640
        /// Lower edge of the top bar: sun, moon and clouds stay between it and Slo's bubble.
        var top: CGFloat = 120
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

    let slo = SloFigure(frame: CGRect(origin: .zero, size: SloFigure.size))
    private let scroll = UIScrollView()
    private let sky = CAGradientLayer()
    private let stars = CALayer(), moon = CALayer(), clouds = CALayer()
    private let far = CALayer(), near = CALayer(), front = CALayer(), meadow = CALayer()
    private let blades = CALayer()
    private let prints = [CAReplicatorLayer(), CAReplicatorLayer()]
    private var pennants: [(layer: CALayer, x: CGFloat, taken: Bool)] = []
    private let art = UIView()
    private let map = WorldMap.shared

    private(set) var scene = Scene()
    private var built: (light: SloLight, stops: [Double], size: CGSize, sky: CGFloat)?
    private var k: CGFloat { max(bounds.width, 1) / 393 }
    /// In a celebration Slo stands at the centre: the road moves under her, so the footprints end at her feet; for the
    /// goal the flag stays beside her.
    private var partyShift: CGFloat { !scene.party ? 0 : scene.partyAtFlag ? -84 : -65.5 }
    #if DEBUG
    /// Trial of the illustrated world (T-041): takes the place of everything painted.
    private let painted = PaintedRoad()
    private var road: CGFloat { painted?.length ?? map?.strada_lunga ?? 1572 }
    #else
    private var road: CGFloat { map?.strada_lunga ?? 1572 }
    #endif
    private var rest: CGFloat { map?.slo_schermo_x ?? 131 }
    private var maxCamera: CGFloat { road + rest }

    /// Slo along the road and left edge of the view, in points from home.
    private var at: CGFloat = 0
    private var camera: CGFloat = 0
    private var away = false
    private var driving = false                    // `scroll` moved by code, not by the finger
    private var link: CADisplayLink?
    private var walk: Move?
    private var glide: Move?
    private var comeBack: Task<Void, Never>?
    private var active = false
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
        for l in [sky, stars, moon, clouds, meadow, far, near, front] { l.anchorPoint = .zero; art.layer.addSublayer(l) }
        #if DEBUG
        if let painted { painted.layer.anchorPoint = .zero; art.layer.addSublayer(painted.layer) }
        #endif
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
        NotificationCenter.default.addObserver(self, selector: #selector(refreshLoops), name: UIApplication.willEnterForegroundNotification, object: nil)
    }
    required init?(coder: NSCoder) { fatalError() }

    // MARK: state from SwiftUI

    func show(_ new: Scene) {
        guard new != scene || built == nil else { return }
        let old = scene
        scene = new
        if built == nil {
            let end = CGFloat(new.end) * road
            at = new.still ? end : max(CGFloat(new.start) * road, end - Self.longestWalk)
            camera = at
        }
        slo.light = new.light
        slo.asleep = new.asleep && walk == nil
        slo.calm = new.still
        if old.light != new.light, built != nil {
            let fade = CATransition()
            fade.duration = 0.8
            art.layer.add(fade, forKey: "light")
        }
        build()
        if old.feet != new.feet || old.party != new.party {
            let move = { self.layoutSlo() }
            if built != nil, window != nil, !new.still { UIView.animate(withDuration: 0.45, delay: 0, options: .curveEaseInOut, animations: move) } else { move() }
        }
        if old.party != new.party {
            comeBack?.cancel()
            moveCamera(to: at + partyShift, time: 0.45)
            scroll.isUserInteractionEnabled = !new.party
        }
    }

    /// On screen, in the foreground, not covered: otherwise everything is still.
    func setActive(_ on: Bool) {
        guard on != active else { return }
        active = on
        slo.paused = !on
        #if DEBUG
        if on { tour() }
        #endif
        if on { refreshLoops(); runIfNeeded() } else {
            finishMoves()
            comeBack?.cancel()
            stopLoops()
            if away { camera = at; settle() }
        }
    }

    /// Slo goes from where she was to `target` (0…1) at the pace of her feet: a short stretch walking, a longer one
    /// running; at most 3.5 s, so a very long road starts nearer.
    func go(from start: Double, to target: Double) {
        let end = CGFloat(target) * road, begin = CGFloat(start) * road
        guard !scene.still, active, end - begin > 9 else {
            if abs(end - at) > 0.5, scene.still, window != nil {
                let fade = CATransition(); fade.duration = 0.3
                art.layer.add(fade, forKey: "jump")
            }
            walk = nil
            slo.walking = false
            slo.asleep = scene.asleep
            at = end
            if scene.party { camera = end + partyShift; glide = nil } else if !away { camera = end }
            settle()
            onArrive()
            return
        }
        let from = max(begin, end - Self.longestWalk)
        let runs = end - from > 112
        let speed = runs ? SloFigure.runningSpeed : SloFigure.walkingSpeed
        at = from
        if !away { camera = from }
        walk = Move(from: from, to: end, start: CACurrentMediaTime() + 0.35,
                    duration: (end - from) / speed + SloFigure.blend, pace: .steps(SloFigure.blend))
        slo.asleep = false
        slo.running = runs
        settle()
        run()
    }

    func lookAhead(stop: CGFloat?) {
        guard map != nil else { return }
        let target = stop.map { $0 + 115 - 262 } ?? 0        // the object at two thirds; done: back towards home
        moveCamera(to: min(maxCamera, max(0, stop == nil ? target : max(at + 60, target))), time: stop == nil ? 1.6 : 0.9)
        returnLater()
    }

    private static let longestWalk: CGFloat = 330

    var isWalking: Bool { walk != nil }

    func returnToSlo() {
        comeBack?.cancel()
        moveCamera(to: at, time: 0.7)
    }

    /// x of a stop, or of the flag (nil).
    func position(ofStop fraction: Double?) -> CGFloat { rest + CGFloat(fraction ?? 1) * road }

    // MARK: moving

    private func moveCamera(to x: CGFloat, time: Double) {
        scroll.setContentOffset(scroll.contentOffset, animated: false)       // stops the finger's throw
        if scene.still || !active {
            let fade = CATransition(); fade.duration = 0.3
            art.layer.add(fade, forKey: "jump")
            camera = x
            settle()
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
    }
    private func runIfNeeded() { if walk != nil || glide != nil { run() } }

    fileprivate func tick() {
        let now = link?.targetTimestamp ?? CACurrentMediaTime()
        #if DEBUG
        let began = CACurrentMediaTime()
        defer { RoadMeter.shared.moved(CACurrentMediaTime() - began) }
        #endif
        var arrived = false
        // her legs first: at a cold launch the animated Slo may still be on her way
        if let w = walk, now < w.start + SloFigure.blend, slo.isLoading { walk?.start = now + 0.1 }
        if let walk {
            let (x, done) = walk.value(now)
            at = x
            slo.walking = walk.steps(now)
            if scene.party { camera = x + partyShift; glide = nil } else if !away, glide == nil { camera = x }
            if done { self.walk = nil; arrived = true }
        }
        if let glide {
            let (x, done) = glide.value(now)
            camera = x
            if done { self.glide = nil }
        }
        settle()
        if arrived {
            slo.walking = false
            slo.asleep = scene.asleep
            onArrive()
        }
        if walk == nil, glide == nil { link?.invalidate(); link = nil }
    }

    private func finishMoves() {
        link?.invalidate(); link = nil
        if let walk { at = walk.to; self.walk = nil; camera = scene.party ? at + partyShift : at; slo.walking = false; onArrive() }
        if let glide { camera = glide.to; self.glide = nil }
        settle()
    }

    /// Puts everything where `at` and `camera` say.
    private func settle() {
        CATransaction.begin()
        CATransaction.setDisableActions(true)
        let y = scene.feet
        let c = camera
        #if DEBUG
        painted?.place(c)
        #endif
        far.position = CGPoint(x: -c * 0.25 * k, y: y)
        near.position = CGPoint(x: -c * 0.55 * k, y: y)
        front.position = CGPoint(x: -c * k, y: y)
        for (i, group) in (clouds.sublayers ?? []).enumerated() where map?.cielo.nuvole.indices.contains(i) == true {
            let f = scene.still ? 0 : map?.cielo.nuvole[i].f ?? 0
            group.position = CGPoint(x: -(c * f).truncatingRemainder(dividingBy: Self.skyTurn) * k, y: 0)
        }
        updatePrints()
        updatePennants()
        CATransaction.commit()
        if !scrolling {
            driving = true
            scroll.contentOffset = CGPoint(x: camera * k, y: 0)
            driving = false
        }
        if !scene.party { slo.center = sloCenter }
        let isAway = abs(camera - at) > 20 && !scene.party
        if isAway != away { away = isAway; onAway(isAway) }
    }

    private var scrolling: Bool { scroll.isTracking || scroll.isDecelerating }

    private var sloCenter: CGPoint {
        // her feet, not the centre of her frame, stand on the road
        let z = k * (scene.party ? scene.partyScale : 1)
        let x = scene.party ? 196.5 * k : (rest + at - camera) * k
        return CGPoint(x: x, y: scene.feet + (SloFigure.size.height / 2 - SloFigure.feet.y) * z)
    }
    private func layoutSlo() {
        let z = k * (scene.party ? scene.partyScale : 1)
        slo.transform = CGAffineTransform(scaleX: z, y: z)
        slo.center = sloCenter
    }

    // MARK: finger

    func scrollViewWillBeginDragging(_ scrollView: UIScrollView) { glide = nil; comeBack?.cancel() }
    func scrollViewDidScroll(_ scrollView: UIScrollView) {
        guard !driving, scrolling else { return }
        camera = min(maxCamera + 60, max(-100, scroll.contentOffset.x / k))
        settle()
    }
    func scrollViewDidEndDragging(_ scrollView: UIScrollView, willDecelerate: Bool) { if !willDecelerate { rested() } }
    func scrollViewDidEndDecelerating(_ scrollView: UIScrollView) { rested() }
    private func rested() { if away { returnLater() } else { returnToSlo() } }

    @objc private func tapped(_ tap: UITapGestureRecognizer) {
        let p = tap.location(in: self)
        let z = k * (scene.party ? scene.partyScale : 1)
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
        guard bounds.width > 0, let map else { return }
        CATransaction.begin()
        CATransaction.setDisableActions(true)
        defer { CATransaction.commit() }
        scroll.contentSize = CGSize(width: bounds.width + maxCamera * k, height: 1)
        #if DEBUG
        if let painted {
            built = (scene.light, scene.stops, bounds.size, skyKey)
            backgroundColor = UIColor(SloPalette.of(.day).ink)
            painted.lay(light: scene.light, size: bounds.size, feet: scene.feet, k: k, camera: camera)
            settle()
            return
        }
        #endif
        if let built, built.light == scene.light, built.stops == scene.stops, built.size == bounds.size, built.sky == skyKey {
            meadow.frame = CGRect(x: 0, y: scene.feet + 80 * k, width: bounds.width, height: max(0, bounds.height - scene.feet - 80 * k))
            settle()
            return
        }
        built = (scene.light, scene.stops, bounds.size, skyKey)
        let light = scene.light, c = SloPalette.of(light)
        sky.frame = bounds
        sky.colors = [UIColor(c.skyTop).cgColor, UIColor(c.skyBottom).cgColor]
        sky.locations = [0, 0.62]
        meadow.backgroundColor = UIColor(c.meadow).cgColor
        meadow.frame = CGRect(x: 0, y: scene.feet + 80 * k, width: bounds.width, height: max(0, bounds.height - scene.feet - 80 * k))
        for l in [stars, clouds, far, near, front] { l.sublayers?.forEach { $0.removeFromSuperlayer() } }
        placeSky()
        pieces("colline_lontane").forEach(far.addSublayer)
        pieces("colline_vicine").forEach(near.addSublayer)
        pieces("primo_piano").forEach(front.addSublayer)

        blades.sublayers?.forEach { $0.removeFromSuperlayer() }
        blades.position = CGPoint(x: map.mulino.x * k, y: map.mulino.y * k)
        // the blades turn round the hub: their pieces are placed from there, not from the start of the road
        pieces("pale", x: -map.mulino.x, y: -map.mulino.y).forEach(blades.addSublayer)
        front.addSublayer(blades)

        pennants = []
        let names = map.oggetti_tappe["\(scene.stops.count)"] ?? []
        for (i, fraction) in scene.stops.enumerated() where names.indices.contains(i) {
            let x = rest + CGFloat(fraction) * road
            pieces(names[i], x: x + map.oggetto_dx).forEach(front.addSublayer)
            let taken = at >= CGFloat(fraction) * road - 1
            let pennant = CALayer()
            pennant.position = CGPoint(x: (x + map.gagliardetto_dx) * k, y: 0)
            front.addSublayer(pennant)
            pennants.append((pennant, CGFloat(fraction) * road, taken))
            dress(pennant, taken)
        }
        pieces("asta", x: map.bandierina_x).forEach(front.addSublayer)
        pieces("bandiera", x: map.bandierina_x).forEach { flag in
            flag.name = "flag"
            pin(flag, at: CGPoint(x: map.bandierina_x * k, y: flag.frame.midY))
            front.addSublayer(flag)
        }
        for i in 1...8 {
            let name = "fiori_\(i)"
            pieces(name).forEach { flower in
                if let p = map.perni[name], p.count == 2 { pin(flower, at: CGPoint(x: p[0] * k, y: p[1] * k)) }
                flower.name = "flower"
                front.addSublayer(flower)
            }
        }
        for (i, row) in prints.enumerated() {
            row.sublayers?.forEach { $0.removeFromSuperlayer() }
            let print = CALayer()
            let image = Self.footprint
            print.contents = image.cgImage
            print.contentsScale = image.scale
            print.frame = CGRect(x: (78 + CGFloat(i) * 13 - 7) * k, y: ((i == 0 ? 5 : -4) - 4) * k, width: 18 * k, height: 8 * k)
            row.addSublayer(print)
            row.instanceTransform = CATransform3DMakeTranslation(26 * k, 0, 0)
            front.addSublayer(row)
        }
        refreshLoops()
        settle()
    }

    private var skyKey: CGFloat { scene.feet - scene.top }

    private func placeSky() {
        stars.sublayers?.forEach { $0.removeFromSuperlayer() }
        moon.sublayers?.forEach { $0.removeFromSuperlayer() }
        clouds.sublayers?.forEach { $0.removeFromSuperlayer() }
        if let sky = map?.cielo {
            // free sky, from 290 above the feet to the top bar
            let free = max(40, (scene.feet - scene.top) / k - 290)
            func height(_ p: WorldMap.InSky) -> CGFloat { scene.feet / k - 290 - p.q * free }
            let light = scene.light == .day ? sky.sole_giorno : scene.light == .evening ? sky.sole_sera : sky.luna_notte
            pieces(light.nome, x: light.x, y: height(light)).forEach(moon.addSublayer)
            for cloud in sky.nuvole {
                // the group follows the road, the drift inside it turns for ever: three copies always fill the screen
                let group = CALayer(), drift = CALayer()
                drift.name = "drift"
                for turn in -1...1 { pieces(cloud.nome, x: cloud.x + CGFloat(turn) * Self.skyTurn, y: height(cloud)).forEach(drift.addSublayer) }
                group.addSublayer(drift)
                clouds.addSublayer(group)
            }
        }
        guard scene.light == .night else { return }
        var random = SeededRandom(seed: 4)
        for _ in 0..<26 {
            let star = CALayer(), d = CGFloat.random(in: 2...4, using: &random)
            star.frame = CGRect(x: .random(in: 10...bounds.width - 10, using: &random), y: .random(in: 0.12...0.5, using: &random) * bounds.height, width: d, height: d)
            star.cornerRadius = d / 2
            star.backgroundColor = SloPalette.star.cgColor
            star.opacity = .random(in: 0.4...1, using: &random)
            stars.addSublayer(star)
        }
    }

    /// Layers of a painted object with its origin in (x, y), in points of the group.
    private func pieces(_ name: String, x: CGFloat = 0, y: CGFloat = 0, light: SloLight? = nil) -> [CALayer] {
        guard let l = map?.layer(name, light ?? scene.light) else { return [] }
        return l.pezzi.compactMap { piece in
            guard let image = WorldArt.image(piece.file) else { return nil }
            let layer = CALayer()
            layer.contents = image.cgImage
            layer.frame = CGRect(x: (x + piece.x) * k, y: (y + l.y) * k, width: piece.w * k, height: l.h * k)
            return layer
        }
    }

    private func pin(_ layer: CALayer, at p: CGPoint) {
        let f = layer.frame
        layer.anchorPoint = CGPoint(x: (p.x - f.minX) / f.width, y: (p.y - f.minY) / f.height)
        layer.position = p
    }

    private func dress(_ pennant: CALayer, _ taken: Bool) {
        pennant.sublayers?.forEach { $0.removeFromSuperlayer() }
        pieces(taken ? "gagliardetto_rosso" : "gagliardetto_bianco").forEach(pennant.addSublayer)
    }

    /// The white pennant turns red, with a jump, when Slo gets there.
    private func updatePennants() {
        for i in pennants.indices {
            let taken = at >= pennants[i].x - 1
            guard taken != pennants[i].taken else { continue }
            pennants[i].taken = taken
            dress(pennants[i].layer, taken)
            guard taken, walk != nil, !scene.still else { continue }
            let jump = CAKeyframeAnimation(keyPath: "transform.scale")
            jump.values = [1, 1.25, 1]
            jump.duration = 0.35
            pennants[i].layer.add(jump, forKey: "jump")
            if walk.map({ $0.to - at > 40 }) == true { slo.perform(.nods) }
        }
    }

    /// Red footprints on the road already walked, up to 34 points behind her.
    private func updatePrints() {
        let length = at > 1 ? at + rest - 34 - 78 : -1
        for (i, row) in prints.enumerated() {
            let n = length < CGFloat(i) * 13 ? 0 : Int((length - CGFloat(i) * 13) / 26) + 1
            row.isHidden = n == 0
            if n > 0, row.instanceCount != n { row.instanceCount = n }
        }
    }

    /// Clouds that leave on one side come back from the other after this many points.
    private static let skyTurn: CGFloat = 573

    private static let footprint: UIImage = UIGraphicsImageRenderer(size: CGSize(width: 18, height: 8)).image { r in
        let ctx = r.cgContext
        ctx.setFillColor(SloPalette.print.cgColor)
        ctx.setStrokeColor(SloPalette.printEdge.cgColor)
        ctx.setLineWidth(0.8)
        let sole = CGRect(x: 1.6, y: 1.1, width: 10.8, height: 5.8)
        ctx.fillEllipse(in: sole)
        ctx.strokeEllipse(in: sole)
        for d in [-2.6, 0, 2.6] { ctx.fillEllipse(in: CGRect(x: 14.6 - 1.25, y: 4 + d - 1.25, width: 2.5, height: 2.5)) }
    }

    // MARK: endless little movements (Core Animation only)

    private func stopLoops() {
        blades.removeAllAnimations()
        (clouds.sublayers ?? []).forEach { $0.sublayers?.first?.removeAllAnimations() }
        (front.sublayers ?? []).forEach { $0.removeAnimation(forKey: "loop") }
    }

    /// iOS takes animations away in the background: they start again here.
    @objc private func refreshLoops() {
        stopLoops()
        guard active, !scene.still, built != nil else { return }
        let spin = CABasicAnimation(keyPath: "transform.rotation.z")
        spin.byValue = 2 * Double.pi
        spin.duration = 14
        spin.repeatCount = .infinity
        blades.add(spin, forKey: "loop")
        for (i, group) in (clouds.sublayers ?? []).enumerated() {
            guard let layer = group.sublayers?.first, let speed = map?.cielo.nuvole[i].deriva, speed > 0 else { continue }
            let drift = CABasicAnimation(keyPath: "transform.translation.x")
            drift.fromValue = 0
            drift.toValue = Self.skyTurn * k
            drift.duration = Self.skyTurn / speed
            drift.timeOffset = CACurrentMediaTime().truncatingRemainder(dividingBy: drift.duration)     // goes on from where it was
            drift.repeatCount = .infinity
            layer.add(drift, forKey: "loop")
        }
        for (i, l) in (front.sublayers ?? []).enumerated() where l.name != nil {
            let flag = l.name == "flag"
            let sway = CABasicAnimation(keyPath: flag ? "transform.scale.x" : "transform.rotation.z")
            sway.fromValue = flag ? 1 : -0.035
            sway.toValue = flag ? 0.93 : 0.035
            sway.duration = flag ? 0.9 : 1.7 + Double(i % 4) * 0.2
            sway.autoreverses = true
            sway.repeatCount = .infinity
            sway.timingFunction = CAMediaTimingFunction(name: .easeInEaseOut)
            l.add(sway, forKey: "loop")
        }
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
                meter.begin("guarda avanti \(i)"); self?.moveCamera(to: self?.maxCamera ?? 0, time: 1.6); await pause(2.2)
            }
            meter.write(times: self?.painted?.times ?? [])
        }
    }
    private func relight(_ light: SloLight) { var s = scene; s.light = light; show(s) }
    private func stroll(to end: CGFloat, running: Bool) async {
        let speed = running ? SloFigure.runningSpeed : SloFigure.walkingSpeed
        let begin = running ? 0 : at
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

/// Handle SwiftUI uses to talk to the world.
@MainActor
final class WorldRemote {
    fileprivate(set) weak var world: RoadWorld?
    func gesture(_ g: SloFigure.Gesture) { world?.slo.perform(g) }
    func talk(_ on: Bool) { world?.slo.talking = on }
    func go(from: Double, to: Double) { world?.go(from: from, to: to) }
    var isWalking: Bool { world?.isWalking ?? false }
    func back() { world?.returnToSlo() }
    /// The next stop, the flag, or (`done`) back towards home.
    func ahead(stop: Double?, done: Bool) {
        guard let world else { return }
        world.lookAhead(stop: done ? nil : world.position(ofStop: stop))
    }
}

struct RoadWorldView: UIViewRepresentable {
    let scene: RoadWorld.Scene
    let active: Bool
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
        world.onArrive = { DispatchQueue.main.async { onArrive() } }
        world.show(scene)
        world.setActive(active)
    }
    static func dismantleUIView(_ world: RoadWorld, coordinator: ()) { world.setActive(false) }
}
