import Foundation

/// Where Slo's face is at each instant of each screen (`volto.json`, Designer, T-040 D2), in the points of the 393 × 852 drawing.
/// The length of a screen's animation is the length of its track.
struct FaceTrack {
    /// Top of the head and x of the mouth, every `step` seconds.
    let top: [CGFloat], mouth: [CGFloat], step: Double

    var duration: Double { Double(max(0, top.count - 1)) * step }

    func top(at seconds: Double) -> CGFloat { value(top, seconds) }
    func mouth(at seconds: Double) -> CGFloat { value(mouth, seconds) }

    private func value(_ all: [CGFloat], _ seconds: Double) -> CGFloat {
        let at = min(max(0, seconds / step), Double(all.count - 1))
        let i = Int(at), next = min(i + 1, all.count - 1)
        return all[i] + (all[next] - all[i]) * CGFloat(at - Double(i))
    }

    /// Who already uses NEAT comes to the 1 from the 0 and to the 7 from the 3: shorter animations of their own.
    static func of(_ screen: Int, existing: Bool) -> FaceTrack? {
        all["schermata_\(screen)" + (existing && (screen == 1 || screen == 7) ? "b" : "")]
    }

    private static let all: [String: FaceTrack] = {
        struct Saved: Decodable { let ogni_secondi: Double; let schermate: [String: [[Double]]] }
        guard let url = Bundle.main.url(forResource: "volto", withExtension: "json"), let data = try? Data(contentsOf: url),
              let saved = try? JSONDecoder().decode(Saved.self, from: data), saved.ogni_secondi > 0 else { return [:] }
        return saved.schermate.compactMapValues { rows in
            guard !rows.isEmpty, rows.allSatisfy({ $0.count == 3 }) else { return nil }
            return FaceTrack(top: rows.map { CGFloat($0[0]) }, mouth: rows.map { CGFloat($0[1]) }, step: saved.ogni_secondi)
        }
    }()
}
