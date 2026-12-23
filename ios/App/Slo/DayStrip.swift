import StepTellerCore
import SwiftUI
import UIKit

/// The day's road at the bottom of the Home (T-042 §5–§7): from the house to the flag, red with footprints up to Slo's little
/// head. Layers only: `RoadWorld` moves it at each frame of her walk. Measures in points of a 393 × 852 screen, times `u`.
@MainActor
final class DayStrip: UIView {
    struct Look: Equatable {
        var light = SloLight.day
        /// Nothing is known from Health: all grey, without her head.
        var unknown = false
        var still = false
        var u: CGFloat = 1
    }
    /// What of the 393 × 852 drawing this view covers.
    static let area = CGRect(x: 0, y: 690, width: 393, height: 130)

    /// The road's line, by length: 0 the house, 1 the flag.
    static let line: [CGPoint] = {
        let p = [(28, 784), (68, 792), (112, 782), (154, 770), (198, 780), (240, 794), (282, 786), (320, 766), (358, 758)].map { CGPoint(x: $0.0, y: $0.1) }
        let gaps = zip(p, p.dropFirst()).map { hypot($1.x - $0.x, $1.y - $0.y) }
        func slope(_ i: Int, _ v: (CGPoint) -> CGFloat) -> CGFloat {
            if i == 0 { return (v(p[1]) - v(p[0])) / gaps[0] }
            if i == p.count - 1 { return (v(p[i]) - v(p[i - 1])) / gaps[i - 1] }
            let a = gaps[i - 1], b = gaps[i]
            return ((v(p[i]) - v(p[i - 1])) / a * b + (v(p[i + 1]) - v(p[i])) / b * a) / (a + b)
        }
        var fine: [CGPoint] = []
        for i in 0..<p.count - 1 { for step in 0..<60 {
            let s = CGFloat(step) / 60, h = gaps[i]
            func f(_ v: (CGPoint) -> CGFloat) -> CGFloat {
                (2 * s * s * s - 3 * s * s + 1) * v(p[i]) + (s * s * s - 2 * s * s + s) * h * slope(i, v)
                    + (3 * s * s - 2 * s * s * s) * v(p[i + 1]) + (s * s * s - s * s) * h * slope(i + 1, v)
            }
            fine.append(CGPoint(x: f(\.x), y: f(\.y)))
        } }
        fine.append(p[p.count - 1])
        // the same points again, at equal distances
        var at: [CGFloat] = [0]
        for (a, b) in zip(fine, fine.dropFirst()) { at.append(at.last! + hypot(b.x - a.x, b.y - a.y)) }
        length = at.last!
        var j = 0
        return (0...240).map { i in
            let want = length * CGFloat(i) / 240
            while j < at.count - 2, at[j + 1] < want { j += 1 }
            let t = min(1, max(0, (want - at[j]) / max(0.001, at[j + 1] - at[j])))
            return CGPoint(x: fine[j].x + (fine[j + 1].x - fine[j].x) * t, y: fine[j].y + (fine[j + 1].y - fine[j].y) * t)
        }
    }()
    private(set) static var length: CGFloat = 346

    static func point(_ f: Double) -> CGPoint {
        let x = min(1, max(0, f)) * Double(line.count - 1), i = min(line.count - 2, Int(x)), t = CGFloat(x) - CGFloat(i)
        return CGPoint(x: line[i].x + (line[i + 1].x - line[i].x) * t, y: line[i].y + (line[i + 1].y - line[i].y) * t)
    }

    private struct Stop { let fraction: Double; let picture, star: CALayer; let ring: CALayer?; let off, on: CGImage?; var taken: Bool }
    private var look: Look?
    private var stops: [Stop] = []
    private let red = CAShapeLayer(), head = CALayer(), flag = CALayer(), flagStar = CALayer()
    private var prints: [(layer: CALayer, at: CGFloat)] = []
    private var waves: [CGImage] = []
    /// 0 … 1.
    private(set) var value = 0.0
    private var u: CGFloat { look?.u ?? 1 }

    override init(frame: CGRect) {
        super.init(frame: frame)
        isUserInteractionEnabled = false
        accessibilityElementsHidden = true
    }
    required init?(coder: NSCoder) { fatalError() }

