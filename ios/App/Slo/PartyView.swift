import StepTellerCore
import SwiftUI

/// What is being celebrated: the goal or one of the Jolly events.
enum PartyItem: Equatable, Identifiable {
    case goal(steps: Int, goal: Int, streak: Int)
    case jolly(JollyPopupItem)

    var id: String {
        switch self { case .goal: "goal"; case .jolly(let item): item.id }
    }
    var isGoal: Bool { if case .goal = self { true } else { false } }
}

/// Celebration (T-041 M4-2), over the Home's world: the shout that becomes the title, the plate with the days or the words of
/// the Jolly, the button. When each piece comes is in `PartyShow`; Slo, the rays and the card are in `RoadWorld`.
struct PartyView: View {
    let item: PartyItem
    let show: PartyShow
    let onClose: () -> Void
    @Environment(\.slo) private var c
    @Environment(\.accessibilityReduceMotion) private var still
    @Environment(\.dynamicTypeSize) private var type
    @Environment(\.colorSchemeContrast) private var contrast
    @State private var buttonHeight: CGFloat = 64
    @AccessibilityFocusState private var reading: Bool

    private var large: Bool { type.isAccessibilitySize }
    private var ready: Bool { show.past(show.score.ready) }

    var body: some View {
        GeometryReader { geo in
            let l = HomeLayout(geo, party: item, large: large), u = l.u
            let foot = (l.short ? 20 : 32) * u
            ZStack(alignment: .topLeading) {
                if confetti > 0, !large, !show.ended, show.past(show.score.second) { Confetti(count: confetti, still: still) }
                if large { sheet(l) } else { comic(l) }
                RedButton(L10n.text(item.isGoal ? "party.cheer" : "party.thanks"), u: u) { close() }
                    .onGeometryChange(for: CGFloat.self) { $0.size.height } action: { buttonHeight = $0 }
                    .padding(.horizontal, 24 * u)
                    .frame(height: l.size.height - foot, alignment: .bottom)
                    .offset(y: show.past(show.score.button) ? 0 : 110 * u)
                    .opacity(show.past(show.score.button) ? 1 : 0)
                    .animation(still ? nil : .easeOut(duration: 0.35), value: show.past(show.score.button))
                    .allowsHitTesting(ready)
                    .accessibilityHidden(!ready)
                    .accessibilitySortPriority(-1)          // last, after the title and the words
            }
            .frame(width: l.size.width, height: l.size.height, alignment: .topLeading)
            .ignoresSafeArea()
        }
        .dynamicTypeSize(...DynamicTypeSize.accessibility1)
        .accessibilityElement(children: .contain)
        .accessibilityAddTraits(.isModal)
        .accessibilityAction(.escape) { close() }
        .task(id: ready) {
            // the drawing is over: VoiceOver on the title
            guard ready else { return }
            try? await Task.sleep(for: .seconds(0.4))
            if !Task.isCancelled { reading = true }
        }
    }

    private func close() { if ready { onClose() } }

    private var confetti: Int {
        switch item {
        case .goal: 60
        case .jolly(let j): j.kind == .used ? 0 : 34
        }
    }

    // MARK: comic

    @ViewBuilder private func comic(_ l: HomeLayout) -> some View {
        let u = l.u, title = heading, score = show.score
        // short screens: a little lower than the rule, not to touch the edge; the Jolly's title is smaller too
        let k: CGFloat = l.short && !item.isGoal ? 0.84 : 1
        let top = l.top + (l.short ? 12 * u : 0) + title.y * (1 - k) * 0.55 * u
        ZStack(alignment: .topLeading) {
            ForEach(title.lines.indices, id: \.self) { i in
                if i > 0 || !show.shouts {
                    let there = show.past(i == 0 ? score.first : score.second), middle = title.middle(i)
                    ComicCanvas(area: Self.area, u: u * k) { title.draw(i, $0) }
                        .scaleEffect(there || still ? 1 : 1.4, anchor: UnitPoint(x: middle.x / Self.area.width, y: (middle.y - Self.area.minY) / Self.area.height))
                        .opacity(there ? 1 : 0)
                        .animation(still ? nil : .easeIn(duration: 0.2), value: there)
                }
            }
            if let days {
                let there = show.past(score.plate)
                ComicCanvas(area: Self.area, u: u * k) { title.plate(days, $0) }
                    .offset(x: there || still ? 0 : -30 * u)
                    .opacity(there ? 1 : 0)
                    .animation(still ? nil : .easeOut(duration: 0.2), value: there)
            }
        }
        .offset(x: (1 - k) / 2 * l.size.width, y: top)
        if show.shouts { shout(l, title, top: top) }
        if case .jolly = item { caption(l) }
        spoken(l)
    }
    /// Enough for the title wherever it is.
    private static let area = CGRect(x: 0, y: 40, width: 393, height: 300)

