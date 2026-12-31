import ImageIO
import StepTellerCore
import UIKit

/// The illustrated world (T-041, T-042): a day's road on painted planes, each at its own speed, cut into tiles. Only the
/// tiles near the screen are in memory. Everything about it is in the folder `Strada`, made by `scripts/strada.py`:
/// `mondo.json` and the pictures. New art = new files, no code. The landscapes of the feasts (T-078) are folders in it, each with
/// its own two far planes and their heights, its houses and a monument: `piani.json` (`Scenery`).
@MainActor
final class PaintedRoad {
    struct Map: Decodable {
        /// File type of the pictures: this is the only place that says it.
        let type: String
        /// Width of a tile; how long a day's road is; where Slo stands on the screen and the line of her feet; what is painted
        /// before the first point and after the last. Points of a 393-wide screen.
        let tile, road, slo, feet, before, after: CGFloat
        /// The moon, still on the screen behind the mountain.
        let moon: RoadLife.Box
        /// What moves by itself, on the plane of the houses.
        let train: RoadLife.Train, water: RoadLife.Water, lamps: [[CGFloat]]
        let falls: RoadLife.Falls?
        let planes: [RoadPlane]
    }

    private static let folder: URL? = {
        #if DEBUG
        // `-stepteller.debugMondo <folder>`: other pictures, from the Mac.
        if let other = UserDefaults.standard.string(forKey: "stepteller.debugMondo") { return URL(fileURLWithPath: other) }
        #endif
        return Bundle.main.resourceURL?.appending(path: "Strada")
    }()
    static let map: Map? = {
        guard let folder, let data = try? Data(contentsOf: folder.appending(path: "mondo.json")) else { return nil }
        return try? JSONDecoder().decode(Map.self, from: data)
    }()
    /// The world is drawn a little larger than it was painted, with Slo's feet as the still point.
    static let zoom: CGFloat = 1.06

    /// Where the world is on the screen.
    struct Place: Equatable {
        var size = CGSize.zero, feet: CGFloat = 0, k: CGFloat = 1
        /// Whether there is sky over the mountain for the moon.
        var moon = true
        /// Where the signs over the sky begin.
        var top: CGFloat = 0
    }

    let layer = CALayer()
    let map: Map

    private final class Tile: @unchecked Sendable { let layer = CALayer(); var asked = false, tries = 0; var next: CGImage? }
    private var groups: [CALayer] = []
    private var tiles: [[Int: Tile]] = []
    private let moon = CALayer()
    /// The monument of the feast, in a plane of its own between the moon and the mountain: one picture, read, relit and let go like the tiles.
    private var statue: Tile?
    private let monuments = CALayer()
    private nonisolated(unsafe) var observers: [NSObjectProtocol] = []
    private let reader: TileReader
    /// Water, train, petals…; `alive` false: all still.
    private var life: RoadLife?
    private let houses: Int?
    private let snow = Snow()
    private let fires: Fireworks
    /// On screen, also with Reduce Motion.
    var seen = false { didSet { stir() } }
    var onCheer: () -> Void { get { fires.onCheer } set { fires.onCheer = newValue } }
    var alive = false { didSet { stir(); look() } }
    private var light = SloLight.day
    private var here = Place()
    /// The planes, and where the pictures of each are: "", or the folder of the feast. `own`: what the feast has of its own.
    private struct Landscape {
        var planes: [RoadPlane], folders: [String]
        var own: (folder: String, scenery: Scenery)?
    }
    private var land: Landscape
    private var backdrop: Feast.Backdrop?
    /// Another landscape, while its pictures are being read: the one of now stays until it is whole. `turn`: which reading is waited for.
    private var next: Landscape?
    private var turn = 0 { didSet { reading?.cancel(); reading = nil } }
    private var reading: Operation?
    /// Pictures of the screen read before they take their place.
    private var ready: [String: CGImage] = [:]
    private var generation = 0, camera: CGFloat = 0
    /// In the background: nothing is read.
    private var asleep = false
    /// A light is changing: all the tiles together, when the last one is ready.
    private var relighting = false

    private var z: CGFloat { here.k * Self.zoom }

