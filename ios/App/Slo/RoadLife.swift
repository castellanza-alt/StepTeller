import StepTellerCore
import UIKit

/// What moves by itself in the illustrated world: the water, the train on the viaduct, the petals, the lanterns, the fireflies.
/// Everything runs in Core Animation, only for what is near the screen; nothing with «Reduce Motion».
@MainActor
final class RoadLife {
    struct Box: Decodable { let x, y, w, h: CGFloat }
    /// The train is seen from the yellow house to the terracotta building the viaduct ends behind.
    struct Train: Decodable { let box: Box; let from, to: CGFloat }
    struct Water: Decodable { let box: Box; let frames: Int; let seconds: Double }
    /// What comes down from the sky in this season (T-047); absent: nothing. The snow is `Snow`; the leaves, or the petals, are the
    /// pictures `petalo_<light>` and come from `box`.
    struct Falls: Decodable { enum What: String, Decodable { case snow, leaves }; let what: What; let box: Box? }

    private let map: PaintedRoad.Map
    private let read: (String, @escaping @MainActor (CGImage?) -> Void) -> Void
    /// Behind the houses, and over them: the same movement as their plane.
    let under = CALayer()
    private let over: CALayer
    private let rails = CALayer(), train = CALayer(), water = CALayer(), lamps: [CALayer]
    private let petals = CAEmitterLayer(), fireflies = CAEmitterLayer()
    private var light = SloLight.day, z: CGFloat = 1, top: CGFloat = 0
    private var near: (train: Bool, water: Bool) = (false, false)
    private var generation = 0

    var alive = false { didSet { if alive != oldValue { restart() } } }
    /// Not on every road: a feast can do without the train and the stream (T-089).
    var runs = (train: true, water: true) { didSet { if runs != oldValue { restart() } } }

    init(map: PaintedRoad.Map, over: CALayer, read: @escaping (String, @escaping @MainActor (CGImage?) -> Void) -> Void) {
        self.map = map
        self.over = over
        self.read = read
        lamps = map.lamps.map { _ in CALayer() }
        under.anchorPoint = .zero
        rails.masksToBounds = true
        rails.addSublayer(train)
        under.addSublayer(rails)
        petals.emitterShape = .rectangle
        petals.emitterMode = .surface
        fireflies.emitterShape = .rectangle
        fireflies.emitterMode = .surface
        fireflies.renderMode = .additive
        // over the pictures, which come and go
        for l in [water, petals, fireflies] + lamps { l.zPosition = 1; over.addSublayer(l) }
    }

    func lay(light: SloLight, z: CGFloat, top: CGFloat) {
        guard self.light != light || self.z != z || self.top != top else { return }
        self.light = light
        self.z = z
        self.top = top
        restart()
    }

    private func frame(_ b: Box) -> CGRect { CGRect(x: b.x * z, y: top + b.y * z, width: b.w * z, height: b.h * z) }

    /// Everything again from the start: another light, another size, back from the background.
    func restart() {
        generation += 1
        near = (false, false)
        train.removeAllAnimations(); train.contents = nil
        water.removeAllAnimations(); water.contents = nil
        petals.emitterCells = nil; fireflies.emitterCells = nil
        for l in lamps { l.removeAllAnimations(); l.contents = nil }
        guard alive else { return }

        let b = map.train.box
        rails.frame = CGRect(x: map.train.from * z, y: top + b.y * z, width: (map.train.to - map.train.from) * z, height: b.h * z)
        train.anchorPoint = .zero
        train.frame = CGRect(x: -b.w * z, y: 0, width: b.w * z, height: b.h * z)
        water.frame = frame(map.water.box)

        if light != .day { get("bagliore") { [weak self] in self?.glow($0) } }
        if light != .night, map.falls?.what == .leaves, let box = map.falls?.box { get("petalo_\(light.rawValue)") { [weak self] in self?.fall($0, from: box) } }
        if light == .night, map.falls?.what != .snow { get("lucciola") { [weak self] in self?.blink($0) } }
    }