    func show(_ new: Look, start: Double) {
        guard new != look else { return }
        if look == nil { value = start }
        let faded = look != nil && look?.u == new.u
        look = new
        if faded { fade(new.still ? 0.3 : 0.8) }
        build()
    }

    /// Slo walks: `value` follows her. True if a place was just reached.
    @discardableResult
    func walk(to new: Double, bob: CGFloat) -> Bool {
        CATransaction.begin()
        CATransaction.setDisableActions(true)
        defer { CATransaction.commit() }
        return place(new, pops: true, bob: bob)
    }

    /// At once, with a fade.
    @discardableResult
    func jump(to new: Double) -> Bool {
        guard new != value else { return false }
        if window != nil { fade(0.3) }
        CATransaction.begin()
        CATransaction.setDisableActions(true)
        defer { CATransaction.commit() }
        return place(new, pops: false, bob: 0)
    }

    private func fade(_ time: Double) {
        let fade = CATransition()
        fade.duration = time
        layer.add(fade, forKey: "fade")
    }

    // MARK: drawing

    private func spot(_ p: CGPoint) -> CGPoint { CGPoint(x: p.x * u, y: (p.y - Self.area.minY) * u) }

    /// A drawing in a box around (0, 0), placed with that point at `p`.
    private func picture(_ box: CGRect, scale: CGFloat = 1, _ draw: @escaping (CGContext) -> Void) -> CGImage? {
        ComicImage.make(box, u: u * scale, draw)
    }
    private func sprite(_ image: CGImage?, _ box: CGRect, at p: CGPoint, scale: CGFloat = 1) -> CALayer {
        let l = CALayer(), z = u * scale
        l.contents = image
        l.bounds = CGRect(x: 0, y: 0, width: box.width * z, height: box.height * z)
        l.anchorPoint = CGPoint(x: -box.minX / box.width, y: -box.minY / box.height)
        l.position = spot(p)
        return l
    }
    private func ellipse(_ r: CGFloat) -> CGPath { CGPath(ellipseIn: CGRect(x: -r, y: -r, width: 2 * r, height: 2 * r), transform: nil) }

    private static let wide: CGFloat = 17, placeScale: CGFloat = 0.98, flagScale: CGFloat = 0.98 * 1.22

