import StepTellerCore
import SwiftUI
import WidgetKit

/// Data shown by the widget: today's plan (nil = Health unavailable), streak and Jollies from the app,
/// unit chosen in the app (km or miles).
struct WidgetSnapshot {
    let plan: Plan?
    let streak: Int
    let jolly: Int
    let unit: DistanceUnit
}

/// Widget light: follows the system appearance.
struct WidgetThemed<Content: View>: View {
    @Environment(\.colorScheme) private var scheme
    @ViewBuilder var content: () -> Content
    var body: some View { content().environment(\.slo, scheme == .dark ? .night : .day) }
}

struct WidgetPaper: View {
    @Environment(\.colorScheme) private var scheme
    var body: some View { Rectangle().fill((scheme == .dark ? SloPalette.night : .day).sky) }
}

/// Slo on her road (T-039 §9), from home to the flag. Small and medium differ only in measures.
struct WidgetRoadView: View {
    let data: WidgetSnapshot
    let medium: Bool
    @Environment(\.slo) private var c

    var body: some View {
        GeometryReader { geo in
            let W = geo.size.width, H = geo.size.height
            let feet = H - 18, scale: CGFloat = medium ? 0.46 : 0.42
            let x = 34 + ((medium ? W - 58 : W - 54) - 34) * (data.plan?.progress ?? 0)
            let done = data.plan?.isDone ?? false
            ZStack(alignment: .topLeading) {
                c.meadow.frame(width: W, height: 18).offset(y: H - 18)
                ForEach(0..<Int(W / 94) + 1, id: \.self) { i in ScenePiece(name: "strada_giorni", x: CGFloat(i) * 94, feet: feet, z: 0.42) }
                Canvas { ctx, _ in
                    for i in 0..<max(0, Int((x - 16) / 9)) {
                        ctx.fill(Path(ellipseIn: CGRect(x: 1 + CGFloat(i) * 9, y: feet + (i % 2 == 1 ? -3 : 2) - 1.7, width: 6, height: 3.4)),
                                 with: .color(Color(uiColor: SloPalette.print)))
                    }
                }
                ScenePiece(name: done ? "gagliardetto_rosso" : "gagliardetto_bianco", x: W - 32, feet: feet - 2, z: 0.62)
                SloStill(pose: done ? .happy : .still, scale: scale).offset(x: x - 140 * scale, y: feet - 256 * scale)
                words.padding(EdgeInsets(top: 11, leading: 14, bottom: 0, trailing: 14)).frame(width: W, alignment: .topLeading)
            }
        }
        .accessibilityElement(children: .ignore)
        .accessibilityLabel(WidgetText.summary(data))
    }

    @ViewBuilder private var words: some View {
        if let p = data.plan {
            HStack(alignment: .top) {
                VStack(alignment: .leading, spacing: 0) {
                    HStack(alignment: .firstTextBaseline, spacing: 5) {
                        Text(LocalFormat.integer(p.steps)).font(.system(size: medium ? 32 : 27, weight: .heavy, design: .rounded)).monospacedDigit()
                        if !medium || p.steps < 10_000 { Text("passi").font(.system(size: 15, weight: .heavy, design: .rounded)) }
                    }
                    .foregroundStyle(c.onSky).lineLimit(1).minimumScaleFactor(medium ? 1 : 0.6)
                    Text(!medium && p.isDone ? "Bandierina presa!" : "su \(LocalFormat.integer(p.goal))")
                        .font(.system(size: medium ? 15 : 13, weight: .semibold, design: .rounded)).foregroundStyle(c.onSkyMuted).lineLimit(1)
                }
                if medium {
                    Spacer(minLength: 6)
                    Text(WidgetText.left(p)).font(.system(size: 15, weight: .bold, design: .rounded)).foregroundStyle(c.onSky)
                        .lineLimit(1).minimumScaleFactor(0.7).padding(.top, 4)
                }
            }
        } else {
            Text("Apri NEAT").font(.system(size: medium ? 24 : 20, weight: .heavy, design: .rounded)).foregroundStyle(c.onSky)
        }
    }
}

// MARK: - Lock screen (monochrome)

struct LockCircular: View {
    let plan: Plan?
    var body: some View {
        ZStack {
            AccessoryWidgetBackground()
            Circle().inset(by: 3.5).stroke(Color.white.opacity(0.35), lineWidth: 7)
            Circle().inset(by: 3.5).trim(from: 0, to: min(1, plan?.progress ?? 0))
                .stroke(Color.white, style: StrokeStyle(lineWidth: 7, lineCap: .round)).rotationEffect(.degrees(-90)).widgetAccentable()
            Text(WidgetText.compactSteps(plan)).font(.system(size: 19, weight: .heavy, design: .rounded)).monospacedDigit()
                .lineLimit(1).minimumScaleFactor(0.5).padding(.horizontal, 9)
        }
        .foregroundStyle(.white)
        .accessibilityElement(children: .ignore)
        .accessibilityLabel(plan.map { L10n.format("w.vo.steps", table: L10n.widget, LocalFormat.integer($0.steps), LocalFormat.integer($0.goal)) }
                            ?? L10n.text("w.vo.none.short", table: L10n.widget))
    }
}

struct LockRectangular: View {
    let data: WidgetSnapshot
    var body: some View {
        VStack(alignment: .leading, spacing: 0) {
            if let p = data.plan {
                Text("\(LocalFormat.integer(p.steps)) passi").font(.system(size: 24, weight: .heavy, design: .rounded)).monospacedDigit()
                    .lineLimit(1).minimumScaleFactor(0.6).widgetAccentable()
                Text(WidgetText.left(p)).font(.system(size: 15, weight: .semibold, design: .rounded)).lineLimit(1).minimumScaleFactor(0.7)
                GeometryReader { g in
                    Capsule().fill(Color.white.opacity(0.3))
                        .overlay(alignment: .leading) { Capsule().fill(Color.white).frame(width: max(9, g.size.width * p.progress)).widgetAccentable() }
                }
                .frame(height: 9).padding(.top, 5)
            } else {
                Text("Apri NEAT").font(.system(size: 20, weight: .heavy, design: .rounded))
            }
        }
        .frame(maxWidth: .infinity, alignment: .leading)
        .foregroundStyle(.white)
        .accessibilityElement(children: .ignore)
        .accessibilityLabel(WidgetText.summary(data))
    }
}

enum WidgetText {
    static func left(_ p: Plan) -> String { p.isDone ? "Bandierina presa!" : "\(LocalFormat.integer(p.minutes)) min alla bandierina" }

    /// Compact steps for the lock-screen circle: from 10.000 up «10,4K» (suffix from the catalog).
    static func compactSteps(_ plan: Plan?) -> String {
        guard let s = plan?.steps else { return "—" }
        return s >= 10_000 ? LocalFormat.number(Double(s) / 1000, decimals: 1) + L10n.text("w.thousands", table: L10n.widget)
                           : LocalFormat.integer(s)
    }

    /// Whole VoiceOver sentence.
    static func summary(_ d: WidgetSnapshot) -> String {
        guard let p = d.plan else { return "Apri NEAT per vedere i passi di oggi" }
        let start = "\(LocalFormat.integer(p.steps)) passi su \(LocalFormat.integer(p.goal))"
        return "\(start), \(p.isDone ? "bandierina presa" : "\(p.minutes) minuti alla bandierina"). Serie: \(SloVoice.days(d.streak)), Jolly \(d.jolly)."
    }
}
