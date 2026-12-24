import Foundation

/// The comparison with the usual of one count, kept for the widget (D-076): with the phone locked the usual cannot be read. Only its
/// result, with the steps and the moment it is about, so that it is never said of another count.
public struct UsualComparison: Codable, Equatable, Sendable {
    public let steps: Int
    public let counted: Date
    public let standing: Usual.Standing

    /// Still true of these steps: at most two hours later, and never on another day.
    public func holds(steps: Int, now: Date, calendar: Calendar) -> Bool {
        steps == self.steps && WidgetMoments.canCompare(counted: counted, now: now) && calendar.isDate(counted, inSameDayAs: now)
    }

    /// What to keep after a new count. `usual` is nil when it is not known or the phone is locked: then the comparison there was stays,
    /// as long as it holds and nobody has walked since.
    public static func after(steps: Int, now: Date, usual: Usual?, saved: UsualComparison?, calendar: Calendar) -> UsualComparison? {
        if let usual {
            return usual.standing(steps: steps, at: now, calendar: calendar).map { UsualComparison(steps: steps, counted: now, standing: $0) }
        }
        return saved.flatMap { $0.holds(steps: steps, now: now, calendar: calendar) ? $0 : nil }
    }
}