    private func build() {
        guard let look else { return }
        CATransaction.begin()
        CATransaction.setDisableActions(true)
        defer { CATransaction.commit() }
        layer.sublayers?.forEach { $0.removeFromSuperlayer() }
        let path = CGMutablePath()
        path.addLines(between: Self.line.map(spot))
        func stroke(_ color: Color, _ width: CGFloat, down: CGFloat = 0, on l: CAShapeLayer = CAShapeLayer()) -> CAShapeLayer {
            l.path = path
            l.fillColor = nil
            l.strokeColor = UIColor(color).cgColor
            l.lineWidth = width * u
            l.lineCap = .round
            l.lineJoin = .round
            l.position = CGPoint(x: 0, y: down * u)
            layer.addSublayer(l)
            return l
        }
        let c = Comic.meadow(look.light)
        if look.light == .night { _ = stroke(Comic.thread, Self.wide + 9) }
        _ = stroke(Comic.ink.opacity(0.22), Self.wide + 5, down: 4)
        _ = stroke(Comic.ink, Self.wide + 5)
        _ = stroke(look.unknown ? Comic.offGlass : c.road, Self.wide)
        let dashes = stroke(Comic.ink.opacity(0.38), 1.8)
        dashes.lineCap = .butt
        dashes.lineDashPattern = [NSNumber(value: 6 * Double(u)), NSNumber(value: 7 * Double(u))]
        _ = stroke(Comic.red, Self.wide, on: red)

        let foot = CGRect(x: -4, y: -4, width: 10, height: 8)
        let print = picture(foot) { cg in
            let p = CGMutablePath()
            p.addEllipse(in: CGRect(x: -2.5, y: -1.9, width: 5, height: 3.8))
            for (x, y) in [(3.3, -1.7), (3.9, 0), (3.3, 1.7)] { p.addEllipse(in: CGRect(x: x - 0.95, y: y - 0.95, width: 1.9, height: 1.9)) }
            cg.ink(p, Comic.white)
        }
        prints = []
        var side: CGFloat = 1
        for at in stride(from: CGFloat(12), to: Self.length - 13, by: 8.5) {
            let f = Double(at / Self.length), a = Self.point(f - 0.01), b = Self.point(f + 0.01), p = Self.point(f), turn = atan2(b.y - a.y, b.x - a.x)
            let l = sprite(print, foot, at: CGPoint(x: p.x - sin(turn) * 3.4 * side, y: p.y + cos(turn) * 3.4 * side))
            l.setAffineTransform(CGAffineTransform(rotationAngle: turn))
            l.opacity = 0
            layer.addSublayer(l)
            prints.append((l, at))
            side = -side
        }

        let starBox = CGRect(x: -11, y: -11, width: 22, height: 22)
        func star(_ r: CGFloat) -> CGImage? { picture(starBox) { $0.ink(.star(0, 0, r), Comic.yellow, 1.9) } }
        let small = star(7.4), ring = picture(starBox) { [self] in $0.ink(ellipse(4.4), Comic.white, 2) }

        // the flag is always in colour: the goal is seen from the first step
        let flagBox = CGRect(x: -4, y: -45, width: 34, height: 48), end = Self.point(1)
        waves = look.still ? [] : (0..<24).compactMap { i in
            picture(flagBox, scale: Self.flagScale) { $0.flag(0, 0, height: 40, cloth: CGSize(width: 25, height: 17), phase: CGFloat(i) / 24 * 2 * .pi) }
        }
        let still = sprite(waves.first ?? picture(flagBox, scale: Self.flagScale) { $0.flag(0, 0, height: 40, cloth: CGSize(width: 25, height: 17)) },
                           flagBox, at: end, scale: Self.flagScale)
        flag.sublayers = nil
        flag.contents = still.contents; flag.bounds = still.bounds; flag.anchorPoint = still.anchorPoint; flag.position = still.position
        flag.removeAllAnimations()
        layer.addSublayer(flag)
        let big = sprite(star(9), starBox, at: end)
        flagStar.contents = big.contents; flagStar.bounds = big.bounds; flagStar.anchorPoint = big.anchorPoint; flagStar.position = big.position
        layer.addSublayer(flagStar)

        stops = []
        let box = CGRect(x: -22, y: -46, width: 44, height: 48)
        for (n, f) in [(2, 0.5), (1, 0.25), (0, 0.0), (3, 0.75)] {          // from the farthest to the nearest
            let p = Self.point(f)
            func image(_ off: Bool) -> CGImage? { picture(box, scale: Self.placeScale) { cg in cg.placed(-20, -39) { cg.place(n, off: off) } } }
            let off = image(true), on = image(false)
            let house = sprite(off, box, at: CGPoint(x: p.x, y: p.y - Self.wide / 2 + 1), scale: Self.placeScale)
            layer.addSublayer(house)
            let circle = n == 0 ? nil : sprite(ring, starBox, at: p)
            circle.map(layer.addSublayer)
            let mark = sprite(small, starBox, at: p)
            layer.addSublayer(mark)
            stops.append(Stop(fraction: f, picture: house, star: mark, ring: circle, off: off, on: on, taken: false))
        }

        let headBox = CGRect(x: -16, y: -16, width: 34, height: 36)
        let face = UIImage(named: "testina")
        let round = sprite(picture(headBox) { [self] cg in
            cg.placed(1.5, 3) { cg.ink(self.ellipse(13.5), Comic.ink) }
            cg.ink(self.ellipse(13.5), Comic.white, 2.8)
            UIGraphicsPushContext(cg)
            face?.draw(in: CGRect(x: -12.7, y: -12.8, width: 25, height: 25))
            UIGraphicsPopContext()
        }, headBox, at: .zero)
        head.contents = round.contents; head.bounds = round.bounds; head.anchorPoint = round.anchorPoint
        head.isHidden = look.unknown
        layer.addSublayer(head)
        place(value, pops: false, bob: 0, all: true)
    }

