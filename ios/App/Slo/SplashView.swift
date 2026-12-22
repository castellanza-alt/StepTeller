import SwiftUI

/// Opening (T-039 §10), at a cold launch only: over the Home's own sky the four letters of NEAT fall, then jump away while
/// Slo comes in. 1.6 s in all; a tap skips it.
struct SplashView: View {
    /// The letters leave: the Home comes in underneath.
    let onLeave: () -> Void
    let onEnd: () -> Void
    @Environment(\.slo) private var c
    @Environment(\.accessibilityReduceMotion) private var still
    @State private var fallen = [false, false, false, false]
    @State private var gone = false
    @State private var over = false
    @State private var launchColour = 1.0

    var body: some View {
        GeometryReader { geo in
            // iOS's launch colour follows the phone, the sky the hour: one fades into the other
            Color("LaunchBackground").ignoresSafeArea().opacity(launchColour)
            let k = geo.size.width / 393
            let H = geo.size.height + geo.safeAreaInsets.top + geo.safeAreaInsets.bottom
            let y = H - max(geo.safeAreaInsets.bottom, 12) - (178 + 69) * k - geo.safeAreaInsets.top      // standing on the road
            ForEach(0..<4, id: \.self) { i in
                if let tile = WorldArt.image("tessere/\(["N", "E", "A", "T"][i])_\(c.light.rawValue).webp") {
                    Image(uiImage: tile).resizable().scaledToFit().frame(width: 100 * k)
                        .rotationEffect(.degrees(gone ? 24 : 0))
                        .position(x: [66, 152.5, 239, 325.5][i] * k + (gone && !still ? geo.size.width * 1.3 : 0),
                                  y: y - (gone && !still ? 60 : 0) - (fallen[i] || still ? 0 : y + geo.safeAreaInsets.top + 110 * k))
                        .opacity(still ? (fallen[i] && !gone ? 1 : 0) : 1)
                }
            }
        }
        .contentShape(Rectangle())
        .onTapGesture { finish() }
        .accessibilityElement(children: .ignore).accessibilityLabel("NEAT")
        .task {
            withAnimation(.easeOut(duration: 0.25)) { launchColour = 0 }
            for i in 0..<4 {
                withAnimation(still ? .easeOut(duration: 0.15) : .spring(duration: 0.35, bounce: 0.32).delay(0.12 + Double(i) * 0.08)) { fallen[i] = true }
            }
            try? await Task.sleep(for: .seconds(still ? 0.4 : 1.1))
            guard !over else { return }
            onLeave()
            withAnimation(still ? .easeOut(duration: 0.2) : .easeIn(duration: 0.4)) { gone = true }
            try? await Task.sleep(for: .seconds(still ? 0.2 : 0.45))
            finish()
        }
    }

    private func finish() {
        guard !over else { return }
        over = true
        onLeave()
        onEnd()
    }

    /// At every cold launch, except (Debug) over the test screens; `-stepteller.skipSplash 1|0` decides.
    static func atLaunch() -> Bool {
        #if DEBUG
        let d = UserDefaults.standard
        if d.object(forKey: "stepteller.skipSplash") != nil { return !d.bool(forKey: "stepteller.skipSplash") }
        if ProcessInfo.processInfo.arguments.contains(where: { $0.hasPrefix("-stepteller.debug") }) { return false }
        #endif
        return true
    }
}
