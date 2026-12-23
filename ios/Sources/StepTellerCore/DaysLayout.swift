import Foundation

/// Where the days are (T-041 M4-3 §1): a whole number of them fits the screen, so the oldest one seen is always entire, 28 from
/// the left; today stays 43 from the right.
public struct DaysLayout: Equatable, Sendable {
    public let width: CGFloat
    /// Days before today.
    public let count: Int
    /// The least that fills the widest phone.
    public static let least = 7
    private static let first: CGFloat = 28, today: CGFloat = 43, gap: CGFloat = 62

    public init(width: CGFloat, known: Int) { self.width = width; count = max(Self.least, known) }

    /// How many steps of the road are on the screen, and how long one is: 48 at least.
    private var seen: CGFloat { max(1, ((width - Self.first - Self.today - Self.gap) / 48).rounded(.down)) }
    public var step: CGFloat { (width - Self.first - Self.today - Self.gap) / seen }
    /// All the road, and what is on the left of the screen when it is on today.
    public var length: CGFloat { max(width, Self.first + Self.today + Self.gap + step * CGFloat(count - 1)) }
    public var rest: CGFloat { length - width }
    /// 0 is the oldest, `count` today.
    public func x(_ i: Int) -> CGFloat { i == count ? length - Self.today : Self.first + step * CGFloat(i) }
    /// The road's wave, the same on the screen whatever the days.
    public func y(_ x: CGFloat) -> CGFloat { 312 + 6 * CGFloat(sin(Double(2 * CGFloat.pi * (x - rest) / 208 + 2.4))) }
}
