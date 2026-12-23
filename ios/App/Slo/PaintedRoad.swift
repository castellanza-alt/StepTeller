#if DEBUG
import ImageIO
import StepTellerCore
import UIKit

/// Technical trial of the illustrated world (T-041), Debug only: a long road of painted planes, each at its own speed, cut
/// into tiles read from a folder of the Mac: `-stepteller.debugMondo <folder>`. Only the tiles near the screen are in memory.
/// The images are not in the repository, which is public.
@MainActor
final class PaintedRoad {
    struct Map: Decodable {
        struct Plane: Decodable { let name: String; let y, h, speed: CGFloat }
        /// Width of a tile, tiles in a stretch, line of the feet from the top; points of a 393-wide screen.
        let tile: CGFloat, tiles: Int, road: CGFloat, screens: CGFloat
        let planes: [Plane]
    }

    static let folder = UserDefaults.standard.string(forKey: "stepteller.debugMondo").map(URL.init(fileURLWithPath:))
    /// `-stepteller.debugMondoSubito 1`: the tiles of the first screen are read before the first frame.
    private static let atOnce = UserDefaults.standard.bool(forKey: "stepteller.debugMondoSubito")

    let layer = CALayer()
    let map: Map
    /// How far the view goes.
    var length: CGFloat { map.screens * 393 }

    private final class Tile: @unchecked Sendable { let layer = CALayer(); var asked = false; var next: CGImage? }
    private var groups: [CALayer] = []
    private var tiles: [[Int: Tile]] = []
    private let reader = TileReader()
    private var light = SloLight.day
    private var size = CGSize.zero, feet: CGFloat = 0, k: CGFloat = 1
    private var generation = 0, camera: CGFloat = 0
    /// A light is changing: all the tiles together, when the last one is ready.
    private var relighting = false

    init?() {
        guard let folder = Self.folder, let data = try? Data(contentsOf: folder.appending(path: "mondo.json")),
              let map = try? JSONDecoder().decode(Map.self, from: data) else { return nil }
        self.map = map
        NotificationCenter.default.addObserver(forName: UIApplication.didReceiveMemoryWarningNotification, object: nil, queue: .main) { [weak self] _ in
            MainActor.assumeIsolated { self?.lighten() }
        }
        for _ in map.planes {
            let group = CALayer()
            group.anchorPoint = .zero
            layer.addSublayer(group)
            groups.append(group)
            tiles.append([:])
        }
    }

    func lay(light: SloLight, size: CGSize, feet: CGFloat, k: CGFloat, camera: CGFloat) {
        let first = self.size == .zero, relit = light != self.light
        self.light = light
        self.size = size
        self.feet = feet
        self.k = k
        self.camera = camera
        if relit || first { generation += 1; relighting = relit && !first }
        for p in tiles.indices { for (i, tile) in tiles[p] {
            tile.layer.frame = frame(p, i)
            if relit { ask(p, i, tile) }            // the old light stays until the new one is ready
        } }
        place(camera)
    }

    /// Moves the planes; asks for the tiles that are coming and lets go of those far away.
    func place(_ camera: CGFloat) {
        guard size.width > 0 else { return }
        self.camera = camera
        let width = size.width / k
        for (p, plane) in map.planes.enumerated() {
            let left = camera * plane.speed
            groups[p].position = CGPoint(x: -left * k, y: 0)
            // one tile more on each side; let go only after another half, so that a small sway does not read again
            let from = Int(floor(left / map.tile)) - 1, to = Int(floor((left + width) / map.tile)) + 1
            for i in from...to where tiles[p][i] == nil {
                let tile = Tile()
                tile.layer.edgeAntialiasingMask = []          // no hairline between two tiles
                tile.layer.frame = frame(p, i)
                groups[p].addSublayer(tile.layer)
                tiles[p][i] = tile
                ask(p, i, tile)
            }
            for (i, tile) in tiles[p] where CGFloat(i + 1) * map.tile < left - map.tile * 1.5 || CGFloat(i) * map.tile > left + width + map.tile * 1.5 {
                tile.layer.removeFromSuperlayer()
                tiles[p][i] = nil
            }
        }
    }

