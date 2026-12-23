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
        ScrollViewReader { proxy in
            SloPage(title: "La strada fatta", onBack: onBack) {
                DaysRoad().padding(.horizontal, -16).padding(.top, 10).padding(.bottom, 14)
                streaks
                SectionTitle("I tuoi passi").id("steps")
                stepsCard
                SectionTitle("Il tuo meglio").id("best")
                bestCard
            }
            .onAppear {
                #if DEBUG
                // screenshots: `-stepteller.debugScroll 0…1`
                let d = UserDefaults.standard
                if d.object(forKey: "stepteller.debugScroll") != nil {
                    let v = d.double(forKey: "stepteller.debugScroll")
                    if v > 0 { proxy.scrollTo(v > 0.8 ? "best" : "steps", anchor: .top) }
                }
                #endif
            }
        }
        .onChange(of: period) { _, _ in offset = 0; bar = nil }
        .onChange(of: offset) { _, _ in bar = nil }
        .onChange(of: metric) { _, _ in bar = nil }
    }

    // MARK: streak and Jolly

    @ViewBuilder private var streaks: some View {
        let s = store.history.streak
        let pair = type.isAccessibilitySize ? AnyLayout(VStackLayout(spacing: 12)) : AnyLayout(HStackLayout(spacing: 12))
        pair {
            number("Serie", s.streak, red: true)
            number("Serie più lunga", s.longest, red: false)
        }
        VStack(alignment: .leading, spacing: 12) {
            HStack(spacing: 12) {
                WorldObject(name: "jolly", height: 48, light: c.isNight ? .day : nil).frame(width: 44)
                VStack(alignment: .leading, spacing: 2) {
                    SloWords("Prossimo Jolly tra *\(s.daysToNextJolly)* \(s.daysToNextJolly == 1 ? "giorno" : "giorni")").slo(18, .heavy)
                    Text("Jolly pronti: \(s.jolly)").slo(15, .semibold, relativeTo: .subheadline).foregroundStyle(c.muted)
                }
                Spacer(minLength: 0)
            }
            HStack(spacing: 3) {
                ForEach(0..<StreakEngine.jollyEvery, id: \.self) { i in
                    let shape = RoundedRectangle(cornerRadius: 5, style: .continuous)
                    shape.fill(i < s.counter ? AnyShapeStyle(LinearGradient(colors: [SloPalette.barTop, SloPalette.barLow], startPoint: .top, endPoint: .bottom)) : AnyShapeStyle(c.empty))
                        .overlay(shape.strokeBorder(c.ink, lineWidth: 2)).frame(height: 14)
                }
            }
        }
        .padding(EdgeInsets(top: 14, leading: 16, bottom: 16, trailing: 16))
        .paperCard()
        .padding(.top, 12)
        .accessibilityElement(children: .ignore)
        .accessibilityLabel("Prossimo Jolly tra \(SloVoice.days(s.daysToNextJolly)): \(s.counter) su \(StreakEngine.jollyEvery). Jolly pronti: \(s.jolly)")
    }

    private func number(_ title: String, _ n: Int, red: Bool) -> some View {
        VStack(alignment: .leading, spacing: 0) {
            Text(title).slo(15, .bold, relativeTo: .subheadline).foregroundStyle(c.muted)
            HStack(alignment: .firstTextBaseline, spacing: 6) {
                Text(LocalFormat.integer(n)).slo(44, .heavy, relativeTo: .largeTitle).monospacedDigit().foregroundStyle(red ? c.redText : c.ink)
                Text(n == 1 ? "giorno" : "giorni").slo(17, .bold).foregroundStyle(c.ink)
            }
            .lineLimit(1).minimumScaleFactor(0.5)
        }
        .frame(maxWidth: .infinity, alignment: .leading)
        .padding(.horizontal, 16).padding(.vertical, 13)
        .paperCard()
        .accessibilityElement(children: .combine)
    }

    // MARK: my steps

    private var stepsCard: some View {
        let stats = store.history.stats
        return VStack(spacing: 8) {
            SloTabs(items: [(HistoryPeriod.week, "Settimana"), (.month, "Mese"), (.year, "Anno"), (.all, "Sempre")], selection: $period)
            SloTabs(items: [(StepsMetric.steps, "Passi"), (.distance, unit == .miles ? "Miglia" : "Chilometri")], selection: $metric)
            HStack {
                arrow("chevron.left", L10n.text("st.prev.vo"), on: offset < stats.maxOffset(period)) { offset += 1 }
                Text(stats.title(period, offset: offset)).slo(18, .bold).foregroundStyle(c.ink)
                    .multilineTextAlignment(.center).frame(maxWidth: .infinity)
                arrow("chevron.right", L10n.text("st.next.vo"), on: offset > 0) { offset -= 1 }
            }
            total(stats)
            BarChart(bars: bars(stats), goal: metric == .steps ? Double(chartGoal(stats)) : nil,
                     goalLabel: LocalFormat.integer(chartGoal(stats)), thin: period == .month || period == .year, selected: $bar)
                .padding(.top, 8)
            DashedLine().padding(.horizontal, -3).padding(.top, 4)
            second(stats).padding(.top, 2)
        }
        .padding(EdgeInsets(top: 14, leading: 14, bottom: 16, trailing: 14))
        .paperCard()
    }

    private func arrow(_ symbol: String, _ label: String, on: Bool, action: @escaping () -> Void) -> some View {
        Button { Haptic.light(); action() } label: {
            Image(systemName: symbol).font(.system(size: 18, weight: .bold)).foregroundStyle(c.ink).frame(width: 44, height: 44).contentShape(Rectangle())
        }
        .buttonStyle(.plain).disabled(!on).opacity(on ? 1 : 0.3).accessibilityLabel(label)
    }

    /// Week: the sum; month, year and all: the daily average.
    private func total(_ stats: HistoryStats) -> some View {
        let sum = stats.summary(period, offset: offset), avg = stats.dailyAverage(period, offset: offset)
        let week = period == .week
        let value = metric == .steps ? LocalFormat.integer(week ? sum.steps : avg.steps) : distance(week ? sum.km : avg.km)
        return VStack(spacing: 0) {
            Text(value).slo(52, .heavy, relativeTo: .largeTitle).monospacedDigit().foregroundStyle(c.ink).lineLimit(1).minimumScaleFactor(0.4)
                .contentTransition(.numericText())
            Text(unitName + (week ? "" : " al giorno, in media")).slo(16, .bold, relativeTo: .callout).foregroundStyle(c.muted)
        }
        .accessibilityElement(children: .combine)
    }

    private func second(_ stats: HistoryStats) -> some View {
        let week = period == .week
        let avg = stats.dailyAverage(.week, offset: offset), sum = stats.summary(period, offset: offset)
        let value = metric == .steps ? LocalFormat.integer(week ? avg.steps : sum.steps) : distance(week ? avg.km : sum.km)
        return ViewThatFits(in: .horizontal) {
            HStack { secondTitle(week); Spacer(); secondValue(value) }
            VStack(alignment: .leading) { secondTitle(week); secondValue(value) }.frame(maxWidth: .infinity, alignment: .leading)
        }
        .accessibilityElement(children: .combine)
    }
    private func secondTitle(_ week: Bool) -> some View {
        Text(week ? "Media al giorno" : "Totale nel periodo").slo(17, .semibold).foregroundStyle(c.muted)
    }
    private func secondValue(_ v: String) -> some View { Text("\(v) \(unitName)").slo(17, .bold).monospacedDigit().foregroundStyle(c.ink) }

    private var unitName: String { metric == .steps ? "passi" : unit == .miles ? "miglia" : "km" }

    /// Year and all: the daily average of each month or year, so the goal means the same everywhere.
    private func bars(_ stats: HistoryStats) -> [ChartBar] {
        var bars = stats.averageBars(period, offset: offset)
        if offset == 0 && period != .week { bars = bars.filter { !$0.isFuture } }
        return bars.enumerated().map { i, b in
            let target = b.goal > 0 ? b.goal : store.goal
            return ChartBar(id: "\(b.id)", label: period != .month || i == bars.count - 1 || (i % 5 == 0 && i < bars.count - 2) ? b.label : "",
                            // read aloud «M» would be both Tuesday and Wednesday
                            name: period == .week && bars.count == 7 ? Calendar.current.standaloneWeekdaySymbols[(i + 1) % 7] : b.label,
                            value: metric == .steps ? Double(b.steps) : unit.value(fromKm: b.km),
                            display: metric == .steps ? LocalFormat.integer(b.steps) : distance(b.km) + " " + unitName,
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
        return VStack(spacing: 16) {
            SloTabs(items: [(BestTab.day, "Giorno"), (.week, "Settim."), (.month, "Mese"), (.year, "Anno"), (.streak, "Serie")], selection: $best)
            HStack(spacing: 16) {
                WorldObject(name: "gagliardetto_rosso", height: 74)
                VStack(spacing: 0) {
                    Text(b.value).slo(52, .heavy, relativeTo: .largeTitle).monospacedDigit().foregroundStyle(c.redText).lineLimit(1).minimumScaleFactor(0.4)
                    (Text(b.unit).foregroundColor(c.ink) + Text(b.when.isEmpty ? "" : " · \(b.when)").foregroundColor(c.muted)).slo(17, .bold)
                        .multilineTextAlignment(.center)
                }
            }
            .frame(maxWidth: .infinity)
            .accessibilityElement(children: .ignore)
            .accessibilityLabel("Il tuo meglio: \(b.value) \(b.unit), \(b.when)")
        }
        .padding(EdgeInsets(top: 14, leading: 14, bottom: 20, trailing: 14))
        .paperCard()
    }

    private var bestValue: (value: String, unit: String, when: String) {
        let r = store.history.personalRecords, s = store.history.streak
        func entry(_ e: RecordEntry?) -> (String, String, String) {
            guard let e else { return ("—", unitName, "") }
            return (metric == .steps ? LocalFormat.integer(e.steps) : distance(e.km), unitName, e.label)
        }
        switch best {
        case .day: return entry(r.day)
        case .week: return entry(r.week)
        case .month: return entry(r.month)
        case .year: return entry(r.year)
        case .streak:
            let when = s.longestStart.flatMap { a in s.longestEnd.map { store.history.stats.rangeLabel(from: a, to: $0) } } ?? ""
            return (LocalFormat.integer(s.longest), s.longest == 1 ? "giorno di fila" : "giorni di fila", when)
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

private struct DaysRoad: View {
    @Environment(StepsStore.self) private var store
    @Environment(\.slo) private var c
    @State private var chosen: Date?
    @State private var scroll = Scroll()

    /// Where the road is under the finger: only the bubble reads it, the days are not drawn again at each frame.
    @Observable final class Scroll { var shift: CGFloat = 0 }

    private struct Day: Identifiable {
        let date: Date, x: CGFloat, steps: Int?, status: DayStatus?, today: Bool
        var id: Date { date }
    }

    private static let z: CGFloat = 0.8, feet: CGFloat = 214, step: CGFloat = 52
    private static let short = formatter("EEE"), full = formatter("EEEE"), dated = formatter("EEEE d MMMM")
    private static func formatter(_ f: String) -> DateFormatter {
        let d = DateFormatter()
        d.locale = Locale(identifier: "it_IT")
        d.dateFormat = f
        return d
    }

    private var days: [Day] {
        let cal = Calendar.current, today = cal.startOfDay(for: Date()), h = store.history
        let first = max(h.stats.byDay.keys.min() ?? today, cal.date(byAdding: .day, value: -60, to: today) ?? today)
        let count = max(6, cal.dateComponents([.day], from: first, to: today).day ?? 6)
        return (0...count).compactMap { i in
            guard let date = cal.date(byAdding: .day, value: i - count, to: today).map(cal.startOfDay) else { return nil }
            let isToday = i == count
            let steps = isToday ? (store.lacksData ? nil : store.steps) : h.stats.byDay[date]?.steps
            // days before the count of the streak: only the goal of then
            let status = h.streak.statuses[date] ?? steps.map { $0 >= h.goals.goal(on: date) ? .reached : .missed }
            return Day(date: date, x: 28 + CGFloat(i) * Self.step + (isToday ? 20 : 0), steps: steps, status: status, today: isToday)
        }
    }

    var body: some View {
        let days = days
        let end = (days.last?.x ?? 355) + 38
        GeometryReader { geo in
            ZStack(alignment: .topLeading) {
                c.meadow.frame(height: 33).offset(y: 248)
                ScrollViewReader { reader in
                ScrollView(.horizontal, showsIndicators: false) {
                    ZStack(alignment: .topLeading) {
                        LazyHStack(spacing: -0.5) {
                            ForEach(0..<Int(max(end, geo.size.width) / (224 * Self.z)) + 1, id: \.self) { _ in tile }
                        }
                        .frame(width: max(end, geo.size.width), height: 280, alignment: .leading).clipped()
                        ForEach(days) { day in cell(day) }
                        // the end of the road, for the first position
                        Color.clear.frame(width: 1, height: 1).padding(.leading, max(end, geo.size.width) - 1).id("today")
                    }
                    .frame(width: max(end, geo.size.width), height: 280, alignment: .topLeading)
                    .onGeometryChange(for: CGFloat.self) { $0.frame(in: .named("days")).minX } action: { scroll.shift = $0 }
                }
                .coordinateSpace(name: "days")
                .onAppear { reader.scrollTo("today", anchor: .trailing) }
                .onChange(of: days.count) { _, _ in reader.scrollTo("today", anchor: .trailing) }
                }
                if let day = days.first(where: { $0.date == chosen }) ?? days.last {
                    DayBubble(line: line(day), day: day.x, scroll: scroll, width: geo.size.width)
                }
            }
        }
        .frame(height: 280)
        .clipped()
    }

    @ViewBuilder private var tile: some View {
        if let l = WorldMap.shared?.layer("strada_giorni", c.light), let p = l.pezzi.first, let image = WorldArt.image(p.file) {
            Image(uiImage: image).resizable().frame(width: p.w * Self.z, height: l.h * Self.z)
                .offset(y: Self.feet + l.y * Self.z).frame(maxHeight: .infinity, alignment: .top).accessibilityHidden(true)
        }
    }

    @ViewBuilder private func cell(_ day: Day) -> some View {
        let on = day.date == (chosen ?? days.last?.date)
        Button { Haptic.light(); withAnimation(.easeOut(duration: 0.2)) { chosen = day.date } } label: {
            ZStack(alignment: .topLeading) {
                Color.clear
                if day.today {
                    SloStill(scale: 0.5).offset(x: 26 - 70, y: Self.feet - 128)
                } else if day.steps != nil || day.status == .saved {
                    switch day.status {
                    case .reached?: ScenePiece(name: "gagliardetto_rosso", x: 14, feet: Self.feet - 4, z: Self.z)
                    case .saved?: ScenePiece(name: "sasso", x: 25, feet: Self.feet - 2, z: Self.z)
                    default: ScenePiece(name: "gagliardetto_bianco", x: 14, feet: Self.feet - 4, z: Self.z)
                    }
                }
                if on, !day.today {
                    RoundedRectangle(cornerRadius: 27).stroke(c.isNight ? c.selection : c.redText, style: StrokeStyle(lineWidth: 3, dash: [6, 5]))
                        .frame(width: 54, height: 84).offset(x: -1, y: 130)
                }
                Text(day.today ? "Oggi" : Self.short.string(from: day.date).capitalized)
                    .font(.system(size: 15, weight: on || day.today ? .heavy : .semibold, design: .rounded)).foregroundStyle(c.ink)
                    .frame(width: 52).offset(y: 250)
            }
            .frame(width: 52, height: 280, alignment: .topLeading)
            .contentShape(Rectangle().inset(by: 0).offset(y: 130).size(width: 52, height: 150))
        }
        .buttonStyle(.plain)
        .offset(x: day.x - 26)
        .accessibilityLabel(line(day).plain)
        .accessibilityAddTraits(on ? [.isSelected] : [])
    }

    private func line(_ day: Day) -> SloLine {
        let near = Date().timeIntervalSince(day.date) < 7 * 86_400
        let name = (near ? Self.full : Self.dated).string(from: day.date)
        return SloVoice.historyDay(name: name.prefix(1).uppercased() + name.dropFirst(), steps: day.steps,
                                   goal: store.history.goals.goal(on: day.date), status: day.status, isToday: day.today)
    }

    private struct DayBubble: View {
        let line: SloLine, day: CGFloat, scroll: Scroll, width: CGFloat
        @State private var bubbleWidth: CGFloat = 0
        var body: some View {
            let x = day + scroll.shift
            let left = min(max(16, x - bubbleWidth / 2), max(16, width - 16 - bubbleWidth))
            Bubble(tail: min(max(14, x - left - 8), max(14, bubbleWidth - 46))) {
                SloWords(line).slo(18, .bold).lineLimit(3).minimumScaleFactor(0.7).fixedSize(horizontal: false, vertical: true)
            }
            .dynamicTypeSize(...DynamicTypeSize.xLarge)
            .onGeometryChange(for: CGFloat.self) { $0.size.width } action: { bubbleWidth = $0 }
            .frame(maxWidth: width - 32, alignment: .leading)
            .frame(height: 104, alignment: .bottomLeading)
            .offset(x: left)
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
    private let tall: CGFloat = 150

    var body: some View {
        let top = max(bars.map(\.value).max() ?? 0, (goal ?? 0)) * 1.06
        GeometryReader { geo in
            let slot = geo.size.width / CGFloat(max(1, bars.count))
            let w = min(slot * 0.69, 46)
            ZStack(alignment: .topLeading) {
                ForEach(bars.indices, id: \.self) { i in
                    let b = bars[i], h = top > 0 ? max(b.future || b.value == 0 ? 0 : 6, b.value / top * tall) : 0
                    let shape = RoundedRectangle(cornerRadius: min(thin ? 4 : 9, w / 2, h / 2), style: .continuous)
                    Button { Haptic.light(); selected = selected == b.id ? nil : b.id } label: {
                        VStack(spacing: 0) {
                            Spacer(minLength: 0)
                            shape.fill(LinearGradient(colors: b.hit ? [SloPalette.barTop, SloPalette.glossLow] : [c.paperLight, c.empty], startPoint: .leading, endPoint: .trailing))
                                .overlay(shape.strokeBorder(c.ink, lineWidth: thin ? 1.5 : 2.5)).frame(width: w, height: h)
                            Text(b.label).font(.system(size: 15, weight: .bold, design: .rounded)).foregroundStyle(b.current ? c.ink : c.muted)
                                .fixedSize().frame(width: slot, height: 30)
                        }
                        .frame(width: slot, height: tall + 46).contentShape(Rectangle())
                    }
                    .buttonStyle(.plain).disabled(b.future)
                    .offset(x: slot * CGFloat(i))
                    .accessibilityLabel(L10n.format("st.chart.bar.vo", b.name, b.display))
                    .accessibilityHidden(b.future)
                }
                if let goal, goal > 0, top > 0 {
                    let y = 16 + tall - goal / top * tall
                    Path { $0.move(to: CGPoint(x: 0, y: y)); $0.addLine(to: CGPoint(x: geo.size.width, y: y)) }
                        .stroke(c.ink, style: StrokeStyle(lineWidth: 2.2, lineCap: .round, dash: [0.1, 6])).allowsHitTesting(false)
                        .accessibilityElement().accessibilityLabel(L10n.format("st.chart.goal.vo", goalLabel))
                    if selected == nil { capsule(goalLabel).position(x: geo.size.width - 34, y: max(12, y - 18)) }
                }
                if let i = bars.firstIndex(where: { $0.id == selected }) {
                    let h = top > 0 ? bars[i].value / top * tall : 0
                    capsule(bars[i].display).position(x: min(max(40, slot * (CGFloat(i) + 0.5)), geo.size.width - 40), y: max(12, 16 + tall - h - 16))
                }
            }
            .animation(still ? nil : .spring(duration: 0.4, bounce: 0.2), value: bars.map(\.value))
        }
        .frame(height: 196)
    }

    private func capsule(_ text: String) -> some View {
        Text(text).font(.system(size: 14, weight: .bold, design: .rounded)).monospacedDigit().foregroundStyle(c.ink).fixedSize()
            .padding(.horizontal, 9).frame(height: 24)
            .background(Capsule().fill(c.paper).overlay(Capsule().strokeBorder(c.ink, lineWidth: 2)))
            .allowsHitTesting(false).accessibilityHidden(true)
    }
}
