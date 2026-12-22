import StepTellerCore
import SwiftUI
import UIKit

/// The Designer's world: `Mondo/mondo.json` says where every painted piece goes, in points on a 393-wide screen, and the
/// images are beside it. New art = new files, no code (T-039).
struct WorldMap: Decodable {
    struct Piece: Decodable { let file: String; let x, w: CGFloat }
    struct Layer: Decodable {
        let y, h, parallasse: CGFloat
        let pezzi: [Piece]
    }
    struct Point: Decodable { let x, y: CGFloat }
    /// Sun, moon and clouds: `q` is the height in the free sky, `f` the parallax, `deriva` points a second.
    struct InSky: Decodable { let nome: String; let x, q: CGFloat; let f, deriva: CGFloat? }
    struct Sky: Decodable { let nuvole: [InSky]; let sole_giorno, sole_sera, luna_notte: InSky }
    let cielo: Sky
    let luci: [String: [String: Layer]]
    let tappe: [String: [CGFloat]]
    let oggetti_tappe: [String: [String]]
    let perni: [String: [CGFloat]]
    let mulino: Point
    let slo_schermo_x, strada_lunga, oggetto_dx, gagliardetto_dx, bandierina_x: CGFloat

    static let shared: WorldMap? = {
        guard let url = Bundle.main.url(forResource: "mondo", withExtension: "json", subdirectory: "Mondo"),
              let data = try? Data(contentsOf: url) else { assertionFailure("Mondo/mondo.json"); return nil }
        do { return try JSONDecoder().decode(WorldMap.self, from: data) } catch { assertionFailure("\(error)"); return nil }
    }()

    func layer(_ name: String, _ light: SloLight) -> Layer? { luci[light.rawValue]?[name] }
}

/// Images of the world by path («giorno/jolly.webp», «slo/ferma_giorno.webp»), decoded once.
enum WorldArt {
    /// One light is about 20 MB: beyond 40 the ones not in use go away.
    private static let cache: NSCache<NSString, UIImage> = {
        let c = NSCache<NSString, UIImage>()
        c.totalCostLimit = 40 << 20
        return c
    }()

    static func image(_ file: String) -> UIImage? {
        if let hit = cache.object(forKey: file as NSString) { return hit }
        guard let url = Bundle.main.resourceURL?.appendingPathComponent("Mondo/" + file),
              let raw = UIImage(contentsOfFile: url.path) else { return nil }
        let image = raw.preparingForDisplay() ?? raw
        cache.setObject(image, forKey: file as NSString, cost: Int(image.size.width * image.size.height * image.scale * image.scale) * 4)
        return image
    }

    /// A single object of the world («jolly», «sasso»).
    static func object(_ name: String, _ light: SloLight) -> UIImage? {
        WorldMap.shared?.layer(name, light)?.pezzi.first.flatMap { image($0.file) }
    }

    enum Pose: String { case still = "ferma", walking = "cammina", asleep = "dorme", happy = "felice", cheering = "esulta", waving = "saluta" }
    static func slo(_ pose: Pose, _ light: SloLight) -> UIImage? { image("slo/\(pose.rawValue)_\(light.rawValue).webp") }
}

/// An object of the world as a picture `height` tall.
struct WorldObject: View {
    let name: String
    var height: CGFloat
    /// Another light than the scene's: the Jolly on the paper at night is read better in its day colours.
    var light: SloLight?
    @Environment(\.slo) private var c
    var body: some View {
        if let image = WorldArt.object(name, light ?? c.light) {
            Image(uiImage: image).resizable().scaledToFit().frame(height: height).accessibilityHidden(true)
        }
    }
}

/// Slo in a still pose: 280 × 280 points at scale 1, her feet at (140, 256).
struct SloStill: View {
    var pose = WorldArt.Pose.still
    var scale: CGFloat = 1
    @Environment(\.slo) private var c
    var body: some View {
        if let image = WorldArt.slo(pose, c.light) {
            Image(uiImage: image).resizable().frame(width: 280 * scale, height: 280 * scale).accessibilityHidden(true)
        }
    }
}

/// Painted objects of the world in a small still scene, as the world puts them: `x` is their origin, `feet` the line of
/// the road, `z` the scale.
struct ScenePiece: View {
    let name: String
    var x: CGFloat = 0
    let feet: CGFloat
    let z: CGFloat
    @Environment(\.slo) private var c
    var body: some View {
        if let l = WorldMap.shared?.layer(name, c.light) {
            ZStack(alignment: .topLeading) {
                ForEach(l.pezzi.indices, id: \.self) { i in
                    if let image = WorldArt.image(l.pezzi[i].file) {
                        Image(uiImage: image).resizable().frame(width: l.pezzi[i].w * z, height: l.h * z)
                            .offset(x: x + l.pezzi[i].x * z, y: feet + l.y * z)
                    }
                }
            }
            .frame(width: 0, height: 0, alignment: .topLeading)
            .allowsHitTesting(false).accessibilityHidden(true)
        }
    }
}