    init?() {
        guard let map = Self.map, let folder = Self.folder else { assertionFailure("Strada/mondo.json"); return nil }
        self.map = map
        land = Landscape(planes: map.planes, folders: map.planes.map { _ in "" })
        reader = TileReader(folder: folder, type: map.type)
        houses = map.planes.firstIndex { $0.name == "case" }
        fires = Fireworks(folder: folder) { [reader] name, then in
            reader.queue.addOperation {
                let image = reader.read(name)
                DispatchQueue.main.async { MainActor.assumeIsolated { then(image) } }
            }
        }
        for _ in map.planes {
            let group = CALayer()
            group.anchorPoint = .zero
            layer.addSublayer(group)
            groups.append(group)
            tiles.append([:])
        }
        monuments.anchorPoint = .zero
        if let sky = groups.first { layer.insertSublayer(moon, above: sky); layer.insertSublayer(monuments, above: moon) }
        if let houses {
            let life = RoadLife(map: map, over: groups[houses]) { [reader] name, then in
                reader.queue.addOperation {
                    let image = reader.read(name)
                    DispatchQueue.main.async { MainActor.assumeIsolated { then(image) } }
                }
            }
            layer.insertSublayer(life.under, below: groups[houses])
            layer.insertSublayer(snow.far, below: life.under)
            self.life = life
        }
        layer.addSublayer(snow.middle)
        layer.addSublayer(snow.near)
        let center = NotificationCenter.default
        for (name, does) in [(UIApplication.didReceiveMemoryWarningNotification, PaintedRoad.lighten), (UIApplication.didEnterBackgroundNotification, PaintedRoad.sleep),
                             (UIApplication.willEnterForegroundNotification, PaintedRoad.wake)] {
            observers.append(center.addObserver(forName: name, object: nil, queue: .main) { [weak self] _ in MainActor.assumeIsolated { if let self { does(self)() } } })
        }
    }

    deinit { observers.forEach(NotificationCenter.default.removeObserver) }

    private func stir() { life?.alive = alive && !asleep; snow.moving = alive && !asleep; fires.moving = seen && !asleep }

    /// The planes with those of the feast in place of the usual ones. Whole or not at all: with a picture missing, the usual landscape.
    private func landscape(_ backdrop: Feast.Backdrop?) -> Landscape {
        var all = Landscape(planes: map.planes, folders: map.planes.map { _ in "" })
        guard let backdrop else { return all }
        let folder = switch backdrop { case .venice: "venezia/"; case .wall: "muraglia/"; case .paris: "parigi/" }
        guard let data = try? Data(contentsOf: reader.file(folder + "piani", "json")),
              let scenery = Scenery.read(data, over: map.planes, there: { [reader] in FileManager.default.fileExists(atPath: reader.file(folder + $0).path) }) else { return all }
        for plane in scenery.planes {
            guard let p = map.planes.firstIndex(where: { $0.name == plane.name }) else { continue }
            all.planes[p] = plane
            all.folders[p] = folder
        }
        all.own = (folder, scenery)
        return all
    }

    /// Another landscape, at once: the old one goes. False: it is the same, or it comes when it is read.
    private func change(to new: Feast.Backdrop?, now: Bool) -> Bool {
        guard new != backdrop else { return false }
        backdrop = new
        turn += 1
        want(landscape(new))
        return now && takeNext()
    }
    private func want(_ new: Landscape) { next = new.folders == land.folders ? nil : new }
    private func take(_ new: Landscape) {
        for p in land.planes.indices where land.folders[p] != new.folders[p] { drop(p) }
        if land.own?.folder != new.own?.folder { dropStatue() }
        land = new
        life?.runs = (train: new.own?.scenery.train ?? true, water: new.own?.scenery.water ?? true)
    }
    /// The one that was being read, without waiting any more.
    @discardableResult private func takeNext() -> Bool {
        guard let next else { return false }
        turn += 1
        self.next = nil
        take(next)
        return true
    }

