import StepTellerCore
import SwiftUI

enum StepsMetric { case steps, distance }
enum BestTab: CaseIterable { case day, week, month, year, streak }

/// History (T-039 §6): the days along the road, streak and Jolly, the steps by period, the best ones.
struct HistoryView: View {
    let onBack: () -> Void
    @Environment(StepsStore.self) private var store
    @Environment(\.slo) private var c
    @Environment(\.dynamicTypeSize) private var type
    @Environment(\.accessibilityReduceMotion) private var still
    @State private var period = HistoryView.firstPeriod
    @State private var offset = 0
    @State private var bar: String?
    @State private var metric = StepsMetric.steps
    @State private var best = BestTab.day

    private static var firstPeriod: HistoryPeriod {
        #if DEBUG
        switch UserDefaults.standard.string(forKey: "stepteller.debugPeriod") {
        case "month": return .month
        case "year": return .year
        case "all": return .all
        default: break
        }
        #endif
        return .week
    }

    var body: some View {
        SloPage(title: L10n.text("history.title"), art: "storico", picture: 262, plate: 61, start: 384, onBack: onBack) { width in
            DaysRoad(width: width)
        } content: {
            streaks
            SectionTitle(L10n.text("history.steps"))
            stepsCard
            SectionTitle(L10n.text("history.best"))
            bestCard
        }
        .onChange(of: period) { _, _ in offset = 0; bar = nil }
        .onChange(of: offset) { _, _ in bar = nil }
        .onChange(of: metric) { _, _ in bar = nil }
    }

    // MARK: streak and Jolly

    @ViewBuilder private var streaks: some View {
        let s = store.history.streak, counted = store.knowsDays
        let ready = L10n.text(Phrase("st.jolly.vo", store.knowsStreak ? .number(s.jolly) : .text(Self.unknown)))
        let next: Phrase.Value = counted ? .number(s.daysToNextJolly) : .text(Self.unknown)
        let pair = type.isAccessibilitySize ? AnyLayout(VStackLayout(spacing: 12)) : AnyLayout(HStackLayout(spacing: 12))
        pair {
            number(L10n.text("history.streak"), store.knowsStreak ? s.streak : nil, red: true)
            number(L10n.text("history.longest"), counted ? s.longest : nil, red: false)
        }
        VStack(alignment: .leading, spacing: 11) {
            HStack(spacing: 13) {
                ComicCanvas(area: CGRect(x: -2, y: -2, width: 34, height: 46), u: 1) { $0.smallJolly(CGSize(width: 29, height: 41), star: 9, inset: 4) }
                    .offset(x: 2, y: 2)
                VStack(alignment: .leading, spacing: 1) {
                    SloWords(Phrase("history.nextJolly", next, plural: s.daysToNextJolly)).slo(18, .heavy)
                    Text(ready).slo(15, .semibold, relativeTo: .subheadline).foregroundStyle(c.muted)
                }
                Spacer(minLength: 0)
            }
            HStack(spacing: 3) {
                ForEach(0..<StreakEngine.jollyEvery, id: \.self) { i in
                    let shape = RoundedRectangle(cornerRadius: 4, style: .continuous)
                    shape.fill(i < s.counter ? Comic.red : c.empty).overlay(shape.strokeBorder(c.ink, lineWidth: 2)).frame(height: 15)
                }
            }
        }
        .padding(EdgeInsets(top: 13, leading: 15, bottom: 15, trailing: 15))
        .paperCard()
        .padding(.top, 14)
        .accessibilityElement(children: .ignore)
        .accessibilityLabel(L10n.plain(Phrase("history.nextJolly.vo", next, counted ? .number(s.counter) : .text(Self.unknown), .number(StreakEngine.jollyEvery), plural: s.daysToNextJolly)))
        .accessibilityValue(ready)
    }

    /// In place of a number still to be read, or that Health does not give: never a 0 that is not true.
    private static let unknown = "—"

