import StepTellerCore
import SwiftUI
import UIKit

/// Today hour by hour at the bottom of the Home (T-068, D-083): a capsule for each hour, centred on a line. Layers only: while Slo walks
/// `WorldRemote` moves it at each frame, otherwise it moves by itself for a moment. Measures in points of a 393 × 852 screen, times `u`.
@MainActor
final class HourStrip: UIView {
    struct Look: Equatable {
        var light = SloLight.day
        var still = false
        /// Very large text: larger numbers, and a little higher.
        var large = false
        /// Increase Contrast.
        var strong = false
        var u: CGFloat = 1
    }
    /// What of the 393 × 852 drawing this view covers.
    static let area = CGRect(x: 0, y: 736, width: 393, height: 116)

    /// How an hour looks, all in numbers, so that it goes from one to the other.
    private struct Shape: Equatable {
        /// Of the capsule; 0: only a dot.
        var height: CGFloat = 0
        /// The light dot, the dark one, the ring of now.
        var still: CGFloat = 0, unknown: CGFloat = 1, ring: CGFloat = 0
        func to(_ end: Shape, _ t: CGFloat) -> Shape {
            func mix(_ a: CGFloat, _ b: CGFloat) -> CGFloat { a + (b - a) * t }
            return Shape(height: mix(height, end.height), still: mix(still, end.still), unknown: mix(unknown, end.unknown), ring: mix(ring, end.ring))
        }
    }
    /// The layers of an hour: from below, the shadow or the light around, the ring, the ink and the colours; then the dots.
    private struct Bar {
        let shadow = CALayer(), glow = CALayer(), ring = CALayer(), ink = CALayer(), fill = CAGradientLayer(), still = CALayer(), unknown = CALayer()
    }

    private var look: Look?
    private var hours: DayHours?
    private var bars: [Bar] = []
    private var from: [Shape] = [], shown: [Shape] = [], to: [Shape] = []
    /// From left to right, when nothing was there; else all together.
    private var inTurn = false
    /// 0 … 1; it goes with her walk (from which point of it, and of this), or by the clock.
    private var progress: CGFloat = 1
    private var walk: (share: CGFloat, progress: CGFloat, last: CGFloat)?
    private var withWalk = false
    private var link: CADisplayLink?
    private var last: CFTimeInterval = 0
    private static let time: CFTimeInterval = 0.6

    override init(frame: CGRect) {
        super.init(frame: frame)
        isUserInteractionEnabled = false
        accessibilityElementsHidden = true
    }
    required init?(coder: NSCoder) { fatalError() }

    /// `before`: what was here the last time, if the strip is made again. `walking`: Slo is on her way, and what is new goes with her.
    func show(_ new: Look, _ day: DayHours, before: DayHours, walking: Bool) {
        if new != look {
            if look != nil, look?.u == new.u { fade(new.still ? 0.3 : 0.8) }
            finish()
            look = new
            hours = hours ?? before
            build()
        }
        guard let old = hours, day != old else { return }
        hours = day
        let moved = day.first != old.first
        if new.still || (moved && !old.isBlank) {
            fade(0.3)
            stop()
            build()
            return
        }
        if moved {
            build()
            shown = shown.map { _ in Shape() }
            draw()
        }
        inTurn = old.isBlank || (inTurn && progress < 1)
        from = shown
        to = shapes(day)
        progress = 0
        walk = nil
        withWalk = walking
        if walking { stop() } else { run() }
    }

    /// Slo walks: `share` of her way is done.
    func follow(_ share: Double) {
        guard progress < 1 else { return }
        stop()
        withWalk = true
        let share = CGFloat(share)
        var start: CGFloat = share, done: CGFloat = progress
        if let walk, share >= walk.last { start = walk.share; done = walk.progress }
        walk = (start, done, share)
        guard share < 1 else { return go(to: 1) }
        let rest: CGFloat = max(0.001, 1 - start)
        let more: CGFloat = (1 - done) * (share - start) / rest
        go(to: done + more)
    }

    /// She does not walk, after all: what is new goes by the clock.
    func alone() {
        guard progress < 1, link == nil else { return }
        if look?.still == true || window == nil { return finish() }
        withWalk = false
        walk = nil
        run()
    }

    // MARK: moving

