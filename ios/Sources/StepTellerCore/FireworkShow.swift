import Foundation

/// The fireworks of New Year's Eve (T-086): when each one bursts and how every spark moves, from the Designer's `Strada/fuochi/spettacolo.json`.
/// Pure numbers, in points of a 393-wide screen; the app draws them (`Fireworks`). The formulas are those of `docs/design/T-086-capodanno/fuochi.py`.
public struct FireworkShow: Decodable, Sendable {
    /// One firework: the second it bursts, where, how large, its two colours.
    public struct Burst: Decodable, Equatable, Sendable {
        public var time: Double
        public let kind: String
        public let x, y, scale: Double
        public let a, b: String
        enum CodingKeys: String, CodingKey { case time = "t", kind = "tipo", x, y, scale = "scala", a, b }
    }
    public struct Size: Decodable, Equatable, Sendable { public let w, h: Double }
    /// An open one, for Reduce Motion: a picture of 4 pixels a point.
    public struct Fixed: Decodable, Equatable, Sendable {
        public let file: String
        public let x, y, scale: Double
        enum CodingKeys: String, CodingKey { case file, x, y, scale = "scala" }
    }
    /// Where there is little sky over the town: heights closer together, and all smaller.
    public struct Low: Decodable, Sendable {
        let y0, much: Double
        public let scale: Double
        enum CodingKeys: String, CodingKey { case y0, much = "quanto", scale = "scala" }
        public func y(_ y: Double) -> Double { y0 + (y - 110) * much }
    }
    struct Kind: Decodable, Sendable {
        /// Sparks around a circle.
        struct Ring: Decodable, Sendable {
            let piece, colour: String
            let count: Int
            let radius, life, fall, turn, scale: Double
            init(from decoder: Decoder) throws {
                var c = try decoder.unkeyedContainer()
                piece = try c.decode(String.self); colour = try c.decode(String.self); count = try c.decode(Int.self)
                radius = try c.decode(Double.self); life = try c.decode(Double.self); fall = try c.decode(Double.self)
                turn = try c.decode(Double.self); scale = try c.decode(Double.self)
            }
        }
        /// A spark of a figure, in parts of its radius.
        struct Point: Decodable, Sendable {
            let x, y: Double
            let piece, colour: String
            init(from decoder: Decoder) throws {
                var c = try decoder.unkeyedContainer()
                x = try c.decode(Double.self); y = try c.decode(Double.self); piece = try c.decode(String.self); colour = try c.decode(String.self)
            }
        }
        let life: Double
        let rings: [Ring]?
        let points: [Point]?
        let radius, fall, one: Double?
        let count: Int?
        enum CodingKeys: String, CodingKey { case life = "vita", rings = "gruppi", points = "punti", radius = "raggio", fall = "caduta", one = "una", count = "quante" }
    }
    /// After the show, for as long as the Home is open.
    struct After: Decodable, Sendable {
        let every, x, y, scale: [Double]
        let kinds: [String]
        let colours: [[String]]
        enum CodingKeys: String, CodingKey { case every = "ogni", x, y, scale = "scala", kinds = "tipi", colours = "colori" }
    }

    /// Seconds of the rocket before the burst.
    public let climb: Double
    let push: Double
    public let length: Double
    public let bursts: [Burst]
    let kinds: [String: Kind]
    let after: After
    public let low: Low
    public let fixed: [Fixed]
    public let pieces: [String: Size]
    enum CodingKeys: String, CodingKey {
        case climb = "sale", push = "spinta", length = "durata", bursts = "scaletta", kinds = "tipi", after = "dopo", low = "basso", fixed = "fermi", pieces = "pezzi"
    }

    /// The rockets start behind the houses.
    public static let ground = 330.0
    /// The halo and the bang, in seconds.
    public static let halo = 1.1, bang = 0.28

    /// No bang: small stars that light up one by one.
    public func crackles(_ burst: Burst) -> Bool { kinds[burst.kind]?.one != nil }
    public func life(_ burst: Burst) -> Double { max(kinds[burst.kind]?.life ?? 0, Self.halo) }

    // MARK: after the show