    private func number(_ title: String, _ n: Int?, red: Bool) -> some View {
        VStack(alignment: .leading, spacing: 0) {
            Text(title).slo(15, .bold, relativeTo: .subheadline).foregroundStyle(c.muted).lineLimit(1).minimumScaleFactor(0.7)
            HStack(alignment: .firstTextBaseline, spacing: 5) {
                Text(n.map(LocalFormat.integer) ?? Self.unknown).anton(43).foregroundStyle(red ? c.redText : c.ink)
                Text(L10n.text(Phrase("unit.days", plural: n ?? 0))).slo(17, .bold).foregroundStyle(c.ink)
            }
            .lineLimit(1).minimumScaleFactor(0.5)
        }
        .frame(maxWidth: .infinity, alignment: .leading)
        .padding(EdgeInsets(top: 9, leading: 15, bottom: 8, trailing: 15))
        .paperCard()
        .accessibilityElement(children: .combine)
    }

    // MARK: my steps

    private var stepsCard: some View {
        let stats = store.history.stats
        return VStack(spacing: 0) {
            SloTabs(items: [(HistoryPeriod.week, L10n.text("st.tab.week")), (.month, L10n.text("st.tab.month")), (.year, L10n.text("st.tab.year")), (.all, L10n.text("st.tab.all"))], selection: $period)
            SloTabs(items: [(StepsMetric.steps, L10n.text("st.metric.steps")), (.distance, L10n.text(unit == .miles ? "set.units.mi" : "set.units.km"))], selection: $metric).padding(.top, 9 + 3)
            HStack {
                arrow(Sign.left, L10n.text("st.prev.vo"), on: offset < stats.maxOffset(period)) { offset += 1 }
                WholeText(LineRule.date(stats.title(period, offset: offset)), 18, .bold).foregroundStyle(c.ink)
                    .multilineTextAlignment(.center).frame(maxWidth: .infinity)
                arrow(Sign.right, L10n.text("st.next.vo"), on: offset > 0) { offset -= 1 }
            }
            .padding(.top, 3)
            total(stats)
            BarChart(bars: bars(stats), goal: metric == .steps ? Double(chartGoal(stats)) : nil,
                     goalLabel: LocalFormat.integer(chartGoal(stats)), thin: period == .month, selected: $bar)
                .id("\(period)\(offset)\(metric)").transition(.opacity)
                .padding(.top, 2)
            DashedLine()
            second(stats).padding(.top, 10).padding(.horizontal, 3)
        }
        .animation(still ? .easeInOut(duration: 0.2) : nil, value: "\(period)\(offset)\(metric)")
        .padding(EdgeInsets(top: 12, leading: 12, bottom: 14, trailing: 12))
        .paperCard()
    }

    private func arrow(_ sign: String, _ label: String, on: Bool, action: @escaping () -> Void) -> some View {
        Button { Haptic.light(); action() } label: {
            Sign(drawing: sign).ink().frame(width: 44, height: 44).contentShape(Rectangle())
        }
        .buttonStyle(.plain).disabled(!on).opacity(on ? 1 : 0.3).accessibilityLabel(label)
    }

    /// The days have been read: until then there is no total, not even 0.
    private func known(_ stats: HistoryStats) -> Bool { !stats.byDay.isEmpty }

    /// Week: the sum; month, year and all: the daily average.
    private func total(_ stats: HistoryStats) -> some View {
        let sum = stats.summary(period, offset: offset), avg = stats.dailyAverage(period, offset: offset)
        let week = period == .week
        let value = !known(stats) ? Self.unknown : metric == .steps ? LocalFormat.integer(week ? sum.steps : avg.steps) : distance(week ? sum.km : avg.km)
        return VStack(spacing: 0) {
            Text(value).anton(52).foregroundStyle(c.ink).lineLimit(1).minimumScaleFactor(0.4).fixedSize(horizontal: false, vertical: true)
                .contentTransition(still ? .opacity : .numericText())
            WholeText(week ? unitName : averageName, 16, .bold, relativeTo: .callout).foregroundStyle(c.muted).multilineTextAlignment(.center)
        }
        .accessibilityElement(children: .combine)
    }