    /// The cloud goes, her word flies to its place and turns gold.
    private func shout(_ l: HomeLayout, _ title: PartyTitle, top: CGFloat) -> some View {
        let u = l.u, said = show.past(show.score.shout), flies = show.past(show.score.first), halftone = title.halftone
        let down = (l.base - top) / u + 384 - title.y
        let head = UnitPoint(x: 176 / 393, y: 432 / 500)
        return ZStack(alignment: .topLeading) {
            ComicCanvas(area: CGRect(x: 0, y: 0, width: 393, height: 500), u: u) { $0.shoutCloud(dots: halftone) }
                .scaleEffect(said ? 1 : 0.7, anchor: head)
                .opacity(said && !flies ? 1 : 0)
                .offset(y: l.base)
                .animation(.easeOut(duration: 0.15), value: flies)
            FlyingWord(title: title, down: down, u: u, q: flies ? 1 : 0)
                .animation(.easeInOut(duration: 0.4), value: flies)
                .scaleEffect(said ? 1 : 0.7, anchor: UnitPoint(x: head.x, y: 0.88))
                .opacity(said ? 1 : 0)
                .offset(y: top)
        }
        .animation(.spring(duration: 0.25, bounce: 0.35), value: said)
    }

    /// The words of a Jolly, on a paper label.
    private func caption(_ l: HomeLayout) -> some View {
        let u = l.u, there = show.past(show.score.caption)
        // never closer than 12 to the button
        let room = l.size.height - (l.short ? 20 : 32) * u - buttonHeight - 12 * u - (l.base + 630 * u)
        return ViewThatFits(in: .vertical) {
            ForEach([1, 0.9, 0.8, 0.7, 0.6] as [CGFloat], id: \.self) { label(u: u, scale: $0) }
        }
        .frame(maxHeight: max(60, room), alignment: .top)
        .rotationEffect(.degrees(-1), anchor: .topLeading)
        .offset(x: 24 * u, y: l.base + 630 * u)
        .opacity(there ? 1 : 0)
        .animation(still ? nil : .easeOut(duration: 0.25), value: there)
        .accessibilityHidden(true)
    }
    private func label(u: CGFloat, scale: CGFloat) -> some View {
        VStack(spacing: 3 * u) {
            ForEach(lines.indices, id: \.self) { i in SloWords(lines[i]).slo((i == 0 ? 18 : 16.5) * u * scale, i == 0 ? .heavy : .semibold) }
        }
        .dynamicTypeSize(...DynamicTypeSize.xLarge)
        .multilineTextAlignment(.center)
        .fixedSize(horizontal: false, vertical: true)
        .padding(EdgeInsets(top: 13 * u * scale, leading: 16 * u, bottom: 15 * u * scale, trailing: 16 * u))
        .frame(width: 345 * u)
        .background { paper(4, u) }
    }
    private func paper(_ radius: CGFloat, _ u: CGFloat) -> some View {
        let shape = RoundedRectangle(cornerRadius: radius * u)
        return ZStack {
            shape.fill(Comic.ink).offset(y: 4 * u)
            shape.fill(.sloPaper(c)).strokeBorder(Comic.ink, lineWidth: 2.6 * u)
        }
    }

