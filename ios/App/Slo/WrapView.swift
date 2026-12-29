import StepTellerCore
import SwiftUI

/// «Il tuo 2026» (T-086): the year just walked in five panels, one after the other with a tap. Everything is counted when it opens, from the days of
/// Health already read for the History, and nothing is kept.
struct WrapView: View {
    let recap: YearRecap
    let unit: DistanceUnit
    var startAt = 0
    let onClose: () -> Void

    @Environment(\.accessibilityReduceMotion) private var still
    @State private var at = 0
    /// While the total counts: when it began and when it ends.
    @State private var counted: ClosedRange<Date>?
    @State private var last = Date.distantPast
    @AccessibilityFocusState private var heard: Bool

    private var kinds: [YearRecap.Panel] { recap.panels }
    /// Seconds in which the total counts up.
    private static let count = 1.4

    var body: some View {
        GeometryReader { geo in
            let size = CGSize(width: geo.size.width, height: geo.size.height + geo.safeAreaInsets.top + geo.safeAreaInsets.bottom)
            let i = min(at, kinds.count - 1), panel = Self.panel(kinds[i], recap, unit)
            ZStack(alignment: .topLeading) {
                WrapPanelView(panel: panel, at: i, count: kinds.count, size: size, safeTop: geo.safeAreaInsets.top, counted: counted)
                    .accessibilityHidden(true)
                    .id(i)
                    .transition(still ? .opacity : .asymmetric(insertion: .move(edge: .trailing), removal: .move(edge: .leading)))
                Color.clear.contentShape(Rectangle())
                    .onTapGesture { next() }
                    .accessibilityElement()
                    .accessibilityLabel(panel.spoken)
                    .accessibilityAddTraits(i < kinds.count - 1 ? .isButton : [])
                    .accessibilityHint(i < kinds.count - 1 ? L10n.text("first.next") : "")
                    // the last one is closed with its button
                    .accessibilityAction { if i < kinds.count - 1 { next() } }
                    .accessibilityFocused($heard)
                closeButton(WrapLayout(panel.kind, size: size, safeTop: geo.safeAreaInsets.top))
            }
            .frame(width: size.width, height: size.height)
            .ignoresSafeArea()
        }
        .dynamicTypeSize(...DynamicTypeSize.xLarge)
        .accessibilityAction(.escape, onClose)
        .task(id: at) {
            let after = at + 1
            if kinds.indices.contains(after) {
                let file = kinds[after].file
                Task.detached(priority: .userInitiated) { _ = WorldArt.image(file, in: WrapPanel.folder) }
            }
            guard counted != nil else { return }
            // then nothing is drawn again
            try? await Task.sleep(for: .seconds(Self.count + 0.1))
            if !Task.isCancelled { counted = nil }
        }
        .onAppear { at = min(max(0, startAt), kinds.count - 1); heard = true; begin() }
    }

    private func closeButton(_ l: WrapLayout) -> some View {
        Button { Haptic.light(); onClose() } label: { Color.clear.frame(width: 54 * l.u, height: 54 * l.u).contentShape(Rectangle()) }
            .buttonStyle(.plain)
            .accessibilityLabel(L10n.text("page.back.vo"))
            .offset(x: 325 * l.u, y: (l.close - 27) * l.u)
    }

    private func next() {
        // a second tap at once is the first one, repeated
        guard Date().timeIntervalSince(last) > 0.35 else { return }
        last = Date()
        Haptic.light()
        guard at < kinds.count - 1 else { onClose(); return }
        withAnimation(still ? .easeInOut(duration: 0.25) : .spring(duration: 0.4, bounce: 0)) { at += 1 }
        begin()
        // the new panel is read from the start
        UIAccessibility.post(notification: .screenChanged, argument: nil)
    }
    private func begin() {
        let counts = kinds[at] == .total && !still && !UIAccessibility.isVoiceOverRunning
        counted = counts ? Date()...Date().addingTimeInterval(Self.count) : nil
    }

    // MARK: words

    static func panel(_ kind: YearRecap.Panel, _ recap: YearRecap, _ unit: DistanceUnit) -> WrapPanel {
        let locale = Locale.current
        var calendar = Calendar(identifier: .gregorian)
        calendar.locale = locale
        calendar.timeZone = .current
        func month(_ date: Date) -> Int { calendar.component(.month, from: date) - 1 }
        // as in the History: one decimal, none from 100 up
        let distance = recap.km.map { km in
            let v = unit.value(fromKm: km), written = LocalFormat.number(v, decimals: v >= 100 ? 0 : 1)
            return unit == .miles ? L10n.text(Phrase("history.value.mi", .text(written))) : L10n.text(Phrase("history.value.km", .text(written)))
        }
        var day = Date.FormatStyle(locale: locale, calendar: calendar, timeZone: calendar.timeZone)
        day = day.day().month(.wide)
        let words = recap.words(kind, distance: distance, monthName: recap.month.map { calendar.standaloneMonthSymbols[month($0.date)] } ?? "",
                                dayName: recap.day.date.formatted(day))
        var p = WrapPanel(kind: kind)
        func count(_ steps: Int) { p.steps = steps; p.number = LocalFormat.integer(steps); p.word = L10n.text(HomeTexts.word(steps)).uppercased(with: locale) }
        p.text = words.text.map(L10n.text) ?? ""
        p.said = [words.slo].compactMap { $0 }.map(L10n.text)
        switch kind {
        case .cover:
            // the year on a line of its own
            p.text = L10n.text(Phrase("wrap.title", .text("\n\(recap.year)"))).trimmingCharacters(in: .whitespacesAndNewlines)
        case .total: count(recap.steps)
        case .month:
            count(recap.month?.steps ?? 0)
            p.months = recap.months
            p.best = recap.month.map { month($0.date) }
            p.letters = calendar.veryShortStandaloneMonthSymbols
        case .day:
            count(recap.day.steps)
            p.leaf = (calendar.shortStandaloneMonthSymbols[month(recap.day.date)].replacingOccurrences(of: ".", with: ""), String(calendar.component(.day, from: recap.day.date)))
        case .goal:
            // no day with the goal: only the new year
            p.number = recap.goalDays > 0 ? LocalFormat.integer(recap.goalDays) : String(recap.year + 1)
            p.said.append(L10n.text(recap.end))
        }
        return p
    }
}

extension WrapPanel {
    /// The whole panel for VoiceOver.
    var spoken: String {
        let head = kind == .cover ? text.replacingOccurrences(of: "\n", with: " ") : kind == .goal ? text : number + " " + word.lowercased() + ". " + text
        // a pause where the paper has no full stop
        return ([head] + said).filter { !$0.isEmpty }.map { $0.last?.isPunctuation == true ? $0 : $0 + "." }.joined(separator: " ")
    }
}