    private func second(_ stats: HistoryStats) -> some View {
        let week = period == .week
        let avg = stats.dailyAverage(.week, offset: offset), sum = stats.summary(period, offset: offset)
        let value = !known(stats) ? amount(Self.unknown) : week ? amount(avg.steps, avg.km) : amount(sum.steps, sum.km)
        return ViewThatFits(in: .horizontal) {
            HStack { secondTitle(week); Spacer(); secondValue(value) }
            VStack(alignment: .leading) { secondTitle(week); secondValue(value) }.frame(maxWidth: .infinity, alignment: .leading)
        }
        .accessibilityElement(children: .combine)
    }
    private func secondTitle(_ week: Bool) -> some View {
        Text(L10n.text(week ? "history.daily" : "history.total")).slo(17, .bold).foregroundStyle(c.muted)
    }
    private func secondValue(_ v: String) -> some View { Text(v).slo(17, .bold).monospacedDigit().foregroundStyle(c.ink) }

    /// Under the large number, on a line of its own.
    private var unitName: String { L10n.text(metric == .steps ? "goal.unit" : unit == .miles ? "history.unit.mi" : "history.unit.km") }
    private var averageName: String { L10n.text(metric == .steps ? "history.average.steps" : unit == .miles ? "history.average.mi" : "history.average.km") }
    /// «8.120 passi», «5,3 km».
    private func amount(_ steps: Int, _ km: Double) -> String { amount(metric == .steps ? LocalFormat.integer(steps) : distance(km)) }
    private func amount(_ written: String) -> String {
        switch metric {
        case .steps: L10n.text(Phrase("history.value.steps", .text(written)))
        case .distance: unit == .miles ? L10n.text(Phrase("history.value.mi", .text(written))) : L10n.text(Phrase("history.value.km", .text(written)))
        }
    }

    /// Year and all: the daily average of each month or year, so the goal means the same everywhere.
    private func bars(_ stats: HistoryStats) -> [ChartBar] {
        var bars = stats.averageBars(period, offset: offset)
        let known = known(stats)
        if offset == 0 && period != .week { bars = bars.filter { !$0.isFuture } }
        return bars.enumerated().map { i, b in
            let target = b.goal > 0 ? b.goal : store.goal
            return ChartBar(id: "\(b.id)", label: period != .month || i == bars.count - 1 || (i % 5 == 0 && i < bars.count - 2) ? b.label : "",
                            // read aloud «M» would be both Tuesday and Wednesday
                            name: period == .week && bars.count == 7 ? Calendar.current.standaloneWeekdaySymbols[(i + 1) % 7] : b.label,
                            value: metric == .steps ? Double(b.steps) : unit.value(fromKm: b.km),
                            display: !known ? Self.unknown : metric == .steps ? LocalFormat.integer(b.steps) : amount(b.steps, b.km),
                            hit: target > 0 && b.steps >= target, current: b.isCurrent, future: b.isFuture)
        }
    }

    private func chartGoal(_ stats: HistoryStats) -> Int {
        guard period == .week || period == .month else { return store.goal }
        return stats.bars(period, offset: offset).last(where: { !$0.isFuture })?.goal ?? store.goal
    }

    // MARK: my best

    private var bestCard: some View {
        let b = bestValue
        return VStack(spacing: 0) {
            SloTabs(items: [(BestTab.day, L10n.text("st.best.tab.day")), (.week, L10n.text("st.best.tab.week")), (.month, L10n.text("st.best.tab.month")), (.year, L10n.text("st.best.tab.year")),
                            (.streak, L10n.text("st.best.tab.streak"))], selection: $best)
            HStack(spacing: 20) {
                ComicCanvas(area: CGRect(x: 0, y: 0, width: 54, height: 62), u: 1) { cg in cg.placed(-3, -6, scale: 1.45) { cg.dayPennant(8, 45, taken: b.known) } }
                VStack(spacing: 0) {
                    Text(b.value).anton(50).foregroundStyle(c.redText).lineLimit(1).minimumScaleFactor(0.4)
                        .fixedSize(horizontal: false, vertical: true)
                    Group {
                        if type.isAccessibilitySize, !b.when.isEmpty {
                            // on a line of its own, the date is not broken after its first number
                            WholeText(b.unit, 17, .bold)
                            WholeText(LineRule.date(b.when), 17, .bold)
                        } else {
                            WholeText(b.when.isEmpty ? b.unit : b.unit + L10n.dot + LineRule.date(b.when), 17, .bold)
                        }
                    }
                    .foregroundStyle(c.ink).multilineTextAlignment(.center)
                }
            }
            .padding(.top, 15)
            .frame(maxWidth: .infinity)
            .accessibilityElement(children: .ignore)
            .accessibilityLabel(L10n.plain(b.known ? Phrase("history.best.vo", .text(b.whole), .text(b.when)) : Phrase("history.best.none.vo", .text(b.whole))))
        }
        .padding(EdgeInsets(top: 12, leading: 12, bottom: 16, trailing: 12))
        .paperCard()
    }

