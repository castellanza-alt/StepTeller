import Foundation

/// One plane of the painted road (`mondo.json`, `piani.json`): how fast it goes by, how wide it is, and its tiles.
public struct RoadPlane: Decodable, Equatable, Sendable {
    /// Top and height of each tile's picture, from the plane's first point; no height: nothing painted there.
    public struct Cut: Decodable, Equatable, Sendable { public let y, h: CGFloat }
    public let name: String
    public let speed, width: CGFloat
    public let tiles: [Cut]

    /// The file of a tile, without folder and type.
    public func picture(_ tile: Int, _ light: SloLight) -> String { "\(name)_\(light.rawValue)_\(tile)" }
}

/// What a feast puts in place of the usual road (`piani.json`, T-078, T-089): the two far planes, the houses if it has its own, and a monument.
/// The file can also be a list alone, of the two far planes.
public struct Scenery: Decodable, Equatable, Sendable {
    /// One picture alone between the sky and the mountain, slow: `x` its middle at the start of the road, `base` the line it stands on, `foot`
    /// where that line is in the picture.
    public struct Monument: Decodable, Equatable, Sendable {
        public let name: String
        public let speed, x, base, w, h, foot: CGFloat

        public func picture(_ light: SloLight) -> String { "\(name)_\(light.rawValue)" }
        /// How much of its size it keeps, shrinking from its foot, for the tip to stay in the `room` over the line it stands on.
        public func share(room: CGFloat) -> CGFloat { min(1, max(0, room / foot)) }
    }

    public let planes: [RoadPlane]
    public let monument: Monument?
    /// The train and the stream of the usual road: false, not here.
    public let train, water: Bool

    private enum CodingKeys: CodingKey { case planes, monument, train, water }
    public init(from decoder: Decoder) throws {
        if let list = try? [RoadPlane](from: decoder) {
            planes = list; monument = nil; train = true; water = true
            return
        }
        let c = try decoder.container(keyedBy: CodingKeys.self)
        planes = try c.decode([RoadPlane].self, forKey: .planes)
        monument = try c.decodeIfPresent(Monument.self, forKey: .monument)
        train = try c.decodeIfPresent(Bool.self, forKey: .train) ?? true
        water = try c.decodeIfPresent(Bool.self, forKey: .water) ?? true
    }

    /// Whole or not at all, never half a city: nil if a picture is missing in one of the lights (`there` looks for it), or if a plane is not as long
    /// and as fast as the one it takes the place of. Never the sky, that is stretched to the top.
    public static func read(_ data: Data, over usual: [RoadPlane], there: (String) -> Bool) -> Scenery? {
        guard let own = try? JSONDecoder().decode(Scenery.self, from: data) else { return nil }
        let names = own.planes.map(\.name)
        guard Set(names).count == names.count, Set(names).subtracting(["case"]) == ["monte", "citta"] else { return nil }
        for plane in own.planes {
            guard let old = usual.first(where: { $0.name == plane.name }), plane.speed == old.speed, plane.width >= old.width,
                  plane.tiles.count >= old.tiles.count else { return nil }
        }
        if let one = own.monument, min(one.w, one.h, one.foot) <= 0 { return nil }
        return own.pictures.allSatisfy(there) ? own : nil
    }

    /// Every picture it needs, in the three lights.
    var pictures: [String] {
        var all: [String] = []
        for light in SloLight.allCases {
            for plane in planes { for i in plane.tiles.indices where plane.tiles[i].h > 0 { all.append(plane.picture(i, light)) } }
            if let monument { all.append(monument.picture(light)) }
        }
        return all
    }
}