    /// Tiles on screen still without their picture.
    func holes(_ camera: CGFloat) -> Int {
        let width = size.width / k
        return map.planes.indices.reduce(0) { sum, p in
            let left = camera * map.planes[p].speed
            return sum + tiles[p].filter { $0.value.layer.contents == nil && CGFloat($0.key + 1) * map.tile > left && CGFloat($0.key) * map.tile < left + width }.count
        }
    }
    var count: Int { tiles.reduce(0) { $0 + $1.count } }
    private var isWaiting: Bool { tiles.contains { $0.contains { $0.value.asked } } }
    /// Decoded pictures held, in MB, counted by hand: some may be outside what iOS counts against the app.
    var held: Double {
        tiles.reduce(0) { $0 + $1.values.reduce(0) { sum, tile in
            sum + [tile.next, tile.layer.contents.map { $0 as! CGImage }].compactMap { $0 }.reduce(0) { $0 + Double($1.bytesPerRow * $1.height) }
        } } / 1_048_576
    }
    /// Little memory: only what is on screen.
    private func lighten() {
        for p in tiles.indices { for (i, tile) in tiles[p] where !onScreen(p, i) { tile.layer.removeFromSuperlayer(); tiles[p][i] = nil } }
    }
    var times: [Double] { reader.times }

    private func frame(_ p: Int, _ i: Int) -> CGRect {
        let plane = map.planes[p], top = feet - map.road * k
        let x = CGFloat(i) * map.tile * k, w = map.tile * k
        // the sky reaches the top of the screen, the others stand on the road
        if p == 0 { return CGRect(x: x, y: min(0, top), width: w, height: plane.h * k + max(0, top)) }
        return CGRect(x: x, y: top + plane.y * k, width: w, height: plane.h * k)
    }

    private func ask(_ p: Int, _ i: Int, _ tile: Tile) {
        guard let folder = Self.folder else { return }
        let n = ((i % map.tiles) + map.tiles) % map.tiles
        let name = folder.appending(path: "\(map.planes[p].name)_\(light.rawValue)_\(n)")
        if Self.atOnce, generation == 1, onScreen(p, i) { put(reader.read(name), on: tile); return }
        tile.asked = true
        let asked = generation
        reader.queue.addOperation { [weak self, weak tile, reader] in
            // gone while it waited its turn (a fast throw): not read at all
            guard tile != nil else { return }
            let image = reader.read(name)
            DispatchQueue.main.async { MainActor.assumeIsolated {
                guard let self, let tile, asked == self.generation else { return }
                tile.asked = false
                guard self.relighting else { self.put(image, on: tile); return }
                tile.next = image
                self.relightIfReady()
            } }
        }
    }

    private func onScreen(_ p: Int, _ i: Int) -> Bool {
        let left = camera * map.planes[p].speed
        return CGFloat(i + 1) * map.tile > left && CGFloat(i) * map.tile < left + size.width / k
    }

    private func relightIfReady() {
        guard relighting, !isWaiting else { return }
        relighting = false
        CATransaction.begin()
        CATransaction.setDisableActions(true)
        let fade = CATransition()
        fade.duration = 0.8
        layer.add(fade, forKey: "light")
        for plane in tiles { for tile in plane.values where tile.next != nil { tile.layer.contents = tile.next; tile.next = nil } }
        CATransaction.commit()
    }

    private func put(_ image: CGImage?, on tile: Tile) {
        assert(image != nil, "T-041: a tile is missing in the folder")
        CATransaction.begin()
        CATransaction.setDisableActions(true)
        tile.layer.contents = image
        CATransaction.commit()
    }
}

/// Reads and decodes away from the main thread.
private final class TileReader: @unchecked Sendable {
    let queue: OperationQueue = {
        let q = OperationQueue()
        q.maxConcurrentOperationCount = 2
        q.qualityOfService = .userInitiated
        return q
    }()
    private let lock = NSLock()
    private var spent: [Double] = []
    var times: [Double] { lock.withLock { spent } }

    func read(_ name: URL) -> CGImage? {
        let start = CACurrentMediaTime()
        defer { let t = CACurrentMediaTime() - start; lock.withLock { spent.append(t * 1000) } }
        for type in ["heic", "webp", "jpg", "png"] {
            guard let source = CGImageSourceCreateWithURL(name.appendingPathExtension(type) as CFURL, nil),
                  let image = CGImageSourceCreateImageAtIndex(source, 0, [kCGImageSourceShouldCache: false] as CFDictionary) else { continue }
            let mask = URL(fileURLWithPath: name.path + "_m.png")
            if type == "jpg", let cut = CGImageSourceCreateWithURL(mask as CFURL, nil).flatMap({ CGImageSourceCreateImageAtIndex($0, 0, nil) }) {
                return image.masking(cut).flatMap { UIImage(cgImage: $0).preparingForDisplay()?.cgImage }
            }
            return UIImage(cgImage: image).preparingForDisplay()?.cgImage
        }
        return nil
    }
}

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