    /// `whole`: the value with its unit, for VoiceOver.
    private var bestValue: (value: String, unit: String, whole: String, when: String, known: Bool) {
        let r = store.history.personalRecords, s = store.history.streak
        func entry(_ e: RecordEntry?) -> (String, String, String, String, Bool) {
            guard let e else { return (Self.unknown, unitName, amount(Self.unknown), "", false) }
            return (metric == .steps ? LocalFormat.integer(e.steps) : distance(e.km), unitName, amount(e.steps, e.km), e.label, true)
        }
        switch best {
        case .day: return entry(r.day)
        case .week: return entry(r.week)
        case .month: return entry(r.month)
        case .year: return entry(r.year)
        case .streak:
            let name = L10n.text(Phrase("st.best.streak", plural: s.longest))
            guard store.knowsDays else { return (Self.unknown, name, L10n.plain(Phrase("party.days", .text(Self.unknown), plural: 0)), "", false) }
            let when = s.longestStart.flatMap { a in s.longestEnd.map { store.history.stats.rangeLabel(from: a, to: $0) } } ?? ""
            return (LocalFormat.integer(s.longest), name,
                    L10n.plain(Phrase("party.days", .number(s.longest), plural: s.longest)), when, s.longest > 0)
        }
    }

    private var unit: DistanceUnit { store.unit }
    /// One decimal, none from 100 up.
    private func distance(_ km: Double) -> String {
        let v = unit.value(fromKm: km)
        return LocalFormat.number(v, decimals: v >= 100 ? 0 : 1)
    }
}

// MARK: - the days along the road

/// The road stops with a day 28 from the edge, never with one cut.
private struct DayByDay: ScrollTargetBehavior {
    let step: CGFloat, rest: CGFloat
    func updateTarget(_ target: inout ScrollTarget, context: TargetContext) {
        target.rect.origin.x = min(rest, max(0, (target.rect.minX / step).rounded() * step))
    }
}

/// From y 236 to 372 of the page: the meadow stays, the road and the days follow the finger.
private struct DaysRoad: View {
    let width: CGFloat
    @Environment(StepsStore.self) private var store
    @Environment(\.slo) private var c
    @Environment(\.accessibilityReduceMotion) private var still
    @State private var chosen: Date?
    @State private var scroll = Scroll()

    /// Where the road is under the finger: only the bubble reads it, the days are not drawn again at each frame.
    @Observable final class Scroll { var shift: CGFloat = 0 }

    private struct Day: Identifiable {
        let date: Date, x: CGFloat, steps: Int?, status: DayStatus?, today: Bool
        var id: Date { date }
        var known: Bool { today || steps != nil || status == .saved }
    }

    private static let top: CGFloat = 230, tall: CGFloat = 142, tile: CGFloat = 208
    private static let short: DateFormatter = {
        let d = DateFormatter()
        d.setLocalizedDateFormatFromTemplate("EEE")
        return d
    }()

    private func days() -> (DaysLayout, [Day]) {
        let cal = Calendar.current, today = cal.startOfDay(for: Date()), h = store.history
        let first = max(h.stats.byDay.keys.min() ?? today, cal.date(byAdding: .day, value: -60, to: today) ?? today)
        let l = DaysLayout(width: width, known: cal.dateComponents([.day], from: first, to: today).day ?? 0)
        return (l, (0...l.count).compactMap { i in
            guard let date = cal.date(byAdding: .day, value: i - l.count, to: today).map(cal.startOfDay) else { return nil }
            let isToday = i == l.count
            let steps = isToday ? (store.lacksData ? nil : store.steps) : h.stats.byDay[date]?.steps
            // days before the count of the streak: only the goal of then
            let status = h.streak.statuses[date] ?? steps.map { $0 >= h.goals.goal(on: date) ? .reached : .missed }
            return Day(date: date, x: l.x(i), steps: steps, status: status, today: isToday)
        })
    }