    /// What of the houses' plane is on the screen.
    func look(_ left: CGFloat, _ right: CGFloat) {
        guard alive else { return }
        let span = right - left
        fireflies.emitterPosition = CGPoint(x: (left + right) / 2 * z, y: top + 520 * z)
        fireflies.emitterSize = CGSize(width: span * z, height: 110 * z)
        func isNear(_ from: CGFloat, _ to: CGFloat) -> Bool { to > left - 150 && from < right + 150 }
        let now = (train: runs.train && isNear(map.train.from, map.train.to), water: runs.water && isNear(map.water.box.x, map.water.box.x + map.water.box.w))
        if now.water != near.water { now.water ? flow() : { water.removeAllAnimations(); water.contents = nil }() }
        if now.train != near.train { now.train ? depart() : { train.removeAllAnimations(); train.contents = nil }() }
        near = now
    }

    private func get(_ name: String, _ then: @escaping @MainActor (CGImage) -> Void) {
        let asked = generation
        read(name) { [weak self] image in
            guard let self, let image, asked == self.generation else { return }
            CATransaction.begin()
            CATransaction.setDisableActions(true)
            then(image)
            CATransaction.commit()
        }
    }

    private func forever(_ a: CAAnimation, _ seconds: Double) -> CAAnimation {
        a.duration = seconds
        a.repeatCount = .infinity
        a.isRemovedOnCompletion = false
        return a
    }

    // MARK: pieces

    private func flow() {
        var frames = [CGImage?](repeating: nil, count: map.water.frames)
        for i in frames.indices {
            get("acqua_\(light.rawValue)_\(i)") { [weak self] image in
                frames[i] = image
                let all = frames.compactMap { $0 }
                guard let self, self.near.water, all.count == frames.count else { return }
                let a = CAKeyframeAnimation(keyPath: "contents")
                a.values = all
                a.calculationMode = .discrete
                self.water.contents = all[0]
                self.water.add(self.forever(a, self.map.water.seconds), forKey: "flow")
            }
        }
    }

    /// It comes out from behind the house, goes behind the terracotta building, and for a while there is no train.
    private func depart() {
        get("treno_\(light.rawValue)") { [weak self] image in
            guard let self, self.near.train else { return }
            self.train.contents = image
            let a = CABasicAnimation(keyPath: "position.x")
            a.fromValue = -self.map.train.box.w * self.z
            a.toValue = (self.map.train.to - self.map.train.from) * self.z
            a.beginTime = 2.5
            a.duration = 6.5
            a.fillMode = .both
            let trip = CAAnimationGroup()
            trip.animations = [a]
            self.train.add(self.forever(trip, 26), forKey: "trip")
        }
    }

    private func glow(_ image: CGImage) {
        for (i, l) in lamps.enumerated() where map.lamps[i].count == 2 {
            l.contents = image
            l.bounds = CGRect(x: 0, y: 0, width: 120 * z, height: 120 * z)
            l.position = CGPoint(x: map.lamps[i][0] * z, y: top + map.lamps[i][1] * z)
            l.opacity = 0.25
            let a = CAKeyframeAnimation(keyPath: "opacity")
            a.values = [0.25, 0.34, 0.22, 0.3, 0.17, 0.31, 0.25]
            l.add(forever(a, 2.6 + Double(i) * 0.7), forKey: "glow")
        }
    }

    /// From a tree.
    private func fall(_ image: CGImage, from box: Box) {
        let tree = frame(box)
        petals.emitterPosition = CGPoint(x: tree.midX, y: tree.midY)
        petals.emitterSize = tree.size
        let c = CAEmitterCell()
        c.contents = image
        c.contentsScale = 3
        c.birthRate = 1.2
        c.lifetime = 9
        c.velocity = 24 * z
        c.velocityRange = 10 * z
        c.emissionLongitude = .pi * 0.6
        c.emissionRange = 0.5
        c.yAcceleration = 2 * z
        c.spin = 1.2
        c.spinRange = 2.4
        c.scale = z
        c.scaleRange = 0.3 * z
        c.alphaSpeed = -0.1
        petals.emitterCells = [c]
        petals.beginTime = CACurrentMediaTime()
    }

    private func blink(_ image: CGImage) {
        let c = CAEmitterCell()
        c.contents = image
        c.contentsScale = 3
        c.birthRate = 1.6
        c.lifetime = 4
        c.velocity = 7 * z
        c.velocityRange = 6 * z
        c.emissionRange = .pi * 2
        c.scale = 0.1 * z
        c.scaleSpeed = 0.18 * z
        c.alphaSpeed = -0.25
        fireflies.emitterCells = [c]
        fireflies.beginTime = CACurrentMediaTime()
    }
}