    /// Reads what of the next landscape is on the screen, away from the main thread; then everything changes together, with a fade: never half of
    /// one and half of the other.
    private func prepare() {
        guard let next else { return }
        turn += 1
        var names: [String] = []
        for (p, plane) in next.planes.enumerated() where relighting || next.folders[p] != land.folders[p] {
            for i in plane.tiles.indices where plane.tiles[i].h > 0 && onScreen(p, i) { names.append(next.folders[p] + plane.picture(i, light)) }
        }
        if let (folder, scenery) = next.own, let one = scenery.monument, onScreen(one) { names.append(folder + one.picture(light)) }
        let asked = turn, wanted = names
        let reading = BlockOperation { [weak self, reader] in
            let images = reader.read(all: wanted)
            DispatchQueue.main.async { MainActor.assumeIsolated {
                guard let self, asked == self.turn, !self.asleep else { return }
                // one cannot be read: the usual landscape, that may be the one of now
                if zip(wanted, images).contains(where: { $0.contains("/") && $1 == nil }) {
                    self.want(self.landscape(nil))
                    self.prepare()
                    return
                }
                for (name, image) in zip(wanted, images) { self.ready[name] = image }
                CATransaction.begin()
                CATransaction.setDisableActions(true)       // the monument is born in its place
                self.fade()
                if self.relighting { self.clear() }
                self.takeNext()
                self.place(self.camera, now: true)
                CATransaction.commit()
            } }
        }
        reading.queuePriority = .high
        self.reading = reading
        reader.queue.addOperation(reading)
    }

    /// `falls`: what comes down today; the snow only if the season has it. `still`: Reduce Motion, nothing falls.
    func lay(light: SloLight, falls: Feast.Falls, backdrop: Feast.Backdrop?, still: Bool, at new: Place, camera: CGFloat) {
        let first = here.size == .zero, relit = light != self.light, moved = new != here, wide = new.size.width != here.size.width
        self.light = light
        here = new
        self.camera = camera
        // the first frame has it already
        let old = turn, changed = change(to: backdrop, now: first || asleep)
        if relit || first { generation += 1; relighting = relit && !first && !changed }
        if relit || turn != old { prepare() }           // also in the new light, if both change
        for p in tiles.indices { for (i, tile) in tiles[p] {
            tile.layer.frame = frame(p, i)
            if relit { ask(p, i, tile) }            // the old light stays until the new one is ready
        } }
        if let statue, let one = land.own?.scenery.monument {
            if moved { stand(statue, one, smoothly: !still && !wide && seen && !asleep) }
            if relit { ask(statue, name(one), onScreen: onScreen(one)) }
        }
        if moved || relit { hangMoon() }
        let falling: Bool = !still && (falls != .snow || map.falls?.what == .snow)
        snow.lay(falling ? falls : nil, light: light, width: new.size.width, z: z, feet: new.feet)
        life?.lay(light: light, z: z, top: here.feet - map.feet * z)
        // the first frame is whole
        place(camera, now: first || changed)
    }

    /// The fireworks of an opening (`Fireworks`); nil: none. In front of the moon, or, where the mountain takes the sky, of the mountain.
    func fire(_ show: Int?, still: Bool) {
        let low = !here.moon, tight = low && here.feet - here.top < 470 * here.size.width / 393
        if fires.layer.superlayer == nil || low != firesLow.low || tight != firesLow.tight, groups.count > 1 {
            firesLow = (low, tight)
            if tight, let houses { layer.insertSublayer(fires.layer, above: groups[houses]) } else if low { layer.insertSublayer(fires.layer, above: groups[1]) } else { layer.insertSublayer(fires.layer, above: moon) }
        }
        fires.lay(show, still: still, at: Fireworks.Place(width: here.size.width, road: here.feet - map.feet * z, top: here.top, z: z, low: low, tight: tight))
    }
    private var firesLow = (low: false, tight: false)

    private func clear() {
        generation += 1                                 // what is being read is not wanted any more
        relighting = false
        tiles.indices.forEach(drop)
        dropStatue()
    }
    private func drop(_ p: Int) {
        tiles[p].values.forEach { $0.layer.removeFromSuperlayer() }
        tiles[p] = [:]
    }

    private func fade() {
        let fade = CATransition()
        fade.duration = 0.8
        layer.add(fade, forKey: "light")
    }