    var body: some View {
        let (l, days) = days()
        // the road is red since something is known
        let i = days.firstIndex(where: \.known) ?? l.count, red = i == 0 ? -20 : l.x(i) - l.step / 2
        ZStack(alignment: .topLeading) {
            ComicCanvas(area: CGRect(x: 0, y: Self.top, width: width, height: Self.tall), u: 1) { [light = c.light, width] in $0.pageMeadow(light, width: width) }
            ScrollView(.horizontal, showsIndicators: false) {
                ZStack(alignment: .topLeading) {
                    LazyHStack(spacing: 0) {
                        ForEach(0..<Int((l.length / Self.tile).rounded(.up)), id: \.self) { n in tile(n, l, from: red) }
                    }
                    .frame(width: l.length, height: Self.tall, alignment: .leading).clipped()
                    ForEach(days) { day in cell(day, l, days) }
                }
                .frame(width: l.length, height: Self.tall, alignment: .topLeading)
                .onGeometryChange(for: CGFloat.self) { $0.frame(in: .scrollView).minX } action: { scroll.shift = $0 }
            }
            .scrollTargetBehavior(DayByDay(step: l.step, rest: l.rest))
            .defaultScrollAnchor(.trailing)
            .id(l.count)            // the days known may come after the page: from today again
            .frame(width: width, height: Self.tall)
            .offset(y: Self.top)
            if let day = days.first(where: { $0.date == chosen }) ?? days.last, let line = words(day) {
                DayBubble(line: line, day: day.x, bottom: day.today ? 236 : 250, scroll: scroll, width: width)
                    .id(still ? day.date : nil).transition(.opacity)
            }
        }
        .frame(width: width, height: Self.top + Self.tall, alignment: .topLeading)
    }

    /// A piece of the road, as wide as one wave.
    private func tile(_ n: Int, _ l: DaysLayout, from red: CGFloat) -> some View {
        let x = CGFloat(n) * Self.tile
        return Canvas { [light = c.light] context, _ in
            context.withCGContext { cg in
                cg.translateBy(x: -x, y: -Self.top)
                cg.daysRoad(light, over: (x - 20)...(x + Self.tile + 20), red: red...max(red, l.length - 43), y: l.y)
            }
        }
        .frame(width: Self.tile, height: Self.tall).clipped()
        .allowsHitTesting(false).accessibilityHidden(true)
    }

    private func cell(_ day: Day, _ l: DaysLayout, _ days: [Day]) -> some View {
        let on = day.date == (chosen ?? days.last?.date), wide = max(48, l.step), y = l.y(day.x) - 4
        let name = day.today ? L10n.text("history.now") : Self.short.string(from: day.date).capitalized
        return Button { Haptic.light(); withAnimation(.easeOut(duration: 0.2)) { chosen = day.today ? nil : day.date } } label: {
            ZStack {
                Color.clear
                ComicCanvas(area: CGRect(x: -36, y: Self.top, width: 72, height: Self.tall), u: 1) { cg in
                    if day.today { cg.todayHead(y) }
                    else if !day.known { cg.ink(CGPath(ellipseIn: CGRect(x: -4.4, y: y - 0.4, width: 8.8, height: 8.8), transform: nil), Comic.white, 2) }
                    else if day.status == .saved { cg.placed(-13, y - 37, turn: 6) { cg.smallJolly(CGSize(width: 27, height: 38), star: 8.4, inset: 3.5) } }
                    else { cg.dayPennant(-6, y, taken: day.status == .reached) }
                }
                .offset(x: 36, y: -Self.top)
                if on {
                    ComicCanvas(area: CGRect(x: -36, y: Self.top, width: 72, height: Self.tall), u: 1) { cg in
                        let half = max(38, 15 + 8.6 * CGFloat(name.count)) / 2
                        cg.ink(.polygon([CGPoint(x: -half, y: 338), CGPoint(x: half + 1, y: 336.5), CGPoint(x: half - 2, y: 359), CGPoint(x: -half - 2, y: 360)]), Comic.redLow, 2.4)
                    }
                    .offset(x: 36, y: -Self.top).transition(.opacity)
                }
                Text(name).font(.system(size: 15, weight: on ? .heavy : .bold, design: .rounded))
                    .foregroundStyle(on || c.isNight ? Comic.white : c.ink).fixedSize()
                    .position(x: max(wide, 72) / 2, y: 349 - Self.top)          // the drawings are 72 wide
            }
            .frame(width: wide, height: 130, alignment: .top)
            .contentShape(Rectangle())
        }
        .buttonStyle(.plain)
        // gone before its flag is cut by the edge; not quite 0, or VoiceOver would lose the older days
        .visualEffect { view, geo in view.opacity(Double(min(1, max(0.02, (geo.frame(in: .scrollView).midX + 20) / 12)))) }
        .offset(x: day.x - wide / 2)
        .accessibilityLabel(words(day).map(L10n.plain) ?? name)
        .accessibilityAddTraits(on ? [.isSelected] : [])
    }

