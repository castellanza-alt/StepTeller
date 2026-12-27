import Observation

/// What the Home says of the day while Slo walks: it counts with the road. Written only when it changes, so that only the
/// pieces that show it are drawn again.
@MainActor @Observable
final class DayCount {
    /// `short`: with very large text.
    struct Words: Equatable { var left = "", short = "", done = false }
    private(set) var steps = 0
    private(set) var words = Words()
    /// Changes with a fade instead of counting (Reduce Motion).
    private(set) var fades = false
    /// Where she is on the road: another walk goes on from here.
    @ObservationIgnored private(set) var share: Double?
    @ObservationIgnored var read: (Int) -> Words = { _ in Words() }

    func show(_ n: Int, share: Double?, fades: Bool = false) {
        if let share { self.share = share }
        if self.fades != fades { self.fades = fades }
        if steps != n { steps = n }
        let new = read(n)
        if words != new { words = new }
    }
}
