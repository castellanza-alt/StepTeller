import Foundation
import HealthKit
import StepTellerCore

/// Daily history (steps and distance) from Health: one `HKStatisticsCollectionQuery` per type,
/// statistical sum (iPhone and Watch deduplicated). Read only.
extension HealthKitStepsProvider: HistoryProvider {
    func dailyRecords(until now: Date) async -> [DayRecord] {
        guard isAvailable, let first = await firstStepDate() else { return [] }
        let calendar = Calendar.current
        let start = calendar.startOfDay(for: first)
        async let steps = dailyTotals(stepType, unit: .count(), from: start, to: now)
        async let km = dailyTotals(distanceType, unit: .meterUnit(with: .kilo), from: start, to: now)
        let (s, k) = await (steps, km)
        return s.keys.sorted().map { day in
            DayRecord(day: day, steps: Int((s[day] ?? 0).rounded()), km: k[day] ?? 0)
        }
    }

    func hourlySteps(from start: Date, to end: Date) async -> [Date: Double]? {
        guard isAvailable else { return nil }
        return await totals(stepType, unit: .count(), from: start, to: end, every: DateComponents(hour: 1))
    }

    private func firstStepDate() async -> Date? {
        await withCheckedContinuation { continuation in
            let query = HKSampleQuery(sampleType: stepType, predicate: nil, limit: 1,
                                      sortDescriptors: [NSSortDescriptor(key: HKSampleSortIdentifierStartDate, ascending: true)]) { _, samples, _ in
                continuation.resume(returning: samples?.first?.startDate)
            }
            store.execute(query)
        }
    }

    private func dailyTotals(_ type: HKQuantityType, unit: HKUnit, from start: Date, to end: Date) async -> [Date: Double] {
        let calendar = Calendar.current, days = await totals(type, unit: unit, from: start, to: end, every: DateComponents(day: 1)) ?? [:]
        return Dictionary(days.map { (calendar.startOfDay(for: $0.key), $0.value) }, uniquingKeysWith: { $1 })
    }

    /// By the start of each interval, only those with data; nil: no answer (phone locked).
    private func totals(_ type: HKQuantityType, unit: HKUnit, from start: Date, to end: Date, every interval: DateComponents) async -> [Date: Double]? {
        await withCheckedContinuation { continuation in
            // strictStartDate: a sample counts where it starts, so the totals never overlap
            let predicate = HKQuery.predicateForSamples(withStart: start, end: end, options: .strictStartDate)
            let query = HKStatisticsCollectionQuery(quantityType: type, quantitySamplePredicate: predicate,
                                                    options: .cumulativeSum, anchorDate: start,
                                                    intervalComponents: interval)
            query.initialResultsHandler = { _, results, _ in
                guard let results else { continuation.resume(returning: nil); return }
                var out: [Date: Double] = [:]
                results.enumerateStatistics(from: start, to: end) { statistics, _ in
                    if let value = statistics.sumQuantity()?.doubleValue(for: unit) {
                        out[statistics.startDate] = value
                    }
                }
                continuation.resume(returning: out)
            }
            store.execute(query)
        }
    }
}