    /// Today as in the Home: she says it when she does not see the steps, and nothing before they are read.
    private func words(_ day: Day) -> Phrase? {
        if day.today, store.lacksData { return SloVoice.noData }
        if day.today, !store.knowsToday { return nil }
        return SloVoice.historyDay(.day(day.date, dated: Date().timeIntervalSince(day.date) >= 7 * 86_400), steps: day.steps,
                            goal: store.history.goals.goal(on: day.date), status: day.status, isToday: day.today)
    }

    private struct DayBubble: View {
        let line: Phrase
        let day, bottom: CGFloat, scroll: Scroll, width: CGFloat
        private static let wide: CGFloat = 259
        var body: some View {
            let x = day + scroll.shift, left = min(max(16, x - Self.wide / 2), width - 16 - Self.wide)
            Bubble(tail: min(max(14, x - left - 8), Self.wide - 46)) {
                SloWords(line).slo(18, .bold).lineLimit(4).minimumScaleFactor(0.7).fixedSize(horizontal: false, vertical: true)
                    .frame(maxWidth: .infinity, alignment: .leading)
            }
            .dynamicTypeSize(...DynamicTypeSize.xLarge)
            .frame(width: Self.wide)
            .frame(height: 170, alignment: .bottom)
            .offset(x: left, y: bottom - 170)
            .opacity(x > -10 && x < width + 10 ? 1 : 0)
            .allowsHitTesting(false)
            .accessibilityHidden(true)          // each day says it
        }
    }
}

// MARK: - chart

struct ChartBar: Identifiable {
    let id, label, name: String
    let value: Double
    let display: String
    let hit, current, future: Bool
}

private struct BarChart: View {
    let bars: [ChartBar]
    let goal: Double?
    let goalLabel: String
    let thin: Bool
    @Binding var selected: String?
    @Environment(\.slo) private var c
    @Environment(\.accessibilityReduceMotion) private var still
    /// The bars have come up.
    @State private var up = false
    private static let tall: CGFloat = 150, base: CGFloat = 174

