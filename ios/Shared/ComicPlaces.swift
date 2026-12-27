import StepTellerCore
import SwiftUI

// What the pages draw alike: ribbons, the flag.

/// The day's way to the goal.
enum DayLine {
    /// Three notches, at the quarters.
    static let quarters = [0.25, 0.5, 0.75]
}

extension CGContext {
    /// A paper ribbon with its folded tails, its corner at (x, y). `filled`: yellow from the left up to there (0 … 1), with three notches at the
    /// quarters.
    func ribbon(_ text: String, _ x: CGFloat, _ y: CGFloat, size: CGFloat, turn: CGFloat, most: CGFloat = 340, least: CGFloat = 0.75, tail: CGFloat = 10,
                filled: CGFloat? = nil) {
        let w = ComicType.width(text, size) + 24, h = size * 1.55
        placed(x, y, turn: turn, scale: min(1, max(least, most / (w + 2 * tail)))) {
            for (x0, v) in [(0, -1), (w, 1)] as [(CGFloat, CGFloat)] {
                ink(.polygon([CGPoint(x: x0 - v * 9, y: 5), CGPoint(x: x0 + v * tail, y: 5), CGPoint(x: x0 + v * (tail - 5), y: 5 + h / 2), CGPoint(x: x0 + v * tail, y: 5 + h),
                              CGPoint(x: x0 - v * 9, y: 5 + h)]), Comic.paperBack, 2.2)
            }
            let band = CGPath(rect: CGRect(x: 0, y: 0, width: w, height: h), transform: nil)
            ink(band, Comic.paper)
            if let filled {
                let full: CGFloat = w * min(1, max(0, filled))
                ink(CGPath(rect: CGRect(x: 0, y: 0, width: full, height: h), transform: nil), Comic.yellow)
                for q in DayLine.quarters {
                    let at: CGFloat = w * CGFloat(q)
                    ink(.polyline([CGPoint(x: at, y: h - 2.7), CGPoint(x: at, y: h)]), nil, 1.8)
                }
            }
            ink(band, nil, 2.4)
            letters(text, w / 2, h * 0.78, size, Comic.ink, anchor: .middle)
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
}
