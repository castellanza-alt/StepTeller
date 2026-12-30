import QuartzCore
import StepTellerCore

/// The fireworks of New Year's Eve in the sky of the Home (T-086), behind the houses and Slo: the show of `FireworkShow`, then one every few seconds
/// for as long as she is there. All in Core Animation, still on the screen like the moon. Reduce Motion: four open ones, and nothing moves.
@MainActor
final class Fireworks {
    /// Where they are on the screen. `top`: where the lowest skies begin; `low`: over the mountain, with little sky; `tight`: with no sky at all
    /// (a small iPhone with very large text), smaller, over the houses, in the room beside Slo and under her words.
    struct Place: Equatable { var width: CGFloat = 0, road: CGFloat = 0, top: CGFloat = 0, z: CGFloat = 1, low = false, tight = false }

    let layer = CALayer()
    /// Slo cheers at these seconds of the show.
    var onCheer: () -> Void = {}
    private static let cheers = [1.1, 10.2]

    private let halos = CALayer(), sparks = CALayer()
    private let read: (String, @escaping @MainActor (CGImage?) -> Void) -> Void
    private let show: FireworkShow?
    private var pictures: [String: CGImage] = [:]
    /// Which show is on: every opening has its own.
    private var on: Int?
    private var still = false, here = Place()
    private var clock: Task<Void, Never>?
    private var next: [FireworkShow.Burst] = [], cheers: [Double] = []
    private var lit: [(until: Double, layers: [CALayer])] = []

    init(folder: URL, read: @escaping (String, @escaping @MainActor (CGImage?) -> Void) -> Void) {
        self.read = read
        show = (try? Data(contentsOf: folder.appending(path: "fuochi/spettacolo.json"))).flatMap { try? JSONDecoder().decode(FireworkShow.self, from: $0) }
        assert(show != nil, "fuochi/spettacolo.json")
        layer.anchorPoint = .zero
        layer.speed = 0
        for l in [halos, sparks] { l.anchorPoint = .zero; layer.addSublayer(l) }
    }

    /// Covered or in the background: they stay in the air where they are.
    var moving = false {
        didSet {
            guard moving != oldValue else { return }
            if moving {
                let stopped = layer.timeOffset
                layer.speed = 1; layer.timeOffset = 0; layer.beginTime = 0
                layer.beginTime = layer.convertTime(CACurrentMediaTime(), from: nil) - stopped
            } else {
                layer.timeOffset = layer.convertTime(CACurrentMediaTime(), from: nil)
                layer.speed = 0
            }
            tick()
        }
    }
    private var now: Double { layer.convertTime(CACurrentMediaTime(), from: nil) - start }
    /// When this show began, on the clock of `layer`.
    private var start = 0.0

    /// `on` nil: a dark sky. Another number: from the beginning.
    func lay(_ on: Int?, still: Bool, at place: Place) {
        here = place
        layer.position.y = place.low ? place.top : place.road
        guard on != self.on || still != self.still else { return }
        self.on = on
        self.still = still
        clear()
        guard let on, let show else { pictures = [:]; return }
        let names = still ? show.fixed.map(\.file) : Array(show.pieces.keys)
        let missing = names.filter { pictures[$0] == nil }
        guard !missing.isEmpty else { begin(); return }
        var left = missing.count
        for name in missing {
            read("fuochi/" + name) { [weak self] image in
                guard let self, self.on == on, self.still == still else { return }
                self.pictures[name] = image
                left -= 1
                if left == 0 { self.begin() }
            }
        }
    }

    private func clear() {
        clock?.cancel(); clock = nil
        next = []; cheers = []
        guard !lit.isEmpty else { return }
        lit = []
        let fade = CATransition()
        fade.duration = 0.5
        layer.add(fade, forKey: "change")
        without { halos.sublayers = nil; sparks.sublayers = nil }
    }

    private func begin() {
        guard let show else { return }
        start = layer.convertTime(CACurrentMediaTime(), from: nil)
        if still { open(show); return }
        next = show.bursts
        cheers = Self.cheers
        tick()
    }

    /// Lights what is about to go up, lets go of what is out; ten times a second, only while they move.
    private func tick() {
        clock?.cancel(); clock = nil
        guard moving, on != nil, !still, let show, !next.isEmpty else { return }
        let now = now
        while let burst = next.first, burst.time - show.climb < now + 0.5 {
            next.removeFirst()
            light(burst, show)
            if next.isEmpty { var random = SystemRandomNumberGenerator(); next = [show.next(after: burst, using: &random)] }
        }
        let out = lit.filter { $0.until < now }
        if !out.isEmpty {
            lit.removeAll { $0.until < now }
            without { out.forEach { $0.layers.forEach { $0.removeFromSuperlayer() } } }
        }
        if let cheer = cheers.first, now >= cheer {
            cheers.removeFirst()
            if now < cheer + 1 { onCheer() }
        }
        clock = Task { [weak self] in
            try? await Task.sleep(for: .seconds(0.1))
            if !Task.isCancelled { self?.tick() }
        }
    }

    // MARK: drawing

    /// Points of the drawing on the screen, from `layer`.
    private var unit: CGFloat { here.tight ? here.width / 393 * 0.5 : here.low ? here.width / 393 * CGFloat(show?.low.scale ?? 1) : here.z }
    private func place(_ x: Double, _ y: Double) -> CGPoint {
        let u = here.width / 393
        if here.tight { return CGPoint(x: (208 + (CGFloat(x) - 70) * 0.58) * u, y: (250 + (CGFloat(y) - 128) * 0.5) * u) }
        return CGPoint(x: CGFloat(x) * u, y: here.low ? CGFloat(show?.low.y(y) ?? y) * u : CGFloat(y) * here.z)
    }