    var body: some View {
        let top = max(bars.map(\.value).max() ?? 0, (goal ?? 0)) * 1.06
        GeometryReader { geo in
            let slot = geo.size.width / CGFloat(max(1, bars.count)), w = min(slot * 0.72, 46)
            ZStack(alignment: .topLeading) {
                ForEach(bars.indices, id: \.self) { i in
                    let b = bars[i], h = top > 0 && b.value > 0 && !b.future ? max(6, b.value / top * Self.tall) : 0
                    Button { Haptic.light(); withAnimation(still ? .easeInOut(duration: 0.2) : nil) { selected = selected == b.id ? nil : b.id } } label: {
                        VStack(spacing: 0) {
                            Bar(hit: b.hit, thin: thin).frame(width: w, height: up || still ? h : 0).opacity(h > 0 ? 1 : 0)
                                .frame(height: Self.base, alignment: .bottom)
                            Text(b.label).font(.system(size: 15, weight: .heavy, design: .rounded)).foregroundStyle(b.current ? c.ink : c.muted)
                                .fixedSize().frame(width: slot, height: 32)
                        }
                        .frame(width: slot).contentShape(Rectangle())
                    }
                    .buttonStyle(.plain).disabled(b.future)
                    .offset(x: slot * CGFloat(i))
                    .accessibilityLabel(L10n.plain(Phrase("st.chart.bar.vo", .text(b.name), .text(b.display))))
                    .accessibilityHidden(b.future)
                }
                if let goal, goal > 0, top > 0 {
                    let y = Self.base - goal / top * Self.tall
                    Path { $0.move(to: CGPoint(x: 2, y: y)); $0.addLine(to: CGPoint(x: geo.size.width, y: y)) }
                        .stroke(c.ink, style: StrokeStyle(lineWidth: 2.6, lineCap: .round, dash: [0.1, 6.5])).allowsHitTesting(false)
                        .accessibilityElement().accessibilityLabel(L10n.plain(Phrase("st.chart.goal.vo", .text(goalLabel))))
                    if selected == nil {
                        Text(goalLabel).font(.system(size: 14, weight: .heavy, design: .rounded)).foregroundStyle(c.ink).fixedSize()
                            .padding(.horizontal, 8).frame(minWidth: 58, minHeight: 24)
                            .background(RoundedRectangle(cornerRadius: 5).fill(Comic.white).stroke(c.ink, lineWidth: 2.2))
                            .frame(width: geo.size.width - 2, alignment: .trailing).offset(y: max(1, y - 32))
                            .allowsHitTesting(false).accessibilityHidden(true)
                    }
                }
                if let i = bars.firstIndex(where: { $0.id == selected }) {
                    let h = top > 0 ? bars[i].value / top * Self.tall : 0, text = bars[i].display, wide = ComicType.width(text, 17) + 22
                    let x = min(max(wide / 2 + 2, slot * (CGFloat(i) + 0.5)), geo.size.width - wide / 2 - 2)
                    ComicCanvas(area: CGRect(x: -wide / 2 - 4, y: -4, width: wide + 8, height: 36), u: 1) { cg in
                        cg.ink(.polygon([CGPoint(x: -wide / 2 + 2, y: 1), CGPoint(x: wide / 2, y: 0), CGPoint(x: wide / 2 - 3, y: 26), CGPoint(x: -wide / 2 - 1, y: 27)]), Comic.ink, 2)
                        cg.letters(text, 0, 20, 17, anchor: .middle)
                    }
                    .offset(x: x, y: max(2, Self.base - h - 33))
                    .transition(.opacity)
                }
            }
            .animation(.easeOut(duration: still ? 0.2 : 0.35), value: bars.map(\.value))
        }
        .frame(height: 206)
        .onAppear { withAnimation(still ? nil : .easeOut(duration: 0.35)) { up = true } }
    }

    /// Red with the dots when the goal is reached, or paper: the dotted line says the same without the colour.
    private struct Bar: View {
        let hit, thin: Bool
        @Environment(\.slo) private var c
        @Environment(\.colorSchemeContrast) private var contrast
        var body: some View {
            let shape = Rectangle()
            shape.fill(hit ? AnyShapeStyle(LinearGradient(colors: [Comic.buttonTop, Comic.buttonLow], startPoint: .top, endPoint: .bottom)) : AnyShapeStyle(c.isNight ? Comic.dayPage : Comic.white))
                .overlay(alignment: .bottom) {
                    if hit, !thin, contrast != .increased {
                        Canvas { context, size in
                            context.withCGContext { $0.dots(CGPath(rect: CGRect(origin: .zero, size: size), transform: nil), Comic.buttonDots, top: 0, height: 176, strength: 0.34) }
                        }
                        .frame(height: BarChart.base)
                    }
                }
                .clipped()
                .overlay(shape.stroke(c.ink, style: StrokeStyle(lineWidth: thin ? 1.5 : 2.6, lineJoin: .round)))
        }
    }
}
