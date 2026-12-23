#if DEBUG
import UIKit

/// Numbers of the trial: frames, memory, opening. `-stepteller.debugMondoGiro <name>` starts the tour of `RoadWorld` and writes
/// `Documents/giro-<name>.json`; without `debugMondo` it measures today's road. It sees the main thread only: not the GPU, the
/// render server nor Rive's thread. The frames really shown are to be measured on an iPhone, with Instruments.
@MainActor
final class RoadMeter: NSObject {
    static let name = UserDefaults.standard.string(forKey: "stepteller.debugMondoGiro")
    static let shared = RoadMeter()

    private var link: CADisplayLink?
    private var phase = "", last: CFTimeInterval = 0
    private var gaps: [Double] = [], work: [Double] = [], holes = 0, peak = 0.0, tilesMax = 0, heldMax = 0.0
    private var rows: [[String: Any]] = []
    private var opening: [String: Any] = [:]
    var state: () -> (holes: Int, tiles: Int, held: Double) = { (0, 0, 0) }

    /// Seconds since the process was born.
    static var age: Double {
        var info = kinfo_proc(), size = MemoryLayout<kinfo_proc>.stride
        var query = [CTL_KERN, KERN_PROC, KERN_PROC_PID, getpid()]
        guard sysctl(&query, 4, &info, &size, nil, 0) == 0 else { return 0 }
        let born = info.kp_proc.p_starttime
        return Date().timeIntervalSince1970 - Double(born.tv_sec) - Double(born.tv_usec) / 1e6
    }
    /// What iOS counts against the app, in MB.
    static var memory: Double {
        var info = task_vm_info_data_t(), count = mach_msg_type_number_t(MemoryLayout<task_vm_info_data_t>.size / MemoryLayout<natural_t>.size)
        let ok = withUnsafeMutablePointer(to: &info) { $0.withMemoryRebound(to: integer_t.self, capacity: Int(count)) { task_info(mach_task_self_, task_flavor_t(TASK_VM_INFO), $0, &count) } }
        return ok == KERN_SUCCESS ? Double(info.phys_footprint) / 1_048_576 : 0
    }

    func note(_ key: String) {
        guard let name = Self.name, opening[key] == nil else { return }
        opening[key] = (Self.age * 1000).rounded()
        // on its own too: the opening is tried many times, without waiting for the tour
        try? JSONSerialization.data(withJSONObject: opening).write(to: URL.documentsDirectory.appending(path: "apertura-\(name).json"))
    }

    func begin(_ name: String) {
        end()
        phase = name; last = CACurrentMediaTime(); gaps = []; work = []; holes = 0; peak = Self.memory; tilesMax = 0; heldMax = 0
        link = CADisplayLink(target: self, selector: #selector(tick))
        link?.preferredFrameRateRange = CAFrameRateRange(minimum: 60, maximum: 60, preferred: 60)
        link?.add(to: .main, forMode: .common)
    }
    /// Main thread time of one move of the road, in ms.
    func moved(_ seconds: Double) { if link != nil { work.append(seconds * 1000) } }

    func end() {
        guard link != nil else { return }
        link?.invalidate(); link = nil
        gaps.append((CACurrentMediaTime() - last) * 1000)
        let sorted = gaps.sorted(), total = gaps.reduce(0, +)
        func r(_ x: Double) -> Double { (x * 100).rounded() / 100 }
        rows.append(["fase": phase, "secondi": r(total / 1000), "fps": r(Double(gaps.count) / max(0.001, total / 1000)),
                     "saltati": gaps.reduce(0) { $0 + max(0, Int(($1 / 16.667).rounded()) - 1) }, "peggiore_ms": r(sorted.last ?? 0),
                     "p99_ms": r(sorted.isEmpty ? 0 : sorted[Int(Double(sorted.count - 1) * 0.99)]),
                     "sposta_media_ms": r(work.reduce(0, +) / Double(max(1, work.count))), "sposta_max_ms": r(work.max() ?? 0),
                     "fotogrammi_con_buchi": holes, "pezzi_max": tilesMax, "immagini_max_MB": r(heldMax), "memoria_max_MB": r(peak)])
    }

    func write(times: [Double]) {
        end()
        guard let name = Self.name else { return }
        let sorted = times.sorted()
        let all: [String: Any] = ["apertura_ms": opening, "fasi": rows, "letture": times.count,
                                  "lettura_mediana_ms": sorted.isEmpty ? 0 : sorted[sorted.count / 2], "lettura_max_ms": sorted.last ?? 0]
        let data = try? JSONSerialization.data(withJSONObject: all, options: [.prettyPrinted, .sortedKeys])
        try? data?.write(to: URL.documentsDirectory.appending(path: "giro-\(name).json"))
    }

    @objc private func tick(_ link: CADisplayLink) {
        // when the main thread really gets here, not when the frame was due
        let time = CACurrentMediaTime()
        gaps.append((time - last) * 1000)
        last = time
        let now = state()
        if now.holes > 0 { holes += 1 }
        tilesMax = max(tilesMax, now.tiles)
        heldMax = max(heldMax, now.held)
        peak = max(peak, Self.memory)
    }
}
#endif
