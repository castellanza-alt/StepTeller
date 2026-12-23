import SwiftUI

/// Full-screen page under a round back button (History, Settings): fixed sky, scrolling content.
struct SloPage<Content: View>: View {
    let title: String
    /// Piece of the page to bring to the middle (a field being written, above the keyboard).
    var showing: String?
    let onBack: () -> Void
    @ViewBuilder var content: () -> Content
    @Environment(\.slo) private var c
    @AccessibilityFocusState private var reading: Bool
    var body: some View {
        ScrollViewReader { reader in
        ScrollView {
            VStack(alignment: .leading, spacing: 0) {
                HStack(spacing: 12) {
                    RoundButton(symbol: "chevron.left", label: "Indietro", action: onBack)
                    Text(title).slo(30, .heavy, relativeTo: .largeTitle).foregroundStyle(c.onSky)
                        .lineLimit(title.contains(" ") ? 2 : 1).minimumScaleFactor(0.6)
                        .accessibilityAddTraits(.isHeader).accessibilityFocused($reading)
                }
                .padding(.top, 8)
                content()
            }
            .padding(.horizontal, 16).padding(.bottom, 32)
        }
        .task(id: showing) {
            guard let id = showing else { return }
            try? await Task.sleep(for: .seconds(0.35))       // the keyboard is up
            guard !Task.isCancelled else { return }
            withAnimation(.easeInOut(duration: 0.25)) { reader.scrollTo(id, anchor: .center) }
        }
        }
        .scrollIndicators(.hidden)
        .plainTopEdge()
        // under the status bar the page fades into the sky
        .mask {
            VStack(spacing: 0) {
                LinearGradient(colors: [.clear, .black], startPoint: .top, endPoint: .bottom).frame(height: 12)
                Color.black.ignoresSafeArea(edges: .bottom)
            }
        }
        .scrollDismissesKeyboard(.interactively)
        .background(c.sky.ignoresSafeArea())
        .accessibilityAction(.escape) { onBack() }
        .onAppear { reading = true }
    }
}

struct SectionTitle: View {
    let text: String
    init(_ text: String) { self.text = text }
    @Environment(\.slo) private var c
    var body: some View {
        Text(text).slo(20, .heavy, relativeTo: .title3).foregroundStyle(c.onSky)
            .accessibilityAddTraits(.isHeader)
            .padding(.top, 26).padding(.bottom, 10).padding(.leading, 4)
    }
}

private extension View {
    /// Without the blur iOS 26 puts under the status bar.
    @ViewBuilder func plainTopEdge() -> some View {
        if #available(iOS 26.0, *) { scrollEdgeEffectHidden(true, for: .top) } else { self }
    }
}