    @discardableResult
    private func place(_ new: Double, pops: Bool, bob: CGFloat, all: Bool = false) -> Bool {
        guard let look else { value = new; return false }
        value = look.unknown ? 0 : min(1, max(0, new))
        let started = value > 0.002
        var reached = false
        red.isHidden = !started
        red.strokeEnd = value
        for (l, at) in prints {
            let on: Float = at < CGFloat(value) * Self.length - 13 ? 1 : 0
            guard l.opacity != on else { continue }
            l.opacity = on
            if pops, on == 1 { l.add(change("opacity", [0, 1], 0.12), forKey: "in") }
        }
        for i in stops.indices {
            let house = stops[i].fraction == 0
            let taken = !look.unknown && (house || value >= stops[i].fraction - 1e-6)
            if taken != stops[i].taken || all {
                stops[i].picture.contents = taken ? stops[i].on : stops[i].off
                stops[i].ring?.isHidden = taken
                if pops, taken, !house {
                    reached = true
                    let colour = CATransition()
                    colour.duration = 0.2
                    stops[i].picture.add(colour, forKey: "colour")
                    stops[i].picture.add(change("transform.translation.y", [0, -4 * u, 0], 0.35), forKey: "hop")
                    stops[i].star.add(change("transform.scale", [0, 1.35, 1], 0.35), forKey: "pop")
                } else if taken, !house, !all { reached = true }
                stops[i].taken = taken
            }
            stops[i].star.isHidden = !(taken && started)
        }
        let done = value >= 1
        if done == flagStar.isHidden || all {
            flagStar.isHidden = !done
            if done, !all {
                reached = true
                if pops {
                    flagStar.add(change("transform.scale", [0, 1.35, 1], 0.35), forKey: "pop")
                    flag.add(change("transform.translation.y", [0, -6 * u, 0], 0.4), forKey: "hop")
                }
            }
            if done, waves.count > 1 {
                let wave = CAKeyframeAnimation(keyPath: "contents")
                wave.values = waves
                wave.calculationMode = .discrete
                wave.duration = 1.8
                wave.beginTime = CACurrentMediaTime() + (all ? 0 : 0.4)
                wave.repeatCount = .infinity
                wave.isRemovedOnCompletion = false          // goes on after the background
                flag.add(wave, forKey: "wave")
            } else { flag.removeAnimation(forKey: "wave") }
        }
        // she stands on the house at first, and beside the flag's pole at the end
        var p = Self.point(min(value, 0.925))
        if !started { p.x += 4 }
        p.y -= bob
        head.position = spot(p)
        return reached
    }

    private func change(_ key: String, _ values: [Any], _ time: Double) -> CAKeyframeAnimation {
        let a = CAKeyframeAnimation(keyPath: key)
        a.values = values
        a.duration = time
        a.timingFunctions = Array(repeating: CAMediaTimingFunction(name: .easeOut), count: values.count - 1)
        return a
    }
}

struct DayStripView: UIViewRepresentable {
    let look: DayStrip.Look
    let start: Double
    let remote: WorldRemote
    func makeUIView(context: Context) -> DayStrip { DayStrip() }
    func updateUIView(_ strip: DayStrip, context: Context) {
        remote.strip = strip
        strip.show(look, start: remote.count.share ?? start)
    }
}

/// What the Home says of the day while Slo walks: it counts with the road. Written only when it changes, so that only the
/// pieces that show it are drawn again.
@MainActor @Observable
final class DayCount {
    struct Words: Equatable { var place = "", left = "", done = false }
    private(set) var steps = 0
    private(set) var words = Words()
    /// Changes with a fade instead of counting (Reduce Motion).
    private(set) var fades = false
    /// Where the strip is: a strip made again starts from here.
    @ObservationIgnored fileprivate(set) var share: Double?
    @ObservationIgnored var read: (Int) -> Words = { _ in Words() }

    func show(_ n: Int, share: Double?, fades: Bool = false) {
        if let share { self.share = share }
        if self.fades != fades { self.fades = fades }
        if steps != n { steps = n }
        let new = read(n)
        if words != new { words = new }
    }
}
