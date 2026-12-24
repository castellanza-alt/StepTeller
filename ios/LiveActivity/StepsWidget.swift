import HealthKit
import SwiftUI
import WidgetKit
import StepTellerCore

/// «Today's steps» widget with Slo on her road (T-039): small and medium on the Home Screen (in the light
/// of the app at that hour) and, on the lock screen, circular, rectangular and inline. A tap opens Home.
struct StepsWidget: Widget {
    var body: some WidgetConfiguration {
        StaticConfiguration(kind: "StepsWidget", provider: StepsTimelineProvider()) { entry in
            StepsWidgetEntryView(data: entry.data, date: entry.date)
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
    let date: Date
    @Environment(\.colorScheme) private var scheme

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
            road(medium: true)
        default:
            road(medium: false)
        }
    }

    private func road(medium: Bool) -> some View {
        let light = SharedStore.theme.light(now: date, phoneIsDark: scheme == .dark)
        return WidgetRoadView(data: data, medium: medium, light: light)
            .containerBackground(for: .widget) { WidgetWorld(plan: data.plan, medium: medium, light: light) }
    }
}

struct StepsEntry: TimelineEntry {
    let date: Date
    let data: WidgetSnapshot
}

struct StepsTimelineProvider: TimelineProvider {
    func placeholder(in context: Context) -> StepsEntry {
        StepsEntry(date: Date(), data: WidgetSnapshot(plan: Plan(goal: 10_000, steps: 3_465, speed: SpeedTrack.defaultSpeed),
                                                      streak: 14, jolly: 2, unit: Units.current))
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

    /// The same steps in the next light, and none after midnight, also if iOS does not call again.
    private func later(_ now: StepsEntry) -> [StepsEntry] {
        var data = now.data
        data.standing = nil                                          // of that moment only
        return SloLight.turns(SharedStore.theme.theme, after: now.date, calendar: .current).map { date in
            guard !Calendar.current.isDate(date, inSameDayAs: now.date), data.plan != nil else { return StepsEntry(date: date, data: data) }
            let plan = Plan(goal: SharedStore.goal, steps: 0, speed: SharedStore.speed, model: SharedStore.calibration.model)
            return StepsEntry(date: date, data: WidgetSnapshot(plan: plan, streak: data.streak, jolly: data.jolly, unit: data.unit))
        }
    }

    /// Steps from Health; with the phone locked Health does not answer and the last value saved by the app is used.
    private func entry() async -> StepsEntry {
        let now = Date()
        SloNote.retireRoasts()                                       // of 1.3, also before the app is opened
        var steps = await WidgetHealth.todaySteps(now: now), standing: Usual.Standing?
        if let s = steps {
            // only with a count of now: an older one, or the same later (`later`), would always seem behind
            standing = UsualFile.load()?.usual.standing(steps: s, at: now, calendar: .current)
            SharedStore.saveSteps(s, now: now)
            await WidgetReminder.update(freshSteps: s, now: now)     // tonight's notification follows the count
            await WidgetEvents.update(freshSteps: s, now: now)       // «goal reached» as soon as the count says so
        } else {
            // past midnight a locked phone (or a day without a step yet) says nothing: the road starts again from 0
            steps = SharedStore.cachedStepsToday(now: now) ?? (SharedStore.isNewDay(now: now) ? 0 : nil)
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