    /// Moves the planes; asks for the tiles that are coming and lets go of those far away. `now`: what is on the screen is
    /// read at once (a jump, the first frame).
    func place(_ camera: CGFloat, now: Bool = false) {
        guard here.size.width > 0 else { return }
        self.camera = camera
        snow.look(camera)
        for (p, plane) in land.planes.enumerated() {
            let (left, right) = seen(p)
            groups[p].position = CGPoint(x: map.slo * here.k - (map.slo + camera * plane.speed) * z, y: 0)
            guard !asleep else { continue }
            // one tile more on each side; let go only after another half, so that a small sway does not read again
            let from = max(0, Int(floor((left + start(p)) / map.tile)) - 1), to = min(plane.tiles.count - 1, Int(floor((right + start(p)) / map.tile)) + 1)
            if from <= to { for i in from...to where plane.tiles[i].h > 0 {
                if let tile = tiles[p][i] {
                    // a reading that failed: again, not for ever; not one that waits for the new light
                    if tile.layer.contents == nil, tile.next == nil, !tile.asked, tile.tries < 3 { ask(p, i, tile) }
                    continue
                }
                let tile = Tile()
                tile.layer.edgeAntialiasingMask = []          // no hairline between two tiles
                tile.layer.frame = frame(p, i)
                groups[p].addSublayer(tile.layer)
                tiles[p][i] = tile
                if !now || !onScreen(p, i) { ask(p, i, tile) }
            } }
            for (i, tile) in tiles[p] where x(p, i + 1) < left - map.tile * 1.5 || x(p, i) > right + map.tile * 1.5 {
                tile.layer.removeFromSuperlayer()
                tiles[p][i] = nil
            }
        }
        raise(now: now)
        relightIfReady()          // the last one waited for may have gone away
        if now { readNow() }
        look()
    }

    /// Everything read again, at once: another place and another light together, with no fade.
    func renew(_ camera: CGFloat) {
        layer.removeAnimation(forKey: "light")
        clear()
        takeNext()
        place(camera, now: true)
    }

    private func look() {
        guard let houses, let life, here.size.width > 0, !asleep else { return }
        life.under.position = groups[houses].position
        let (left, right) = seen(houses)
        life.look(left, right)
    }

    /// Left edge of a tile in its plane, and what of the plane is on the screen.
    private func x(_ p: Int, _ i: Int) -> CGFloat { CGFloat(i) * map.tile - start(p) }
    /// What is painted before home: less, the slower the plane.
    private func start(_ p: Int) -> CGFloat { map.before * map.planes[p].speed }
    private func seen(_ p: Int) -> (CGFloat, CGFloat) {
        let left = map.slo + camera * map.planes[p].speed - map.slo / Self.zoom
        return (left, left + here.size.width / z)
    }
    private func onScreen(_ p: Int, _ i: Int) -> Bool {
        let (left, right) = seen(p)
        return x(p, i + 1) > left && x(p, i) < right
    }

    private func frame(_ p: Int, _ i: Int) -> CGRect {
        let plane = land.planes[p], cut = plane.tiles[i], top = here.feet - map.feet * z
        let w = min(map.tile, plane.width - CGFloat(i) * map.tile), y = top + cut.y * z, h = cut.h * z
        // the sky reaches the top of the screen, the others stand on the road
        return p == 0 && y > 0 ? CGRect(x: x(p, i) * z, y: 0, width: w * z, height: h + y) : CGRect(x: x(p, i) * z, y: y, width: w * z, height: h)
    }

    private func name(_ p: Int, _ i: Int) -> String { land.folders[p] + land.planes[p].picture(i, light) }

    private func ask(_ p: Int, _ i: Int, _ tile: Tile) { ask(tile, name(p, i), onScreen: onScreen(p, i)) }
    private func ask(_ tile: Tile, _ name: String, onScreen: Bool) {
        tile.asked = true
        tile.tries += 1
        let asked = generation
        let reading = BlockOperation { [weak self, weak tile, reader] in
            // gone while it waited its turn (a fast throw): not read at all
            guard tile != nil else { return }
            let image = reader.read(name)
            DispatchQueue.main.async { MainActor.assumeIsolated {
                guard let self, let tile, asked == self.generation else { return }
                tile.asked = false
                if image == nil, name.contains("/") { self.giveUp(); return }
                guard self.relighting else { self.put(image, on: tile); return }
                tile.next = image
                self.relightIfReady()
            } }
        }
        reading.queuePriority = onScreen ? .high : .normal
        reader.queue.addOperation(reading)
    }

