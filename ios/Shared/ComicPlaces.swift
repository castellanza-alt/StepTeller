import StepTellerCore
import SwiftUI

// What the Home and the widgets draw alike: ribbons, the places of the road, the flag, the day's little road.

/// The day's road, in points of a 393 × 852 screen.
enum DayLine {
    /// Width of the road; how large the places and the flag are on it.
    static let wide: CGFloat = 17, placeScale: CGFloat = 0.98, flagScale: CGFloat = 0.98 * 1.22

    /// The road's line, by length: 0 the house, 1 the flag.
    static let points: [CGPoint] = {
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
        let x = min(1, max(0, f)) * Double(points.count - 1), i = min(points.count - 2, Int(x)), t = CGFloat(x) - CGFloat(i)
        return CGPoint(x: points[i].x + (points[i + 1].x - points[i].x) * t, y: points[i].y + (points[i + 1].y - points[i].y) * t)
    }
}

extension CGContext {
    /// A paper ribbon with its folded tails, its corner at (x, y).
    func ribbon(_ text: String, _ x: CGFloat, _ y: CGFloat, size: CGFloat, turn: CGFloat, red: Bool = false, most: CGFloat = 340, least: CGFloat = 0.75, tail: CGFloat = 10) {
        let w = ComicType.width(text, size) + 24, h = size * 1.55
        placed(x, y, turn: turn, scale: min(1, max(least, most / (w + 2 * tail)))) {
            for (x0, v) in [(0, -1), (w, 1)] as [(CGFloat, CGFloat)] {
                ink(.polygon([CGPoint(x: x0 - v * 9, y: 5), CGPoint(x: x0 + v * tail, y: 5), CGPoint(x: x0 + v * (tail - 5), y: 5 + h / 2), CGPoint(x: x0 + v * tail, y: 5 + h),
                              CGPoint(x: x0 - v * 9, y: 5 + h)]), red ? Comic.redBack : Comic.paperBack, 2.2)
            }
            ink(CGPath(rect: CGRect(x: 0, y: 0, width: w, height: h), transform: nil), red ? Comic.redLow : Comic.paper, 2.4)
            letters(text, w / 2, h * 0.78, size, red ? Comic.white : Comic.ink, anchor: .middle)
        }
    }

    /// The five places of the road, each in a 40 × 40 box with its foot at (20, 39): house, train, bridge, temple, flag.
    func place(_ n: Int, off: Bool) {
        let red = off ? Comic.offRed : Comic.red, roof = off ? Comic.offRoof : Comic.roof, cream = off ? Comic.offCream : Comic.cream
        let wood = off ? Comic.offWood : Comic.wood, glass = off ? Comic.offGlass : Comic.glass, lamp = off ? Comic.offCream : Comic.yellow
        func p(_ d: String, _ c: Color, _ line: CGFloat = 2) { ink(.drawing(d), c, line) }
        switch n {
        case 0:
            p("M7,20 H33 V39 H7 Z", cream); p("M2,21 L10,7 H30 L38,21 Z", roof); p("M12,26 H20 V39 H12 Z", wood, 1.6); p("M24,25 H30 V31 H24 Z", lamp, 1.6)
            ink(.drawing("M13,12 L10,18 M20,11 V18 M27,12 L30,18"), nil, 1.4, Comic.white.opacity(0.7))
        case 1:
            p("M3,36 H37 V39 H3 Z", roof, 1.6); p("M8,10 Q8,5 13,5 H27 Q32,5 32,10 V35 H8 Z", cream); p("M8,24 H32 V35 H8 Z", red)
            p("M11,10 H19 V20 H11 Z", glass, 1.6); p("M21,10 H29 V20 H21 Z", glass, 1.6)
            for x in [13.0, 27] { ink(CGPath(ellipseIn: CGRect(x: x - 2.2, y: 27.3, width: 4.4, height: 4.4), transform: nil), lamp, 1.2) }
        case 2:
            p("M1,35 Q20,12 39,35 L33,39 Q20,24 7,39 Z", red)
            let rail = CGPath.drawing("M4,24 Q20,5 36,24 M4,34 V21 M13,26 V15 M20,23 V13 M27,26 V15 M36,34 V21")
            ink(rail, nil, 5.2); ink(rail, nil, 2.2, red)
        case 3:
            p("M9,27 H31 V39 H9 Z", red); p("M16,30 H24 V39 H16 Z", cream, 1.6); p("M2,28 Q10,24 12,18 H28 Q30,24 38,28 Z", roof)
            p("M13,12 H27 V19 H13 Z", red, 1.8); p("M6,14 Q14,10 20,3 Q26,10 34,14 Z", roof)
            ink(.drawing("M20,4 V-3"), nil, 4); ink(.drawing("M20,3 V-2"), nil, 1.6, lamp)
        default: flag(9, 39, height: 40, cloth: CGSize(width: 25, height: 17))
        }
    }