    /// What is drawn, for VoiceOver.
    private func spoken(_ l: HomeLayout) -> some View {
        VStack(spacing: 0) {
            Color.clear.accessibilityElement().accessibilityLabel(title).accessibilityAddTraits(.isHeader).accessibilityFocused($reading)
            ForEach(lines.indices, id: \.self) { i in
                Color.clear.accessibilityElement().accessibilityLabel(L10n.plain(lines[i]))
            }
        }
        .frame(width: l.size.width - 32, height: 230 * l.u)
        .offset(x: 16, y: max(20, l.top + 80 * l.u))
        .allowsHitTesting(false)
        .accessibilityHidden(!ready)
    }

    // MARK: very large text

    /// All in a straight sheet at the top; where it would cover her head it scrolls.
    private func sheet(_ l: HomeLayout) -> some View {
        let there = show.past(show.score.first), top = max(l.safeTop, 20) + 8
        return ViewThatFits(in: .vertical) {
            page(l)
            ScrollView { page(l) }.scrollBounceBehavior(.basedOnSize)
        }
        .frame(maxHeight: max(160, l.head - top - 8), alignment: .top)
        .offset(x: 16 * l.u, y: top)
        .opacity(there ? 1 : 0)
        .animation(still ? nil : .easeOut(duration: 0.3), value: there)
        .accessibilityHidden(!there)
    }
    private func page(_ l: HomeLayout) -> some View {
        // these sizes are already the large ones
        VStack(spacing: 7) {
            Text(title).font(.system(size: l.short ? 31 : 36, weight: .black, design: .rounded)).foregroundStyle(c.ink)
                .accessibilityAddTraits(.isHeader).accessibilityFocused($reading)
            ForEach(lines.indices, id: \.self) { SloWords(lines[$0]).font(.system(size: l.short ? 21 : 24, weight: .bold, design: .rounded)) }
        }
        .multilineTextAlignment(.center)
        .fixedSize(horizontal: false, vertical: true)
        .padding(EdgeInsets(top: 14, leading: 16, bottom: 16, trailing: 16))
        .frame(width: 361 * l.u)
        .background { paper(14, l.u) }
        .padding(.bottom, 5)
    }

    // MARK: words

    private var heading: PartyTitle {
        let small = if case .jolly(let j) = item { j.kind == .used } else { false }
        return PartyTitle(L10n.text(words), y: item.isGoal ? 166 : 150, size: small ? 58 : 74, halftone: contrast != .increased)
    }
    private var days: String? {
        guard case .goal(_, _, let streak) = item, streak > 0 else { return nil }
        return L10n.plain(Phrase("party.days", .number(streak), plural: streak))
    }

    /// The title, in two lines.
    private var words: String {
        switch item {
        case .goal: "party.goal"
        case .jolly(let j): j.kind == .used ? "jolly.used" : j.kind == .earned ? "jolly.earned" : "jolly.gift"
        }
    }
    private var title: String { L10n.text(words).replacingOccurrences(of: "\n", with: L10n.gap) }

    private var lines: [Phrase] {
        switch item {
        case .goal(let steps, let goal, let streak):
            return [Phrase("party.steps", .number(steps), .number(goal))] + (streak > 0 ? [Phrase("party.days", .number(streak), plural: streak)] : [])
        case .jolly(let j):
            let have = Phrase("jolly.have", .number(j.jolly))
            switch j.kind {
            case .earned: return [Phrase("jolly.earned.prize", .number(j.streak), plural: j.streak), Phrase("jolly.earned.saves"), have]
            case .used:
                return [SloVoice.jollyUsed(day: j.day, streak: j.streak, now: AppClock.now(), calendar: .current),
                        j.jolly > 0 ? Phrase("jolly.used.left", .number(j.jolly), plural: j.jolly) : Phrase("jolly.used.last")]
            case .gift: return [Phrase("jolly.gift.mine"), Phrase("jolly.gift.same"), have]
            }
        }
    }
}

/// Her word between the cloud and the title.
private struct FlyingWord: View, Animatable {
    let title: PartyTitle
    let down, u: CGFloat
    var q: CGFloat
    var animatableData: CGFloat { get { q } set { q = newValue } }
    var body: some View {
        ComicCanvas(area: CGRect(x: 0, y: -20, width: 393, height: 480), u: u) { [title, down, q] cg in
            if q >= 1 { title.draw(0, cg) } else { title.fly(L10n.text(SloVoice.flagShout), q, down: down, cg) }
        }
    }
}