    /// The next one: never within two seconds of the last, never where the last was.
    public func next(after last: Burst, using random: inout some RandomNumberGenerator) -> Burst {
        func within(_ range: [Double], _ random: inout some RandomNumberGenerator) -> Double { .random(in: range[0]...range[1], using: &random) }
        // the first when the show is over
        let time = last.time < length ? max(length, last.time + after.every[0]) : last.time + within(after.every, &random)
        var x = last.x, y = last.y
        repeat { x = within(after.x, &random); y = within(after.y, &random) } while hypot(x - last.x, y - last.y) < 90
        let kind = after.kinds.randomElement(using: &random) ?? last.kind, colours = colours(of: kind).randomElement(using: &random) ?? [last.a, last.b]
        return Burst(time: time, kind: kind, x: x, y: y, scale: within(after.scale, &random), a: colours[0], b: colours[1])
    }
    /// Only those in which its sparks are drawn: the long ones of the willow are not in every colour.
    func colours(of kind: String) -> [[String]] {
        after.colours.filter { c in sparks(Burst(time: 0, kind: kind, x: 0, y: 0, scale: 1, a: c[0], b: c[1])).allSatisfy { pieces[$0.piece] != nil } }
    }

    // MARK: sparks

    public struct Frame: Equatable, Sendable { public var x, y, turn, scale, opacity: Double }
    /// From `begin` seconds after the burst, for `life`: its `frames` are evenly spaced, from the middle of the firework.
    public struct Spark: Equatable, Sendable {
        public let piece: String
        public let begin, life: Double
        public let frames: [Frame]
    }
    static let steps = 16

    private func unit(_ v: Double) -> Double { min(1, max(0, v)) }

    public func sparks(_ burst: Burst) -> [Spark] {
        guard let kind = kinds[burst.kind] else { return [] }
        func colour(_ c: String) -> String { c == "a" ? burst.a : c == "b" ? burst.b : c }
        if let one = kind.one, let count = kind.count, let radius = kind.radius { return crackle(count, radius, kind.life, one, burst) }
        if let points = kind.points {
            return points.map { fly($0.x, $0.y, kind.radius ?? 0, kind.life, kind.fall ?? 0, turns: false, 1, "\($0.piece)-\(colour($0.colour))") }
        }
        return (kind.rings ?? []).flatMap { ring in
            (0..<ring.count).map { i in
                let angle = (Double(i) + ring.turn) * 2 * .pi / Double(ring.count) - .pi / 2, drop = ring.piece == "goccia"
                return fly(cos(angle), sin(angle), ring.radius * (drop && i % 2 == 1 ? 0.8 : 1), ring.life, ring.fall, turns: drop || ring.piece == "lunga", ring.scale,
                           "\(ring.piece)-\(colour(ring.colour))")
            }
        }
    }

    /// Pushed from the middle and slowed by the air, then falling.
    private func fly(_ ux: Double, _ uy: Double, _ radius: Double, _ life: Double, _ fall: Double, turns: Bool, _ scale: Double, _ piece: String) -> Spark {
        func place(_ t: Double) -> (x: Double, y: Double) {
            let e = (1 - exp(-push * t)) / (1 - exp(-push * life)), down = t - (1 - exp(-1.6 * t)) / 1.6
            return (radius * ux * e, radius * uy * e + fall * down)
        }
        var turn = 0.0
        let frames = (0...Self.steps).map { n in
            let t = life * Double(n) / Double(Self.steps), u = t / life, here = place(t), soon = place(t + 0.01)
            if turns {
                // where it goes, but always a little outwards: the ones at the top do not turn over when they fall
                let now = atan2((soon.y - here.y) / 0.01 + uy * fall * 1.6, (soon.x - here.x) / 0.01 + ux * fall * 1.6)
                // the short way round
                turn = n == 0 ? now : turn + remainder(now - turn, 2 * .pi)
            }
            let size = scale * (0.4 + 0.6 * unit(t / 0.14)) * (1 - 0.7 * unit((u - 0.55) / 0.45))
            return Frame(x: here.x, y: here.y, turn: turn, scale: size, opacity: 1 - unit((u - 0.72) / 0.28))
        }
        return Spark(piece: piece, begin: 0, life: life, frames: frames)
    }

    private func crackle(_ count: Int, _ radius: Double, _ life: Double, _ one: Double, _ burst: Burst) -> [Spark] {
        (0..<count).map { i in
            let r = radius * ((Double(i) + 0.5) / Double(count)).squareRoot(), angle = Double(i) * 2.39996
            let begin = Double(i * 7 % count) / Double(count - 1) * (life - one), third = i % 3 == 0
            let frames = (0...Self.steps).map { n in
                let u = Double(n) / Double(Self.steps), size = pow(max(0, sin(.pi * u)), 0.7) * (third ? 1 : 1.45)
                return Frame(x: r * cos(angle), y: r * sin(angle) + 6 * u, turn: 0.5 * (u - 0.5) * (i % 2 == 1 ? 1 : -1), scale: size, opacity: 1)
            }
            return Spark(piece: "stella-\(third ? burst.b : burst.a)", begin: begin, life: one, frames: frames)
        }
    }
}