    /// The tiles on the screen without a picture, all together.
    private func readNow() {
        var missing: [(tile: Tile, name: String)] = tiles.indices.flatMap { p in tiles[p].filter { $0.value.layer.contents == nil && onScreen(p, $0.key) }.map { (tile: $0.value, name: name(p, $0.key)) } }
        if let statue, statue.layer.contents == nil, let one = land.own?.scenery.monument, onScreen(one) { missing.append((tile: statue, name: name(one))) }
        defer { ready = [:] }
        guard !missing.isEmpty else { return }
        let fresh = missing.map(\.name).filter { ready[$0] == nil }
        for (name, image) in zip(fresh, reader.read(all: fresh)) { ready[name] = image }
        let images: [CGImage?] = missing.map { ready[$0.name] }
        for (one, image) in zip(missing, images) { put(image, on: one.tile) }
        if zip(missing, images).contains(where: { $0.name.contains("/") && $1 == nil }) { giveUp() }
    }

    /// A picture of the feast cannot be read: the usual landscape, not a hole.
    private func giveUp() {
        fade()
        if relighting { clear() }
        take(landscape(nil))
        place(camera, now: true)
    }

    /// The tiles of the planes and the monument.
    private var pieces: [Tile] { tiles.flatMap(\.values) + [statue].compactMap { $0 } }
    private var isWaiting: Bool { pieces.contains(where: \.asked) }
    private func relightIfReady() {
        guard relighting, !isWaiting else { return }
        relighting = false
        CATransaction.begin()
        CATransaction.setDisableActions(true)
        fade()
        for piece in pieces where piece.next != nil { piece.layer.contents = piece.next; piece.next = nil }
        CATransaction.commit()
    }

    private func put(_ image: CGImage?, on tile: Tile) {
        guard let image else { return }
        tile.tries = 0
        CATransaction.begin()
        CATransaction.setDisableActions(true)
        tile.layer.contents = image
        CATransaction.commit()
    }

    // MARK: monument

    /// Under the signs over the sky: from where they begin to their end, points of a 393-wide screen.
    private static let signs: CGFloat = 116

    private func name(_ one: Scenery.Monument) -> String { (land.own?.folder ?? "") + one.picture(light) }
    /// Its middle on the screen.
    private func middle(_ one: Scenery.Monument) -> CGFloat { map.slo * here.k + (one.x - map.slo - camera * one.speed) * z }
    private func onScreen(_ one: Scenery.Monument, more: CGFloat = 0) -> Bool {
        let x = middle(one), half = one.w * z / 2 + more
        return x + half > 0 && x - half < here.size.width
    }

    /// Goes along with the view, very slowly; asked for and let go of like a tile.
    private func raise(now: Bool) {
        guard let one = land.own?.scenery.monument else { return }
        monuments.position = CGPoint(x: middle(one), y: 0)
        guard !asleep else { return }
        let step = map.tile * z
        guard statue == nil else {
            if !onScreen(one, more: step * 1.5) { dropStatue() }
            return
        }
        guard onScreen(one, more: step) else { return }
        let new = Tile()
        stand(new, one, smoothly: false)
        monuments.addSublayer(new.layer)
        statue = new
        if !now || !onScreen(one) { ask(new, name(one), onScreen: onScreen(one)) }
    }

    /// On its line. `smoothly`: the signs or her feet have moved, the size it has now changes in the time the world takes to move with them.
    private func stand(_ tile: Tile, _ one: Scenery.Monument, smoothly: Bool) {
        let line = here.feet - (map.feet - one.base) * z, share = one.share(room: (line - here.top - Self.signs * here.k) / z)
        let l = tile.layer, new = CGRect(x: 0, y: 0, width: one.w * z * share, height: one.h * z * share)
        if smoothly, l.bounds != new {
            let grow = CABasicAnimation(keyPath: "bounds")
            grow.fromValue = l.presentation()?.bounds ?? l.bounds
            grow.duration = 0.4
            grow.timingFunction = CAMediaTimingFunction(name: .easeInEaseOut)
            l.add(grow, forKey: "bounds")
        }
        l.anchorPoint = CGPoint(x: 0.5, y: one.foot / one.h)
        l.bounds = new
        l.position = CGPoint(x: 0, y: line)
    }

    private func dropStatue() {
        statue?.layer.removeFromSuperlayer()
        statue = nil
    }

