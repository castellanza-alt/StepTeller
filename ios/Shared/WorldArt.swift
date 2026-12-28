import StepTellerCore
import UIKit

/// Images of the world by path («slo/ferma_giorno.webp»), decoded once.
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

    enum Pose: String { case still = "ferma", walking = "cammina", asleep = "dorme", happy = "felice", cheering = "esulta", waving = "saluta"
        /// For the widgets: larger, only the part that is seen, only by day.
        case close = "vicino", closeCheering = "vicino-festa"
    }
    static func slo(_ pose: Pose, _ light: SloLight, _ wear: Feast.Wear = .nothing) -> UIImage? {
        let name = "slo/\(pose.rawValue)_\(light.rawValue)", worn = switch wear { case .nothing: ""; case .mask: "_mascherina"; case .hood: "_cappuccio" }
        // a pose without its picture for the feast: the usual one
        return (wear == .nothing ? nil : image(name + worn + ".webp")) ?? image(name + ".webp")
    }
}
