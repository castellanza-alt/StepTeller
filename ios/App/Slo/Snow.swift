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
    /// What comes down on a feast, at one distance (T-077): how many, how large against their pictures, points a second, sway.
    private struct Drift { let count: Int; let scale, fall, sway: CGFloat }
    private static func drift(_ what: Feast.Falls) -> [Drift]? {
        switch what {
        case .snow: nil
        case .streamers: [Drift(count: 5, scale: 0.46, fall: 22, sway: 6), Drift(count: 4, scale: 0.64, fall: 31, sway: 9), Drift(count: 3, scale: 0.84, fall: 41, sway: 12)]
        case .hearts: [Drift(count: 8, scale: 0.42, fall: 19, sway: 7), Drift(count: 6, scale: 0.6, fall: 27, sway: 10), Drift(count: 4, scale: 0.8, fall: 36, sway: 13)]
        }
    }
    /// Their pictures, taken in turn: 3 pixels a point. Of the hearts also a large one, the first at the two nearest distances (T-089); without its
    /// file, a small one in its place.
    private struct Shapes {
        let what: Feast.Falls, light: SloLight, small: [CGImage], large: CGImage?
        init(_ what: Feast.Falls, _ light: SloLight) {
            func read(_ name: String) -> CGImage? {
                guard let folder = Bundle.main.resourceURL?.appending(path: "Strada/cade") else { return nil }
                return UIImage(contentsOfFile: folder.appending(path: "\(name)_\(light.rawValue).webp").path)?.preparingForDisplay()?.cgImage
            }
            self.what = what
            self.light = light
            small = (1...3).compactMap { read((what == .hearts ? "cuore" : "stella") + "-\($0)") }
            large = what == .hearts ? read("cuore-4") : nil
        }
        /// At a distance, from the farthest: from another one at each.
        func pictures(_ distance: Int, _ count: Int) -> [CGImage] {
            guard !small.isEmpty else { return [] }
            return (0..<count).map { n in n == 0 && distance > 0 ? large ?? small[distance % small.count] : small[(n + distance) % small.count] }
        }
    }
    /// Read once for each light, not at each laying.
    private var shapes: Shapes?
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
        guard let new else { depths.forEach { $0.layer.sublayers = nil }; shapes = nil; return }
        if new.what == .snow { shapes = nil } else if shapes?.what != new.what || shapes?.light != new.light { shapes = Shapes(new.what, new.light) }
        for (i, d) in depths.enumerated() {
            // snow: one flake for all
            let drift = Self.drift(new.what)?[i]
            var pictures: [CGImage] = shapes?.pictures(i, drift?.count ?? 0) ?? []
            if new.what == .snow, let flake = Self.flake(d.size, new.light, new.z) { pictures = [flake] }
            if let old, old.what != new.what {
                // midnight with the app open: one thing goes while the other comes
                let fade = CATransition()
                fade.duration = 0.8
                d.layer.add(fade, forKey: "change")
            }
            if let old, old.what == new.what, old.width == new.width, old.z == new.z, old.reach == new.reach {
                d.layer.sublayers?.enumerated().forEach { n, l in l.contents = pictures.isEmpty ? nil : pictures[n % pictures.count] }
                continue
            }
            scatter(d, seed: UInt64(i + 11), pictures, drift, new)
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

    /// `drift` nil: snow.
    private func scatter(_ d: Depth, seed: UInt64, _ pictures: [CGImage], _ drift: Drift?, _ p: Place) {
        d.layer.instanceTransform = CATransform3DMakeTranslation(p.width, 0, 0)
        var random = SeededRandom(seed: seed)
        guard !pictures.isEmpty else { d.layer.sublayers = nil; return }
        let count = drift?.count ?? d.flakes, large = drift?.scale ?? d.size, pace = drift?.fall ?? d.fall, wide = (drift?.sway ?? d.sway) * p.z
        // the whole of the longest streamer over the edge
        let columns = Array(0..<count).shuffled(using: &random), top = -p.reach - (drift == nil ? d.size : 60) * p.z, floor = d.floor * p.z
        d.layer.sublayers = columns.enumerated().map { i, column in
            let l = CALayer(), size = large * .random(in: 0.8...1.15, using: &random) * p.z
            // one in each column, and the heights as far apart as they can be
            let x = (CGFloat(column) + .random(in: 0.15...0.85, using: &random)) * p.width / CGFloat(count)
            let share = (Double(i) * 0.618 + 0.1).truncatingRemainder(dividingBy: 1), end = floor + .random(in: -7...7, using: &random) * p.z
            let image = pictures[i % pictures.count]
            l.contents = image
            l.bounds = drift == nil ? CGRect(x: 0, y: 0, width: size, height: size)
                : CGRect(x: 0, y: 0, width: CGFloat(image.width) / 3 * size, height: CGFloat(image.height) / 3 * size)
            l.opacity = 0
            let seconds = Double((end - top) / (pace * .random(in: 0.88...1.12, using: &random) * p.z))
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
            sway.values = (0...8).map { x + wide * sin(CGFloat($0) * .pi / 4) }
            sway.calculationMode = .cubic
            let lands = CAKeyframeAnimation(keyPath: "opacity")
            lands.values = [1, 1, 0]
            lands.keyTimes = [0, 0.95, 1]
            l.add(forever(fall, seconds, share), forKey: "fall")
            l.add(forever(sway, .random(in: 5...8, using: &random), share), forKey: "sway")
            l.add(forever(lands, seconds, share), forKey: "lands")
            if drift != nil {
                // they rock, each around a slant of its own
                let slant = CGFloat.random(in: -0.16...0.16, using: &random), phase = CGFloat.random(in: 0...(2 * .pi), using: &random)
                let much: CGFloat = p.what == .hearts ? 0.3 : 0.2
                let rock = CAKeyframeAnimation(keyPath: "transform.rotation.z")
                rock.values = (0...8).map { slant + much * sin(CGFloat($0) * .pi / 4 + phase) }
                rock.calculationMode = .cubic
                l.add(forever(rock, .random(in: 3.2...4.6, using: &random), share), forKey: "rock")
            }
            return l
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
