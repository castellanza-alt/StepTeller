import HealthKit
import SwiftUI
import WidgetKit
import StepTellerCore

/// «Today's steps» widget with Slo (T-057): small and medium on the Home Screen and, on the lock screen, circular, rectangular and inline. A tap opens Home.
struct StepsWidget: Widget {
    var body: some WidgetConfiguration {
        StaticConfiguration(kind: "StepsWidget", provider: StepsTimelineProvider()) { entry in
            StepsWidgetEntryView(data: entry.data)
                .widgetURL(URL(string: "stepteller://oggi"))
        }
        .configurationDisplayName(L10n.text("w.gallery.name"))
        .description(L10n.text("w.gallery.desc"))
        .supportedFamilies([.systemSmall, .systemMedium, .accessoryCircular, .accessoryRectangular, .accessoryInline])
        .contentMarginsDisabled()
    }
}

/// Picks the drawing for the widget family.
struct StepsWidgetEntryView: View {
    @Environment(\.widgetFamily) private var family
    let data: WidgetSnapshot

    var body: some View {
        switch family {
        case .accessoryCircular:
            LockCircular(plan: data.plan).containerBackground(for: .widget) { Color.clear }
        case .accessoryRectangular:
            LockRectangular(data: data).containerBackground(for: .widget) { Color.clear }
        case .accessoryInline:
            Label(data.plan.map { L10n.text(Phrase("w.inline", .number($0.steps))) }
                  ?? L10n.text("w.inline.none"), systemImage: "flag.fill")
                .containerBackground(for: .widget) { Color.clear }
        case .systemMedium:
            home(medium: true)
        default:
            home(medium: false)
        }
    }

    private func home(medium: Bool) -> some View {
        WidgetHomeView(data: data, medium: medium).containerBackground(for: .widget) { WidgetSky() }
    }
}

struct StepsEntry: TimelineEntry {
    let date: Date
    let data: WidgetSnapshot
}

struct StepsTimelineProvider: TimelineProvider {
    func placeholder(in context: Context) -> StepsEntry {
        StepsEntry(date: Date(), data: WidgetSnapshot(plan: Plan(goal: 10_000, steps: 3_465, speed: SpeedTrack.defaultSpeed),
                                                      streak: 14, jolly: 2, unit: Units.current, standing: .ahead(600)))
    }

    func getSnapshot(in context: Context, completion: @escaping (StepsEntry) -> Void) {
        if context.isPreview { completion(placeholder(in: context)); return }
        Task { completion(await entry()) }
    }

    func getTimeline(in context: Context, completion: @escaping (Timeline<StepsEntry>) -> Void) {
        Task {
            let e = await entry()
            // iOS decides when to really refresh (about every 15–60 minutes): this is only a hint.
            completion(Timeline(entries: [e] + later(e), policy: .after(WidgetReminder.nextRefresh(now: Date()))))
        }
    }

    /// What changes also if iOS does not call again: the comparison with the usual grows old, and after midnight there are no steps.
    private func later(_ now: StepsEntry) -> [StepsEntry] {
        guard now.data.plan != nil else { return [] }
        let calendar = Calendar.current, midnight = calendar.startOfDay(for: calendar.date(byAdding: .day, value: 1, to: now.date) ?? now.date.addingTimeInterval(86_400))
        var out: [StepsEntry] = []
        if now.data.standing != nil {
            var data = now.data
            data.standing = nil
            let old = (SharedStore.stepsSavedAt ?? now.date).addingTimeInterval(Self.comparisonLasts)
            if old > now.date, old < midnight { out.append(StepsEntry(date: old, data: data)) }
        }
        let plan = Plan(goal: SharedStore.goal, steps: 0, speed: SharedStore.speed, model: SharedStore.calibration.model)
        return out + [StepsEntry(date: midnight, data: WidgetSnapshot(plan: plan, streak: now.data.streak, jolly: now.data.jolly, unit: now.data.unit))]
    }

    /// How long a comparison is still said after its count: the steps shown are of that moment too.
    private static let comparisonLasts: TimeInterval = 2 * 3600

    /// Steps from Health; with the phone locked Health does not answer and the last value saved by the app is used.
    private func entry() async -> StepsEntry {
        let now = Date()
        SloNote.retireRoasts()                                       // of 1.3, also before the app is opened
        var steps = await WidgetHealth.todaySteps(now: now), standing: Usual.Standing?
        if let s = steps {
            standing = UsualFile.load()?.usual.standing(steps: s, at: now, calendar: .current)
            SharedStore.saveSteps(s, now: now)
            await WidgetReminder.update(freshSteps: s, now: now)     // tonight's notification follows the count
            await WidgetEvents.update(freshSteps: s, now: now)       // «goal reached» as soon as the count says so
        } else {
            // past midnight a locked phone (or a day without a step yet) says nothing: the road starts again from 0
            steps = SharedStore.cachedStepsToday(now: now) ?? (SharedStore.isNewDay(now: now) ? 0 : nil)
            // the last count is compared with its own time, not with now: it would always seem behind
            if let s = SharedStore.cachedStepsToday(now: now), let at = SharedStore.stepsSavedAt, at <= now, now.timeIntervalSince(at) < Self.comparisonLasts {
                standing = UsualFile.load()?.usual.standing(steps: s, at: at, calendar: .current)
            }
        }
        let plan = steps.map {
            // same speed as the Home slider and the same calibrated cadence model as the app
            Plan(goal: SharedStore.goal, steps: $0, speed: SharedStore.speed, model: SharedStore.calibration.model)
        }
        return StepsEntry(date: now, data: WidgetSnapshot(plan: plan, streak: SharedStore.streak, jolly: SharedStore.jolly,
                                                          unit: Units.current, standing: standing))
    }
}

/// Today's steps (read only, same statistical sum as the app).
enum WidgetHealth {
    static func todaySteps(now: Date, calendar: Calendar = .current) async -> Int? {
        #if DEBUG
        // Simulator checks of the reminder refresh (no Health data there): `defaults write <app group> debugWidgetSteps -int N`.
        if let fake = SharedStore.defaults.object(forKey: "debugWidgetSteps") as? Int { return fake }
        #endif
        guard HKHealthStore.isHealthDataAvailable() else { return nil }
        return await HealthKitQueries.stepSum(HKHealthStore(), type: HKQuantityType(.stepCount),
                                              from: calendar.startOfDay(for: now), to: now)
    }
}
