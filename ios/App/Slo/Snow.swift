import StepTellerCore
import SwiftUI
import UIKit

/// The snow that falls in the illustrated world, if its season says so (T-047): few flakes, slow, of three sizes, one for each distance. Each
/// distance is a strip of flakes as wide as the screen, repeated: it moves with the camera at its own speed and never ends,
/// however far Slo runs. The fall runs in Core Animation; all the interface is over the world, so never a flake on a word.
@MainActor
final class Snow {
    /// Behind the houses; before them, behind Slo; in front of her.
    let far = CAReplicatorLayer(), middle = CAReplicatorLayer(), near = CAReplicatorLayer()

    /// Points of a 393-wide screen. `speed`: of the plane at that distance. `floor`: from her feet, where the flakes end (the nearest
    /// under the meadow).
    private struct Depth { let layer: CAReplicatorLayer; let flakes: Int; let size, line, speed, fall, sway, floor: CGFloat }
    private let depths: [Depth]
    /// `reach`: how high over her feet the flakes start. Laid once: if only her feet move (a party, a card in the Home), the strips move
    /// with them and no flake jumps.
    private struct Place: Equatable { var light: SloLight; let width, z, reach: CGFloat }
    private var place: Place?
    private var feet: CGFloat = 0

    init() {
        depths = [Depth(layer: far, flakes: 18, size: 5.5, line: 0, speed: 0.6, fall: 21, sway: 5, floor: -60),
                  Depth(layer: middle, flakes: 11, size: 10, line: 0.9, speed: 0.9, fall: 32, sway: 9, floor: 6),
                  Depth(layer: near, flakes: 6, size: 16, line: 1.3, speed: 1.15, fall: 46, sway: 14, floor: 56)]
        for d in depths { d.layer.anchorPoint = .zero; d.layer.instanceCount = 3; d.layer.speed = 0; d.layer.isHidden = true }
    }

    /// Off screen, covered or in the background: the flakes stay in the air where they are.
    var moving = false {
        didSet {
            guard moving != oldValue else { return }
            for l in depths.map(\.layer) {
                if moving {
                    let stopped = l.timeOffset
                    l.speed = 1; l.timeOffset = 0; l.beginTime = 0
                    l.beginTime = l.convertTime(CACurrentMediaTime(), from: nil) - stopped
                } else {
                    l.timeOffset = l.convertTime(CACurrentMediaTime(), from: nil)
                    l.speed = 0
                }
            }
        }
    }

    /// `light` nil: no snow (another season, Reduce Motion).
    func lay(light: SloLight?, width: CGFloat, z: CGFloat, feet: CGFloat) {
        let old = place, width = width.rounded(.up)
        let new = light.map { light in
            Place(light: light, width: width, z: z, reach: old.map { $0.width == width && $0.z == z && $0.reach >= feet ? $0.reach : feet } ?? feet)
        }
        if moving, old != nil, new != nil, feet != self.feet {
            // the rest of the world slides from where it was seen (`RoadWorld.arrange`); these are not in it
            let slide = CABasicAnimation(keyPath: "position.y")
            slide.fromValue = self.feet - feet
            slide.toValue = 0
            slide.isAdditive = true
            slide.duration = 0.35
            slide.timingFunction = CAMediaTimingFunction(name: .easeInEaseOut)
            near.add(slide, forKey: "slide")
        }
        self.feet = feet
        for d in depths { d.layer.isHidden = new == nil; d.layer.position.y = feet }
        guard new != place else { return }
        place = new
        guard let new else { depths.forEach { $0.layer.sublayers = nil }; return }
        for (i, d) in depths.enumerated() {
            let flake = Self.flake(d.size, d.line, new.light, new.z)
            if let old, old.width == new.width, old.z == new.z, old.reach == new.reach { d.layer.sublayers?.forEach { $0.contents = flake }; continue }
            scatter(d, seed: UInt64(i + 11), flake, new)
        }
    }

    /// `camera`: as in `PaintedRoad`.
    func look(_ camera: CGFloat) {
        guard let place else { return }
        for d in depths {
            // three strips: always more than half of one beyond each side
            let gone = (camera * d.speed * place.z / place.width).truncatingRemainder(dividingBy: 1)
            d.layer.position = CGPoint(x: -((gone < 0 ? gone + 1 : gone) + 0.5) * place.width, y: feet)
        }
    }

    private func scatter(_ d: Depth, seed: UInt64, _ flake: CGImage?, _ p: Place) {
        d.layer.instanceTransform = CATransform3DMakeTranslation(p.width, 0, 0)
        var random = SeededRandom(seed: seed)
        let columns = Array(0..<d.flakes).shuffled(using: &random), top = -p.reach - d.size * p.z, floor = d.floor * p.z
        d.layer.sublayers = columns.enumerated().map { i, column in
            let l = CALayer(), size = d.size * .random(in: 0.8...1.15, using: &random) * p.z
            // one in each column, and the heights as far apart as they can be
            let x = (CGFloat(column) + .random(in: 0.15...0.85, using: &random)) * p.width / CGFloat(d.flakes)
            let share = (Double(i) * 0.618 + 0.1).truncatingRemainder(dividingBy: 1), end = floor + .random(in: -7...7, using: &random) * p.z
            l.contents = flake
            l.bounds = CGRect(x: 0, y: 0, width: size, height: size)
            l.opacity = 0
            let seconds = Double((end - top) / (d.fall * .random(in: 0.88...1.12, using: &random) * p.z))
            func forever(_ a: CAAnimation, _ duration: Double, _ from: Double) -> CAAnimation {
                a.duration = duration
                a.repeatCount = .infinity
                a.isRemovedOnCompletion = false
                a.beginTime = -1 - from * duration          // long ago, always the same: already falling, and laid again they go on
                return a
            }
            let fall = CABasicAnimation(keyPath: "position.y")
            fall.fromValue = top
            fall.toValue = end
            let sway = CAKeyframeAnimation(keyPath: "position.x")
            sway.values = (0...8).map { x + d.sway * p.z * sin(CGFloat($0) * .pi / 4) }
            sway.calculationMode = .cubic
            let lands = CAKeyframeAnimation(keyPath: "opacity")
            lands.values = [1, 1, 0]
            lands.keyTimes = [0, 0.95, 1]
            l.add(forever(fall, seconds, share), forKey: "fall")
            l.add(forever(sway, .random(in: 5...8, using: &random), share), forKey: "sway")
            l.add(forever(lands, seconds, share), forKey: "lands")
            return l
        }
    }

    /// White, not quite round, with the ink of the world.
    private static func flake(_ size: CGFloat, _ line: CGFloat, _ light: SloLight, _ z: CGFloat) -> CGImage? {
        ComicImage.make(CGRect(x: 0, y: 0, width: size, height: size), u: z) { cg in
            let r = size / 2 - line / 2
            let points = (0..<9).map { i in
                let a = CGFloat(i) * 2 * .pi / 9, q = r * (i % 3 == 0 ? 1.06 : 0.98)
                return CGPoint(x: size / 2 + q * cos(a), y: size / 2 + q * sin(a))
            }
            func middle(_ i: Int) -> CGPoint { CGPoint(x: (points[i % 9].x + points[(i + 1) % 9].x) / 2, y: (points[i % 9].y + points[(i + 1) % 9].y) / 2) }
            let dot = CGMutablePath()
            dot.move(to: middle(8))
            for i in 0..<9 { dot.addQuadCurve(to: middle(i), control: points[i]) }
            dot.closeSubpath()
            cg.ink(dot, light == .night ? Comic.thread : Comic.white, line)
        }
    }
}