    // MARK: moon

    private func hangMoon() {
        moon.isHidden = light != .night || !here.moon
        guard !moon.isHidden else { return }
        let b = map.moon, top = here.feet - map.feet * z
        moon.frame = CGRect(x: map.slo * here.k + (b.x - map.slo) * z, y: top + b.y * z, width: b.w * z, height: b.h * z)
        if moon.contents == nil { moon.contents = reader.read("luna") }
    }

    // MARK: memory

    /// Only what is on the screen.
    private func lighten() {
        for p in tiles.indices { for (i, tile) in tiles[p] where !onScreen(p, i) { tile.layer.removeFromSuperlayer(); tiles[p][i] = nil } }
        if let one = land.own?.scenery.monument, !onScreen(one) { dropStatue() }
        if !asleep { relightIfReady() }
    }

    private func sleep() {
        asleep = true
        turn += 1
        stir()
        generation += 1                                 // what is being read is not wanted any more
        lighten()
        // the rest after the picture that iOS takes for the app switcher
        Task { [weak self] in
            try? await Task.sleep(for: .seconds(1.5))
            guard let self, self.asleep else { return }
            self.clear()
        }
    }

    private func wake() {
        guard asleep else { return }
        asleep = false
        stir()
        CATransaction.begin()
        CATransaction.setDisableActions(true)
        takeNext()
        // a light that was changing when the app went away: read again whole
        if relighting || isWaiting { clear() }
        place(camera, now: true)
        CATransaction.commit()
    }

    #if DEBUG
    /// Tiles on screen still without their picture, the monument with them.
    func holes(_ camera: CGFloat) -> Int {
        tiles.indices.reduce(0) { sum, p in sum + tiles[p].filter { $0.value.layer.contents == nil && onScreen(p, $0.key) }.count }
            + (land.own?.scenery.monument.map { onScreen($0) && statue?.layer.contents == nil } == true ? 1 : 0)
    }
    var count: Int { pieces.count }
    /// Decoded pictures held, in MB, counted by hand: some may be outside what iOS counts against the app.
    var held: Double {
        pieces.reduce(0) { sum, tile in
            sum + [tile.next, tile.layer.contents.map { $0 as! CGImage }].compactMap { $0 }.reduce(0) { $0 + Double($1.bytesPerRow * $1.height) }
        } / 1_048_576
    }
    var times: [Double] { reader.times }
    #endif
}

/// Reads and decodes away from the main thread.
private final class TileReader: @unchecked Sendable {
    let queue: OperationQueue = {
        let q = OperationQueue()
        q.maxConcurrentOperationCount = 2
        q.qualityOfService = .userInitiated
        return q
    }()
    private let folder: URL, type: String
    private let lock = NSLock()
    init(folder: URL, type: String) { self.folder = folder; self.type = type }
    #if DEBUG
    private var spent: [Double] = []
    var times: [Double] { lock.withLock { spent } }
    #endif

    /// A name with a folder is of a feast. Debug: `-stepteller.debugSfondi <folder>`, those folders from the Mac.
    func file(_ name: String, _ type: String? = nil) -> URL {
        var root = folder
        #if DEBUG
        if name.contains("/"), let other = UserDefaults.standard.string(forKey: "stepteller.debugSfondi") { root = URL(fileURLWithPath: other) }
        #endif
        return root.appending(path: "\(name).\(type ?? self.type)")
    }

    func read(_ name: String) -> CGImage? {
        #if DEBUG
        let start = CACurrentMediaTime()
        defer { let t = CACurrentMediaTime() - start; lock.withLock { spent.append(t * 1000) } }
        #endif
        guard let source = CGImageSourceCreateWithURL(file(name) as CFURL, nil),
              let image = CGImageSourceCreateImageAtIndex(source, 0, [kCGImageSourceShouldCache: false] as CFDictionary) else { return nil }
        return UIImage(cgImage: image).preparingForDisplay()?.cgImage
    }

    func read(all names: [String]) -> [CGImage?] {
        var images = [CGImage?](repeating: nil, count: names.count)
        DispatchQueue.concurrentPerform(iterations: names.count) { i in
            let image = read(names[i])
            lock.withLock { images[i] = image }
        }
        return images
    }
}