    /// Chequered flag: `phase` turns once for a whole wave.
    func flag(_ x: CGFloat, _ y: CGFloat, height h: CGFloat, cloth: CGSize, line: CGFloat = 2.2, phase: CGFloat = 0) {
        func f(_ u: CGFloat, _ v: CGFloat) -> CGPoint {
            // it is tied to the pole: the wave grows with the distance
            CGPoint(x: x + u * cloth.width, y: y - h + 2 + v * cloth.height + (sin(u * 5.2 - phase) + sin(phase) * (1 - u)) * cloth.height * 0.13)
        }
        for i in 0..<5 { for j in 0..<3 {
            let a = CGFloat(i) / 5, m = (CGFloat(i) + 0.5) / 5, b = CGFloat(i + 1) / 5, top = CGFloat(j) / 3, low = CGFloat(j + 1) / 3
            let c = (i + j) % 2 == 0 ? Comic.red : Comic.cream
            ink(.polygon([f(a, top), f(m, top), f(b, top), f(b, low), f(m, low), f(a, low)]), c, 0.4, c)
        } }
        let steps = (0...15).map { CGFloat($0) / 15 }
        ink(.polygon(steps.map { f($0, 0) } + steps.reversed().map { f($0, 1) }), nil, line)
        let pole = CGPath.drawing("M\(x),\(y) V\(y - h)")
        ink(pole, nil, line * 2.6); ink(pole, nil, line * 0.9, Comic.pole)
    }

    /// One of Slo's steps on the road, towards the right.
    func footprint(_ side: CGFloat = 0) {
        let p = CGMutablePath()
        p.addEllipse(in: CGRect(x: -2.5, y: side - 1.9, width: 5, height: 3.8))
        for (x, y) in [(3.3, -1.7), (3.9, 0), (3.3, 1.7)] as [(CGFloat, CGFloat)] { p.addEllipse(in: CGRect(x: x - 0.95, y: side + y - 0.95, width: 1.9, height: 1.9)) }
        ink(p, Comic.white)
    }

    /// The day's road as `DayStrip` shows it, all at once: for the widget.
    func dayRoad(_ light: SloLight, _ value: Double, head: UIImage?) {
        typealias L = DayLine
        let n = L.points.count, to = max(1, Int(value * Double(n - 1))), all = CGPath.polyline(L.points), started = value > 0.002, wide = L.wide
        if light == .night { ink(all, nil, wide + 9, Comic.thread) }
        placed(0, 4) { ink(all, nil, wide + 5, Comic.ink.opacity(0.22)) }
        ink(all, nil, wide + 5)
        ink(all, nil, wide, Comic.meadow(light).road)
        saveGState()
        setLineDash(phase: 0, lengths: [6, 7])
        setLineCap(.butt)
        addPath(.polyline(Array(L.points[min(to, n - 2)...])))
        setStrokeColor(UIColor(Comic.ink.opacity(0.38)).cgColor)
        setLineWidth(1.8)
        strokePath()
        restoreGState()
        if started {
            ink(.polyline(Array(L.points[...to])), nil, wide, Comic.red)
            for (i, at) in stride(from: CGFloat(12), to: CGFloat(value) * L.length - 13, by: 8.5).enumerated() {
                let f = Double(at / L.length), a = L.point(f - 0.01), b = L.point(f + 0.01), p = L.point(f)
                placed(p.x, p.y, turn: atan2(b.y - a.y, b.x - a.x) * 180 / .pi) { footprint(i % 2 == 0 ? 3.4 : -3.4) }
            }
        }
        let end = L.point(1)
        placed(end.x, end.y, scale: L.flagScale) { flag(0, 0, height: 40, cloth: CGSize(width: 25, height: 17)) }
        if value >= 1 { ink(.star(end.x, end.y, 9), Comic.yellow, 1.9) }
        for (i, f) in [(2, 0.5), (1, 0.25), (0, 0.0), (3, 0.75)] {          // from the farthest to the nearest
            let p = L.point(f), taken = value >= f - 1e-6
            placed(p.x, p.y - wide / 2 + 1, scale: L.placeScale) { placed(-20, -39) { place(i, off: !taken) } }
            if taken, started { ink(.star(p.x, p.y, 7.4), Comic.yellow, 1.9) }
            else { ink(CGPath(ellipseIn: CGRect(x: p.x - 4.4, y: p.y - 4.4, width: 8.8, height: 8.8), transform: nil), Comic.white, 2) }
        }
        var p = L.point(min(value, 0.925))
        if !started { p.x += 4 }
        func circle(_ x: CGFloat, _ y: CGFloat) -> CGPath { CGPath(ellipseIn: CGRect(x: x - 13.5, y: y - 13.5, width: 27, height: 27), transform: nil) }
        ink(circle(p.x + 1.5, p.y + 3), Comic.ink)
        ink(circle(p.x, p.y), Comic.white, 2.8)
        UIGraphicsPushContext(self)
        head?.draw(in: CGRect(x: p.x - 12.7, y: p.y - 12.8, width: 25, height: 25))
        UIGraphicsPopContext()
    }
}
