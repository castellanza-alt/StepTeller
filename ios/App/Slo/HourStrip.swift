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
        let share = CGFloat(share), w = walk.map { share < $0.last ? (share, progress, share) : $0 } ?? (share, progress, share)
        walk = (w.0, w.1, share)
        go(to: share >= 1 ? 1 : w.1 + (1 - w.1) * (share - w.0) / max(0.001, 1 - w.0))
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
        if last > 0 { go(to: progress + CGFloat(min(0.05, now - last) / Self.time)) }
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
            let start = inTurn && count > 0 ? min(1, CGFloat(i) / CGFloat(count)) * 0.65 : 0, t = min(1, max(0, (progress - start) / (inTurn ? 0.35 : 1)))
            shown[i] = from[i].to(to[i], progress >= 1 ? 1 : 1 - pow(1 - t, 3))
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
    private var middle: CGFloat { look?.large == true ? 780 : 786 }
    private var pitch: CGFloat { (Self.right - Self.left) / CGFloat(max(1, bars.count)) }
    /// Of a capsule: 13.6 with eighteen hours.
    private var wide: CGFloat { pitch * 0.722 }

    private func shapes(_ day: DayHours) -> [Shape] {
        zip(day.first..., day.hours).map { hour, state in
            let ring: CGFloat = hour == day.current ? 1 : 0
            return switch state {
            case .unknown: Shape()
            case .still: Shape(still: 1, unknown: 0, ring: ring)
            case .walked(let share): Shape(height: max(wide * 0.6, 2 * Self.half * share), unknown: 0, ring: ring)
            }
        }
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
            light.startPoint = CGPoint(x: 0.5, y: (middle + Self.half - Self.area.minY) / Self.area.height)
            light.endPoint = CGPoint(x: 0.5, y: (middle - Self.half - Self.area.minY) / Self.area.height)
            light.opacity = 0.6
            light.mask = glows
            layer.addSublayer(light)
        }
        let blur = night ? Self.blurred(wide + 2, around: Self.around, by: 3, u: u) : nil
        for bar in bars {
            if night {
                bar.glow.contents = blur
                bar.glow.contentsScale = CGFloat(blur?.width ?? 1) / ((wide + 2 + 2 * Self.around) * u)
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
            for l in [bar.unknown, bar.still, bar.ink, bar.fill] { layer.addSublayer(l) }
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
            let x = Self.left + (CGFloat(i) + 0.5) * pitch, tall = s.height, w = min(wide, tall)
            /// The capsule, or a dot, larger by `more`.
            func place(_ l: CALayer, _ w: CGFloat, _ h: CGFloat, more: CGFloat = 0, dx: CGFloat = 0, dy: CGFloat = 0) {
                l.bounds = CGRect(x: 0, y: 0, width: (w + 2 * more) * u, height: (h + 2 * more) * u)
                l.position = CGPoint(x: (x + dx) * u, y: (y + dy) * u)
                l.cornerRadius = min(w, h) / 2 * u + more * u
            }
            let there = tall > 0.01
            for l in [bar.shadow, bar.glow, bar.ink, bar.fill] { l.isHidden = !there }
            if there {
                place(bar.ink, w, tall, more: Self.line / 2)
                let inside = max(0, tall - Self.line)
                place(bar.fill, max(0, w - Self.line), inside)
                // the colours stand still between two heights: a low capsule shows only their middle
                if inside > 0 {
                    bar.fill.startPoint = CGPoint(x: 0.5, y: 0.5 + Self.half / inside)
                    bar.fill.endPoint = CGPoint(x: 0.5, y: 0.5 - Self.half / inside)
                }
                place(bar.shadow, w, tall, more: Self.line / 2, dx: 0.8, dy: 2.6)
                place(bar.glow, w, tall, more: 1 + Self.around)
                bar.glow.cornerRadius = 0
                // a circle gets smaller whole; taller than that, only its middle gets longer
                bar.glow.contentsCenter = tall > wide ? CGRect(x: 0, y: 0.49, width: 1, height: 0.02) : CGRect(x: 0, y: 0, width: 1, height: 1)
            }
            place(bar.unknown, wide * 0.48, wide * 0.48)
            bar.unknown.opacity = Float(s.unknown)
            // its edge is half inside and half outside
            place(bar.still, wide * 0.62, wide * 0.62, more: 0.6)
            bar.still.opacity = Float(s.still)
            place(bar.ring, max(w, wide * 0.62), max(tall, wide * 0.62), more: Self.line / 2 + 2.4)
            bar.ring.opacity = Float(s.ring)
        }
        drawn = shown
    }

    private func marks(_ cg: CGContext, _ day: DayHours, _ color: Color, _ look: Look) {
        let top = middle - Self.half - 1, foot = middle + Self.half + 3, size: CGFloat = look.large ? 13 : 9.5
        let system = UIFont.systemFont(ofSize: size, weight: .semibold), font = UIFont(descriptor: system.fontDescriptor.withDesign(.rounded) ?? system.fontDescriptor, size: size)
        let ink = UIColor(color.opacity(look.strong ? 1 : 0.72))
        for hour in day.labels {
            let x = Self.left + CGFloat(hour - day.first) * pitch
            cg.saveGState()
            cg.setLineDash(phase: 0, lengths: [1.2, 3.4])
            cg.ink(.polyline([CGPoint(x: x, y: top), CGPoint(x: x, y: foot)]), nil, 0.8, color.opacity(0.3))
            cg.restoreGState()
            UIGraphicsPushContext(cg)
            let text = NSAttributedString(string: LocalFormat.hour(hour), attributes: [.font: font, .foregroundColor: ink])
            text.draw(at: CGPoint(x: x - text.size().width / 2, y: middle + Self.half + (look.large ? 17 : 13.5) - font.ascender))
            UIGraphicsPopContext()
        }
    }

    /// A circle with soft edges, `around` it the room for them.
    private static func blurred(_ size: CGFloat, around: CGFloat, by radius: CGFloat, u: CGFloat) -> CGImage? {
        let full = size + 2 * around, reach = full / 2
        let stops = stride(from: 0.0, through: 1, by: 0.05).map { at in
            Gradient.Stop(color: Comic.white.opacity(erfc((at * reach - size / 2) / (radius * 2.0.squareRoot())) / 2), location: at)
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
