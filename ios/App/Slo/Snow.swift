import StepTellerCore
import SwiftUI
import UIKit

/// The snow that falls in the illustrated world, if its season says so (T-047): few flakes, small, soft and slow, of three sizes, one
/// for each distance, all behind Slo. On the days of a feast streamers or hearts in its place, with the same calm (T-078). Each
/// distance is a strip of flakes as wide as the screen, repeated: it moves with the camera at its own speed and never ends,
/// however far Slo runs. The fall runs in Core Animation; all the interface is over the world, so never a flake on a word.
@MainActor
final class Snow {
    /// Behind the houses; before them, the other two.
    let far = CAReplicatorLayer(), middle = CAReplicatorLayer(), near = CAReplicatorLayer()

    /// Points of a 393-wide screen. `speed`: of the plane at that distance. `floor`: from her feet, where the flakes end (the nearest
    /// under the meadow).
    private struct Depth { let layer: CAReplicatorLayer; let flakes: Int; let size, speed, fall, sway, floor: CGFloat }
    private let depths: [Depth]
    /// `reach`: how high over her feet the flakes start. Laid once: if only her feet move (a party, a card in the Home), the strips move
    /// with them and no flake jumps.
    private struct Place: Equatable { let what: Feast.Falls; var light: SloLight; let width, z, reach: CGFloat }
    private var place: Place?
    /// Against a flake: how large, how tall for its width, how fast and how many.
    private struct Measure { let size, tall, speed, share: CGFloat }
    // to come from the Designer with the pictures (T-077): for now shapes drawn here
    private static func measure(_ what: Feast.Falls) -> Measure {
        switch what {
        case .snow: Measure(size: 1, tall: 1, speed: 1, share: 1)
        case .streamers: Measure(size: 2, tall: 3, speed: 0.8, share: 0.5)
        case .hearts: Measure(size: 2, tall: 1, speed: 0.8, share: 0.6)
        }
    }
    private var feet: CGFloat = 0

    init() {
        depths = [Depth(layer: far, flakes: 18, size: 3.6, speed: 0.6, fall: 21, sway: 5, floor: -60),
                  Depth(layer: middle, flakes: 11, size: 5.6, speed: 0.9, fall: 30, sway: 8, floor: 6),
                  Depth(layer: near, flakes: 7, size: 7.6, speed: 1, fall: 40, sway: 11, floor: 40)]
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

    /// `what` nil: nothing falls (another season, Reduce Motion).
    func lay(_ what: Feast.Falls?, light: SloLight, width: CGFloat, z: CGFloat, feet: CGFloat) {
        let old = place, width = width.rounded(.up)
        let new = what.map { what in
            Place(what: what, light: light, width: width, z: z, reach: old.map { $0.width == width && $0.z == z && $0.reach >= feet ? $0.reach : feet } ?? feet)
        }
        self.feet = feet
        for d in depths { d.layer.isHidden = new == nil; d.layer.position.y = feet }
        guard new != place else { return }
        place = new
        guard let new else { depths.forEach { $0.layer.sublayers = nil }; return }
        for (i, d) in depths.enumerated() {
            let flake = Self.picture(new.what, d.size * Self.measure(new.what).size, new.light, new.z)
            if let old, old.what != new.what {
                // midnight with the app open: one thing goes while the other comes
                let fade = CATransition()
                fade.duration = 0.8
                d.layer.add(fade, forKey: "change")
            }
            if let old, old.what == new.what, old.width == new.width, old.z == new.z, old.reach == new.reach { d.layer.sublayers?.forEach { $0.contents = flake }; continue }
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
        let m = Self.measure(p.what), count = Int((CGFloat(d.flakes) * m.share).rounded(.up)), large = d.size * m.size
        let columns = Array(0..<count).shuffled(using: &random), top = -p.reach - large * m.tall * p.z, floor = d.floor * p.z
        d.layer.sublayers = columns.enumerated().map { i, column in
            let l = CALayer(), size = large * .random(in: 0.8...1.15, using: &random) * p.z
            // one in each column, and the heights as far apart as they can be
            let x = (CGFloat(column) + .random(in: 0.15...0.85, using: &random)) * p.width / CGFloat(count)
            let share = (Double(i) * 0.618 + 0.1).truncatingRemainder(dividingBy: 1), end = floor + .random(in: -7...7, using: &random) * p.z
            l.contents = flake
            l.bounds = CGRect(x: 0, y: 0, width: size, height: size * m.tall)
            l.opacity = 0
            let seconds = Double((end - top) / (d.fall * m.speed * .random(in: 0.88...1.12, using: &random) * p.z))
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

    private static func picture(_ what: Feast.Falls, _ size: CGFloat, _ light: SloLight, _ z: CGFloat) -> CGImage? {
        guard what != .snow else { return flake(size, light, z) }
        let hearts = what == .hearts, area = CGRect(x: 0, y: 0, width: 10, height: 10 * measure(what).tall)
        return ComicImage.make(area, u: z * size / 10) { cg in
            if hearts {
                cg.ink(.drawing("M5,9 Q0.5,5.5 1,3 Q2,0.5 5,3 Q8,0.5 9,3 Q9.5,5.5 5,9 Z"), Comic.red, 1)
            } else {
                let curl = CGPath.drawing("M5,2 Q11,5 5,8 Q-1,11 5,14 Q11,17 5,20 Q-1,23 5,28")
                cg.ink(curl, nil, 3.4)
                cg.ink(curl, nil, 1.8, Comic.yellow)
            }
            guard light != .day else { return }
            // the colour of the hour, on the shape only
            cg.setBlendMode(.sourceAtop)
            cg.setFillColor(UIColor(light == .night ? Comic.nightTint : Comic.eveningTint).cgColor)
            cg.fill(area)
        }
    }

    /// White, round and with no edge: whole in the middle, it fades towards the outside.
    private static func flake(_ size: CGFloat, _ light: SloLight, _ z: CGFloat) -> CGImage? {
        ComicImage.make(CGRect(x: 0, y: 0, width: size, height: size), u: z) { cg in
            let ink = UIColor(light == .night ? Comic.thread : Comic.white), c = CGPoint(x: size / 2, y: size / 2)
            let colors = [0.95, 0.9, 0.35, 0].map { ink.withAlphaComponent($0).cgColor } as CFArray
            guard let soft = CGGradient(colorsSpace: CGColorSpace(name: CGColorSpace.sRGB), colors: colors, locations: [0, 0.5, 0.75, 1]) else { return }
            cg.drawRadialGradient(soft, startCenter: c, startRadius: 0, endCenter: c, endRadius: size / 2, options: [])
        }
    }
}
