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

/// Celebration (T-039 §8): over the Home's world, where Slo comes to the centre; here the card, the button, the confetti.
struct PartyView: View {
    let item: PartyItem
    let onClose: () -> Void
    @Environment(\.slo) private var c
    @Environment(\.accessibilityReduceMotion) private var still
    @State private var shown = false
    @State private var buttonHeight: CGFloat = 64
    @AccessibilityFocusState private var reading: Bool

    var body: some View {
        GeometryReader { geo in
            let short = geo.size.height < 660, u = geo.size.width / 393
            // from the edge of the screen; the safe area is already out
            let foot = (geo.safeAreaInsets.bottom > 0 ? 32 : 20) * u - geo.safeAreaInsets.bottom
            ZStack(alignment: .top) {
                if confetti > 0 { Confetti(count: confetti, still: still).ignoresSafeArea() }
                if shown {
                    ViewThatFits(in: .vertical) {
                        card(short)
                        ScrollView { card(short) }.scrollBounceBehavior(.basedOnSize)
                    }
                    .frame(maxHeight: max(160, geo.size.height - 33 - 24 - buttonHeight - foot), alignment: .top)
                    .padding(.horizontal, 20).padding(.top, 33)
                    .transition(still ? .opacity : .scale(scale: 0.9).combined(with: .opacity))
                }
                RedButton(item.isGoal ? "Evviva!" : "Grazie, Slo!", u: u) { onClose() }
                    .onGeometryChange(for: CGFloat.self) { $0.size.height } action: { buttonHeight = $0 }
                    .padding(.horizontal, 24 * u).padding(.bottom, foot)
                    .frame(maxHeight: .infinity, alignment: .bottom)
            }
            .frame(maxWidth: .infinity, maxHeight: .infinity)
        }
        .dynamicTypeSize(...DynamicTypeSize.accessibility1)
        .accessibilityElement(children: .contain)
        .accessibilityAddTraits(.isModal)
        .accessibilityAction(.escape) { onClose() }
        .onAppear {
            withAnimation(.spring(duration: 0.35, bounce: 0.3)) { shown = true }
            Task { try? await Task.sleep(for: .seconds(0.4)); reading = true }
        }
    }

    private var confetti: Int {
        switch item {
        case .goal: 60
        case .jolly(let j): j.kind == .used ? 0 : 34
        }
    }

    private func card(_ short: Bool) -> some View {
        VStack(spacing: 10) {
            if case .jolly(let j) = item {
                WorldObject(name: j.kind == .gift ? "regalo" : "jolly", height: short ? 56 : 76,
                            light: c.isNight && j.kind != .gift ? .day : nil)
            }
            Text(title).slo(32, .heavy, relativeTo: .largeTitle).foregroundStyle(c.ink)
                .accessibilityAddTraits(.isHeader).accessibilityFocused($reading)
            ForEach(lines.indices, id: \.self) { i in
                SloWords(lines[i]).slo(i == 0 ? 20 : 17, i == 0 ? .bold : .semibold)
            }
        }
        .multilineTextAlignment(.center)
        .fixedSize(horizontal: false, vertical: true)
        .frame(maxWidth: .infinity)
        .padding(EdgeInsets(top: 22, leading: 20, bottom: 24, trailing: 20))
        .paperCard(28)
        .padding(.bottom, 14)
    }

    private var title: String {
        switch item {
        case .goal: "Bandierina presa!"
        case .jolly(let j): j.kind == .used ? "Ci ha pensato un Jolly." : j.kind == .earned ? "Un Jolly per te!" : "Un regalo per te!"
        }
    }

    private var lines: [String] {
        func n(_ v: Int) -> String { LocalFormat.integer(v) }
        switch item {
        case .goal(let steps, let goal, let streak):
            return ["*\(n(steps))* passi su \(n(goal))"] + (streak > 0 ? ["*\(SloVoice.days(streak))* di fila"] : [])
        case .jolly(let j):
            switch j.kind {
            case .earned:
                return ["*\(SloVoice.days(j.streak))* di fila, e questo è il premio.", "Se salti un giorno, salva la serie.", have(j.jolly)]
            case .used:
                return [SloVoice.jollyUsed(day: j.day, streak: j.streak, now: AppClock.now(), calendar: .current),
                        j.jolly > 0 ? SloVoice.remain(j.jolly) + "." : "Erano finiti con questo: oggi si cammina insieme."]
            case .gift:
                return ["È Natale: questo Jolly te lo offro io.", "Vale come gli altri.", have(j.jolly)]
            }
        }
    }
    private func have(_ n: Int) -> String { "Ora ne hai *\(n)*." }
}