    private func piece(_ name: String, _ show: FireworkShow) -> CALayer {
        let l = CALayer(), size = show.pieces[name]
        l.contents = pictures[name]
        l.bounds = CGRect(x: 0, y: 0, width: (size?.w ?? 0) * unit, height: (size?.h ?? 0) * unit)
        l.minificationFilter = .trilinear
        l.opacity = 0          // seen only for as long as it moves
        return l
    }

    private func light(_ burst: FireworkShow.Burst, _ show: FireworkShow) {
        let at = place(burst.x, burst.y), s = CGFloat(burst.scale), u = unit, bang = start + burst.time
        func still(_ l: CALayer, _ p: CGPoint, turn: Double = 0) { l.position = p; l.setValue(turn, forKeyPath: "transform.rotation.z") }

        // the rocket climbs from behind the houses, and slows down
        let rocket = piece("scia", show), lean = (burst.x - 196) * 0.1, foot = place(burst.x - lean, FireworkShow.ground)
        still(rocket, at, turn: atan2(at.y - foot.y, at.x - foot.x))
        rocket.setValue(0.85, forKeyPath: "transform.scale")
        let climb = (0...12).map { n in
            let v = 1 - CGFloat(n) / 12, h = 1 - v * v
            return CGPoint(x: foot.x + (at.x - foot.x) * h, y: foot.y + (at.y - foot.y) * h)
        }
        animate(rocket, bang - show.climb, show.climb, [keys("position", climb), keys("opacity", [1, 1, 0], [0, 0.9, 1])])

        let halo = piece("alone-" + burst.a, show)
        still(halo, at)
        let glow = (0...22).map { n in
            let q = Double(n) * 0.05
            return min(1, q / 0.12) * pow(1 - min(1, max(0, q - 0.1)), 1.5)
        }
        let wide = min(s, 1.1)
        animate(halo, bang, FireworkShow.halo, [keys("opacity", glow), keys("transform.scale", [0.7 * wide, wide, wide], [0, 0.25 / FireworkShow.halo, 1])])

        var up = [rocket]
        for spark in show.sparks(burst) {
            let l = piece(spark.piece, show), f = spark.frames
            let path = keys("position", f.map { CGPoint(x: at.x + CGFloat($0.x) * s * u, y: at.y + CGFloat($0.y) * s * u) })
            path.calculationMode = .cubic
            animate(l, bang + spark.begin, spark.life, [path, keys("transform.rotation.z", f.map(\.turn)), keys("transform.scale", f.map { $0.scale * burst.scale }),
                                                        keys("opacity", f.map(\.opacity))])
            up.append(l)
        }
        if !show.crackles(burst) {
            let flash = piece("scoppio", show), end = FireworkShow.bang
            still(flash, at, turn: 0.15)
            animate(flash, bang, end, [keys("transform.scale", [0.25 * s, s, s], [0, 0.1 / end, 1]), keys("opacity", [1, 1, 0], [0, 0.1 / end, 1])])
            up.append(flash)
        }
        without { halos.addSublayer(halo); up.forEach(sparks.addSublayer) }
        lit.append((burst.time + show.life(burst) + 0.2, [halo] + up))
    }

    private func keys(_ path: String, _ values: [Any], _ times: [Double]? = nil) -> CAKeyframeAnimation {
        let a = CAKeyframeAnimation(keyPath: path)
        a.values = values
        a.keyTimes = times.map { $0.map { NSNumber(value: $0) } }
        return a
    }
    private func animate(_ l: CALayer, _ begin: Double, _ time: Double, _ all: [CAKeyframeAnimation]) {
        let group = CAAnimationGroup()
        all.forEach { $0.duration = time }
        group.animations = all
        group.duration = time
        group.beginTime = begin
        l.add(group, forKey: "fire")
    }

    /// The open ones, one after the other: the tortoise first.
    private func open(_ show: FireworkShow) {
        // spelled out: Xcode 26 finds «suffix» of a range ambiguous
        let places: [Int] = Array(show.fixed.indices)
        let order: [Int] = Array(places.suffix(1)) + Array(places.dropLast())
        let all = order.enumerated().map { n, i in
            let one = show.fixed[i], l = CALayer(), image = pictures[one.file], size = CGFloat(image?.width ?? 0) / 4 * unit * CGFloat(one.scale)
            l.contents = image
            l.bounds = CGRect(x: 0, y: 0, width: size, height: size)
            // over a low sky the roofs would hide what stands under the finale of the show
            l.position = place(one.x, here.low ? min(one.y, 146) : one.y)
            let fade = CABasicAnimation(keyPath: "opacity")
            fade.fromValue = 0
            fade.toValue = 1
            fade.duration = 0.8
            fade.beginTime = start + Double(n) * 0.6
            fade.fillMode = .backwards
            l.add(fade, forKey: "fire")
            return l
        }
        without { all.forEach(sparks.addSublayer) }
        lit = [(.infinity, all)]
    }

    private func without(_ change: () -> Void) {
        CATransaction.begin()
        CATransaction.setDisableActions(true)
        change()
        CATransaction.commit()
    }
}