    private func run() {
        guard link == nil, window != nil else { return }
        let new = CADisplayLink(target: WeakTick(self), selector: #selector(WeakTick.tick))
        new.preferredFrameRateRange = CAFrameRateRange(minimum: 60, maximum: 60, preferred: 60)
        new.add(to: .main, forMode: .common)
        link = new
        last = 0
    }
    private func stop() { link?.invalidate(); link = nil }

    fileprivate func tick(_ now: CFTimeInterval) {
        // a phone busy for a moment does not skip it
        if last > 0 {
            let gone: CFTimeInterval = min(0.05, now - last)
            go(to: progress + CGFloat(gone / Self.time))
        }
        last = now
        if progress >= 1 { stop() }
    }

    private func finish() {
        stop()
        guard progress < 1 else { return }
        go(to: 1)
    }

    override func didMoveToWindow() {
        super.didMoveToWindow()
        if window == nil { finish() } else if progress < 1, !withWalk { run() }
    }

    private func go(to new: CGFloat) {
        progress = min(1, max(0, new))
        let count = to.lastIndex { $0.unknown < 1 } ?? 0
        for i in to.indices {
            // each hour takes a third of the whole, one after the other
            var start: CGFloat = 0
            if inTurn, count > 0 { start = min(1, CGFloat(i) / CGFloat(count)) * 0.65 }
            let long: CGFloat = inTurn ? 0.35 : 1, t: CGFloat = min(1, max(0, (progress - start) / long))
            let left: CGFloat = pow(1 - t, 3), eased: CGFloat = progress >= 1 ? 1 : 1 - left
            shown[i] = from[i].to(to[i], eased)
        }
        draw()
    }

    private func fade(_ time: Double) {
        guard window != nil else { return }
        let fade = CATransition()
        fade.duration = time
        layer.add(fade, forKey: "fade")
    }

    // MARK: drawing

    private static let left: CGFloat = 27, right: CGFloat = 366, half: CGFloat = 33, line: CGFloat = 2, around: CGFloat = 9
    /// The numbers stay this far from the sides, for the round corners of the screen. The small ones, lower, move in a little more.
    private static let edge: CGFloat = 20, more: CGFloat = 3
    private var middle: CGFloat { look?.large == true ? 780 : 786 }
    private var pitch: CGFloat { (Self.right - Self.left) / CGFloat(max(1, bars.count)) }
    /// Of a capsule: 13.6 with eighteen hours.
    private var wide: CGFloat { pitch * 0.722 }

    private func shapes(_ day: DayHours) -> [Shape] {
        var all: [Shape] = []
        for (i, state) in day.hours.enumerated() {
            let ring: CGFloat = day.first + i == day.current ? 1 : 0
            switch state {
            case .unknown: all.append(Shape())
            case .still: all.append(Shape(still: 1, unknown: 0, ring: ring))
            case .walked(let share):
                let least: CGFloat = wide * 0.6, tall: CGFloat = 2 * Self.half * CGFloat(share)
                all.append(Shape(height: max(least, tall), unknown: 0, ring: ring))
            }
        }
        return all
    }

    private func build() {
        guard let look, let hours else { return }
        CATransaction.begin()
        CATransaction.setDisableActions(true)
        defer { CATransaction.commit() }
        layer.sublayers?.forEach { $0.removeFromSuperlayer() }
        let c = Comic.field(look.light), u = look.u, night = look.light == .night
        bars = hours.hours.map { _ in Bar() }

        // the numbers and their lines do not move
        let marks = CALayer()
        marks.frame = CGRect(x: 0, y: 0, width: Self.area.width * u, height: Self.area.height * u)
        marks.contents = ComicImage.make(Self.area, u: u) { [self] cg in self.marks(cg, hours, c.label, look) }
        layer.addSublayer(marks)

        // the light around the capsules: their colours, through their blurred shapes
        let light = CAGradientLayer(), glows = CALayer()
        if night {
            light.frame = marks.frame
            light.colors = c.capsule.map { UIColor($0.color).cgColor }
            light.locations = c.capsule.map { NSNumber(value: Double($0.location)) }
            let line: CGFloat = middle - Self.area.minY, foot: CGFloat = line + Self.half, top: CGFloat = line - Self.half
            light.startPoint = CGPoint(x: 0.5, y: foot / Self.area.height)
            light.endPoint = CGPoint(x: 0.5, y: top / Self.area.height)
            light.opacity = 0.6
            light.mask = glows
            layer.addSublayer(light)
        }
        let blur = night ? Self.blurred(wide + 2, around: Self.around, by: 3, u: u) : nil
        let blurWide: CGFloat = (wide + 2 + 2 * Self.around) * u, blurScale: CGFloat = CGFloat(blur?.width ?? 1) / blurWide
        for bar in bars {
            if night {
                bar.glow.contents = blur
                bar.glow.contentsScale = blurScale
                glows.addSublayer(bar.glow)
            } else {
                bar.shadow.backgroundColor = UIColor(Comic.ink.opacity(0.25)).cgColor
                layer.addSublayer(bar.shadow)
            }
        }
        for bar in bars { bar.ring.backgroundColor = UIColor(c.ring).cgColor; layer.addSublayer(bar.ring) }
        for bar in bars {
            bar.unknown.backgroundColor = UIColor(c.unknown).cgColor
            bar.still.backgroundColor = UIColor(c.still).cgColor
            bar.still.borderColor = UIColor(c.stillEdge).cgColor
            bar.still.borderWidth = 1.2 * u
            bar.ink.backgroundColor = UIColor(Comic.ink).cgColor
            bar.fill.colors = c.capsule.map { UIColor($0.color).cgColor }
            bar.fill.locations = c.capsule.map { NSNumber(value: Double($0.location)) }
            let above: [CALayer] = [bar.unknown, bar.still, bar.ink, bar.fill]
            for l in above { layer.addSublayer(l) }
        }
        shown = shapes(hours)
        from = shown
        to = shown
        progress = 1
        draw(all: true)
    }

    private var drawn: [Shape] = []
    /// Only the hours that changed since the last time.
    private func draw(all: Bool = false) {
        guard let look, shown.count == bars.count else { return }
        CATransaction.begin()
        CATransaction.setDisableActions(true)
        defer { CATransaction.commit() }
        let u = look.u, y = middle - Self.area.minY
        for (i, (bar, s)) in zip(bars, shown).enumerated() {
            guard all || drawn.count != shown.count || drawn[i] != s else { continue }
            let turn: CGFloat = CGFloat(i) + 0.5, x: CGFloat = Self.left + turn * pitch
            let tall: CGFloat = s.height, w: CGFloat = min(wide, tall)
            /// The capsule, or a dot, larger by `more`.
            func place(_ l: CALayer, _ w: CGFloat, _ h: CGFloat, more: CGFloat = 0, dx: CGFloat = 0, dy: CGFloat = 0) {
                let width: CGFloat = (w + 2 * more) * u, height: CGFloat = (h + 2 * more) * u
                l.bounds = CGRect(x: 0, y: 0, width: width, height: height)
                let px: CGFloat = (x + dx) * u, py: CGFloat = (y + dy) * u
                l.position = CGPoint(x: px, y: py)
                let round: CGFloat = min(w, h) / 2 * u
                l.cornerRadius = round + more * u
            }
            let there = tall > 0.01
            let capsule: [CALayer] = [bar.shadow, bar.glow, bar.ink, bar.fill]
            for l in capsule { l.isHidden = !there }
            if there {
                place(bar.ink, w, tall, more: Self.line / 2)
                let inside = max(0, tall - Self.line)
                place(bar.fill, max(0, w - Self.line), inside)
                // the colours stand still between two heights: a low capsule shows only their middle
                if inside > 0 {
                    let far: CGFloat = Self.half / inside
                    bar.fill.startPoint = CGPoint(x: 0.5, y: 0.5 + far)
                    bar.fill.endPoint = CGPoint(x: 0.5, y: 0.5 - far)
                }
                place(bar.shadow, w, tall, more: Self.line / 2, dx: 0.8, dy: 2.6)
                place(bar.glow, w, tall, more: 1 + Self.around)
                bar.glow.cornerRadius = 0
                // a circle gets smaller whole; taller than that, only its middle gets longer
                bar.glow.contentsCenter = tall > wide ? CGRect(x: 0, y: 0.49, width: 1, height: 0.02) : CGRect(x: 0, y: 0, width: 1, height: 1)
            }
            let dark: CGFloat = wide * 0.48, pale: CGFloat = wide * 0.62
            place(bar.unknown, dark, dark)
            bar.unknown.opacity = Float(s.unknown)
            // its edge is half inside and half outside
            place(bar.still, pale, pale, more: 0.6)
            bar.still.opacity = Float(s.still)
            place(bar.ring, max(w, pale), max(tall, pale), more: Self.line / 2 + 2.4)
            bar.ring.opacity = Float(s.ring)
        }
        drawn = shown
    }

    private func marks(_ cg: CGContext, _ day: DayHours, _ color: Color, _ look: Look) {
        let top: CGFloat = middle - Self.half - 1, foot: CGFloat = middle + Self.half + 3, size: CGFloat = look.large ? 13 : 9.5
        let under: CGFloat = look.large ? 17 : 13.5, base: CGFloat = middle + Self.half + under
        let system = UIFont.systemFont(ofSize: size, weight: .semibold), font = UIFont(descriptor: system.fontDescriptor.withDesign(.rounded) ?? system.fontDescriptor, size: size)
        let ink = UIColor(color.opacity(look.strong ? 1 : 0.72))
        for hour in day.labels {
            let x: CGFloat = Self.left + CGFloat(hour - day.first) * pitch
            cg.saveGState()
            cg.setLineDash(phase: 0, lengths: [1.2, 3.4])
            cg.ink(.polyline([CGPoint(x: x, y: top), CGPoint(x: x, y: foot)]), nil, 0.8, color.opacity(0.3))
            cg.restoreGState()
            UIGraphicsPushContext(cg)
            let text = NSAttributedString(string: LocalFormat.hour(hour), attributes: [.font: font, .foregroundColor: ink])
            // centred on its line, or as near as the corner of the screen allows
            let long: CGFloat = text.size().width, centred: CGFloat = x - long / 2, most: CGFloat = Self.area.width - Self.edge - long
            let fits: Bool = centred >= Self.edge && centred <= most
            let more: CGFloat = fits || look.large ? 0 : Self.more
            let corner: CGFloat = max(Self.edge + more, min(centred, most - more))
            text.draw(at: CGPoint(x: corner, y: base - font.ascender))
            UIGraphicsPopContext()
        }
    }

    /// A circle with soft edges, `around` it the room for them.
    private static func blurred(_ size: CGFloat, around: CGFloat, by radius: CGFloat, u: CGFloat) -> CGImage? {
        let full: CGFloat = size + 2 * around, reach: CGFloat = full / 2
        // in small steps with their types: the older compiler of the CI gives up on the whole
        let edge: Double = Double(size) / 2, soft: Double = Double(radius) * 2.0.squareRoot()
        var stops: [Gradient.Stop] = []
        for at: Double in stride(from: 0.0, through: 1.0, by: 0.05) {
            let away: Double = (at * Double(reach) - edge) / soft
            let strength: Double = erfc(away) / 2
            stops.append(Gradient.Stop(color: Comic.white.opacity(strength), location: CGFloat(at)))
        }
        return ComicImage.make(CGRect(x: 0, y: 0, width: full, height: full), u: u) { $0.glow(stops, at: CGPoint(x: reach, y: reach), reach: reach) }
    }
}

/// The display link does not keep the view alive.
@MainActor
private final class WeakTick: NSObject {
    weak var strip: HourStrip?
    init(_ strip: HourStrip) { self.strip = strip }
    @objc func tick(_ link: CADisplayLink) { if let strip { strip.tick(link.targetTimestamp) } else { link.invalidate() } }
}

struct HourStripView: UIViewRepresentable {
    let look: HourStrip.Look
    let hours: DayHours
    /// The Home is covered, or the launch screen is still there: what is new waits.
    let waits: Bool
    let remote: WorldRemote
    func makeUIView(context: Context) -> HourStrip { HourStrip() }
    func updateUIView(_ strip: HourStrip, context: Context) {
        remote.hours = strip
        let before = remote.hoursShown ?? DayHours(nil, now: AppClock.now(), calendar: .current), now = waits ? before : hours
        strip.show(look, now, before: before, walking: remote.isWalking)
        if !waits { remote.hoursShown = now }
    }
}
