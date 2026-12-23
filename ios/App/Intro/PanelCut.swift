import SwiftUI
import UIKit

/// From one panel of the comic to the next (T-041 M4-5 §4): the white and black edge of the Home, standing and slanted, crosses
/// the screen from right to left; behind it the new panel is already there. Until it goes, a picture of the old one is on top
/// and the touches do not count.
@MainActor
final class PanelCut {
    private let cover = UIView(), picture = CALayer(), edge = CALayer(), hole = CAShapeLayer()
    private static let time = 0.45, slant: CGFloat = 0.17
    /// So that the picture never stays, whatever happens behind it.
    private var guardian: Task<Void, Never>?

    /// The screen of now stays on top. Nil without a window.
    init?() {
        guard let window = UIApplication.shared.connectedScenes.compactMap({ ($0 as? UIWindowScene)?.keyWindow }).first else { return nil }
        let format = UIGraphicsImageRendererFormat.preferred()
        format.opaque = true
        picture.contents = UIGraphicsImageRenderer(bounds: window.bounds, format: format).image { _ in window.drawHierarchy(in: window.bounds, afterScreenUpdates: false) }.cgImage
        picture.frame = window.bounds
        cover.frame = window.bounds
        cover.clipsToBounds = true
        cover.accessibilityElementsHidden = true
        cover.layer.addSublayer(picture)
        window.addSubview(cover)
        guardian = Task { [cover] in
            try? await Task.sleep(for: .seconds(3))
            if !Task.isCancelled { cover.removeFromSuperview() }
        }
    }

    func run(still: Bool) async {
        let size = cover.bounds.size, lean = size.height / 2 * Self.slant + 12, time = still ? 0.3 : Self.time
        if still {
            UIView.animate(withDuration: time, delay: 0, options: .curveEaseInOut) { self.cover.alpha = 0 }
        } else {
            // what is left of the edge, wide enough for every place of it
            func x(_ y: CGFloat) -> CGFloat { -(y - size.height / 2) * Self.slant }
            let top = CGPoint(x: x(-20), y: -20), low = CGPoint(x: x(size.height + 20), y: size.height + 20)
            hole.path = .polygon([CGPoint(x: -3 * size.width, y: top.y), top, low, CGPoint(x: -3 * size.width, y: low.y)])
            picture.mask = hole
            for (color, width) in [(Comic.ink, 16), (Comic.white, 9)] as [(Color, CGFloat)] {
                let line = CAShapeLayer()
                line.path = .polyline([top, low])
                line.strokeColor = UIColor(color).cgColor
                line.lineWidth = width
                edge.addSublayer(line)
            }
            cover.layer.addSublayer(edge)
            CATransaction.begin()
            CATransaction.setDisableActions(true)
            for layer in [hole, edge] {
                let move = CABasicAnimation(keyPath: "position.x")
                move.fromValue = size.width + lean
                move.toValue = -lean
                move.duration = time
                move.timingFunction = CAMediaTimingFunction(name: .easeOut)
                layer.position.x = -lean
                layer.add(move, forKey: "cut")
            }
            CATransaction.commit()
        }
        try? await Task.sleep(for: .seconds(time))
        end()
    }

    func end() {
        guardian?.cancel()
        cover.removeFromSuperview()
    }
}
