import StepTellerCore
import SwiftUI
import UniformTypeIdentifiers

/// Settings (T-039 §7), full screen: the reader, goal, pace, notifications, theme, units, streak and Jolly, backup, links.
struct SettingsView: View {
    let onBack: () -> Void
    let onReplayIntro: () -> Void

    @Environment(StepsStore.self) private var store
    @Environment(\.slo) private var c
    @Environment(\.dynamicTypeSize) private var type
    @Environment(\.accessibilityReduceMotion) private var still
    @AppStorage(ThemeMode.storageKey) private var themeMode = ThemeMode.system.rawValue
    @FocusState private var goalFocused: Bool
    @FocusState private var nameFocused: Bool
    @State private var name = ""
    @State private var showRules = false
    @State private var showImporter = false
    /// Backup read from the file, waiting for the confirmation.
    @State private var pendingBackup: BackupFile?
    /// Outcome of the import shown in an alert.
    @State private var importMessage: String?

    var body: some View {
        @Bindable var store = store
        SloPage(title: L10n.text("set.title"), art: "impostazioni", picture: 138, plate: 60, start: 128, showing: goalFocused ? "goal" : nil, onBack: leave) { width in
            ComicCanvas(area: CGRect(x: 0, y: 100, width: width, height: 60), u: 1) { [page = c.page] in $0.pageEdge(page, width: width) }
        } content: {
            comingSection

            SectionTitle(L10n.text("set.you"))
            row(L10n.text("set.name")) {
                TextField("", text: $name, prompt: Text(L10n.text("set.name.field")).foregroundColor(c.muted))
                    .environment(\.colorScheme, c.colorScheme)       // the keyboard with the light of the page, not with the clock
                    .slo(17, .bold).foregroundStyle(c.ink).tint(c.redText)
                    .multilineTextAlignment(type.isAccessibilitySize ? .leading : .trailing)
                    .textContentType(.givenName).textInputAutocapitalization(.words).autocorrectionDisabled()
                    .submitLabel(.done).focused($nameFocused)
                    .accessibilityLabel(L10n.plain("set.name"))
            }
            .contentShape(Rectangle()).onTapGesture { nameFocused = true }
            .paperCard()
            if L10n.addressMatters {
                Text(L10n.text("set.address")).slo(16, .bold, relativeTo: .callout).foregroundStyle(c.onSky)
                    .padding(.top, 15).padding(.bottom, 8).padding(.leading, 4)
                VStack(spacing: 0) {
                    address(.feminine, L10n.text("set.address.f"))
                    DashedLine()
                    address(.masculine, L10n.text("set.address.m"))
                    DashedLine()
                    address(.neutral, L10n.text("set.address.n"))
                }
                .paperCard()
            }
            note(L10n.text("set.you.note"))

            SectionTitle(L10n.text("set.goal.section"))
            SloStepper(minus: L10n.text("goal.minus.vo"), plus: L10n.text("goal.plus.vo"),
                       step: { store.goal = min(max(100_000, store.goal), max(500, store.goal + $0 * 500)) }) {
                VStack(spacing: 0) {
                    NumberField(value: store.goal, alignment: .center, onEdit: { store.goal = $0 }, isFocused: $goalFocused)
                        .anton(42).foregroundStyle(c.ink).tint(c.redText)
                        .minimumScaleFactor(0.7)
                        .accessibilityLabel(L10n.plain("goal.field.vo"))
                    Text(L10n.text("goal.unit")).slo(14, .bold, relativeTo: .footnote).foregroundStyle(c.muted)
                }
            }
            .paperCard().id("goal")
            note(L10n.text("set.goal.note"))

            SectionTitle(L10n.text("set.pace"))
            SloStepper(minus: L10n.text("set.pace.slower.vo"), plus: L10n.text("set.pace.faster.vo"), step: changeSpeed) {
                VStack(spacing: 0) {
                    Text(speedText).anton(42).foregroundStyle(c.ink).lineLimit(1).minimumScaleFactor(0.7)
                    Text(L10n.text(store.unit == .miles ? "home.speed.unit.mi" : "home.speed.unit")).slo(14, .bold, relativeTo: .footnote).foregroundStyle(c.muted)
                }
                .accessibilityElement(children: .combine)
            }
            .paperCard()
            note(L10n.text("set.pace.note"))

            SectionTitle(L10n.text("set.reminder.section"))
            VStack(spacing: 0) {
                toggle(L10n.text("reminder.toggle"), $store.reminderEnabled)
                DashedLine()
                row(L10n.text("reminder.time")) {
                    DatePicker(L10n.text("reminder.time"), selection: .reminderTime($store.reminderMinutes), displayedComponents: .hourAndMinute)
                        .labelsHidden().tint(c.redText).environment(\.colorScheme, .light)
                        .background(RoundedRectangle(cornerRadius: 8, style: .continuous).fill(c.empty))
                }
                .disabled(!store.reminderEnabled).opacity(store.reminderEnabled ? 1 : 0.4)
            }
            .paperCard()
            note(L10n.text("set.reminder.note"))
            toggle(L10n.text("set.notify.toggle"), $store.eventNotificationsOn).paperCard().padding(.top, 12)
            note(L10n.text("set.notify.note"))

            SectionTitle(L10n.text("set.theme.section"))
            SloTabs(items: ThemeMode.allCases.map { ($0.rawValue, $0.label) }, selection: $themeMode)
            note(L10n.text("set.theme.sky"))

            SectionTitle(L10n.text("set.units.section"))
            SloTabs(items: [(UnitPreference.automatic, L10n.text("set.units.auto")), (.kilometers, L10n.text("set.units.km")),
                            (.miles, L10n.text("set.units.mi"))], selection: $store.unitPreference)
            note(L10n.text("set.units.note"))

            SectionTitle(L10n.text("set.streak.section"))
            VStack(spacing: 0) {
                // «1 de diciembre de 2026 · 3 Comodines» is wider than the row: there the month is written short.
                ViewThatFits(in: .horizontal) {
                    started(Self.date)
                    started(Self.shortDate)
                }
                .accessibilityElement(children: .combine)
                DashedLine()
                Button { Haptic.light(); withAnimation(.easeInOut(duration: still ? 0.2 : 0.25)) { showRules.toggle() } } label: {
                    link(L10n.text("set.streak.how"), showRules ? Sign.up : Sign.down)
                }
                .buttonStyle(.plain)
                .accessibilityValue(L10n.plain(showRules ? "set.open.vo" : "set.closed.vo"))
                if showRules {
                    VStack(alignment: .leading, spacing: 8) {
                        ForEach(Self.rules, id: \.self) { rule in
                            HStack(alignment: .firstTextBaseline, spacing: 9) {
                                RuleMark().fill(c.redText).frame(width: 8, height: 8).accessibilityHidden(true)
                                WholeText(rule, 15, .medium, relativeTo: .subheadline).foregroundStyle(c.ink)
                            }
                        }
                    }
                    .frame(maxWidth: .infinity, alignment: .leading)
                    .padding(.horizontal, 15).padding(.top, 4).padding(.bottom, 14)
                    .transition(.opacity)
                }
            }
            .paperCard()

            SectionTitle(L10n.text("set.backup.section"))
            VStack(spacing: 0) {
                ShareLink(item: BackupExport(file: store.makeBackup()), preview: SharePreview(L10n.text("set.backup.export"))) {
                    link(L10n.text("set.backup.export"), Sign.share)
                }
                .buttonStyle(.plain)
                DashedLine()
                Button { endEditing(); showImporter = true } label: { link(L10n.text("set.backup.import"), Sign.take) }
                    .buttonStyle(.plain)
            }
            .paperCard()
            note(L10n.text("set.backup.note"))

            SectionTitle(L10n.text("set.info.section"))
            VStack(spacing: 0) {
                Link(destination: Self.privacyURL) { link(L10n.text("set.info.privacy"), Sign.out) }.buttonStyle(.plain)
                DashedLine()
                Link(destination: Self.supportURL) { link(L10n.text("set.info.support"), Sign.out) }.buttonStyle(.plain)
                DashedLine()
                Button { endEditing(); onReplayIntro() } label: { link(L10n.text("set.info.slo"), Sign.right) }.buttonStyle(.plain)
            }
            .paperCard()
            note(L10n.text(Phrase("set.version", .text(Bundle.main.object(forInfoDictionaryKey: "CFBundleShortVersionString") as? String ?? "—"))))
        }
        .onAppear { name = store.userName ?? "" }
        .onChange(of: name) { _, new in
            let clean = SloVoice.cleanName(new)
            if clean != store.userName { store.userName = clean }
        }
        .onChange(of: nameFocused) { _, now in if !now { name = store.userName ?? "" } }
        // a paper button of ours over the keyboard: the system's is glass, red on the night's blue
        .safeAreaInset(edge: .bottom, spacing: 0) {
            if goalFocused || nameFocused {
                RedButton(L10n.text("set.done"), height: 44, secondary: true) { endEditing() }.frame(width: 150)
                    .frame(maxWidth: .infinity, alignment: .trailing).padding(.horizontal, 16).padding(.vertical, 8)
            }
        }
        .fileImporter(isPresented: $showImporter, allowedContentTypes: [.json]) { readBackup($0) }
        .alert(L10n.text("set.backup.confirm.title"), isPresented: Binding(get: { pendingBackup != nil }, set: { if !$0 { pendingBackup = nil } }),
               presenting: pendingBackup) { file in
            Button(L10n.text("common.cancel"), role: .cancel) {}
            Button(L10n.text("set.backup.confirm.ok")) {
                store.importBackup(file)
                importMessage = L10n.text("set.backup.done")
            }
        } message: { file in
            Text(L10n.text(Phrase("set.backup.confirm.body", .text(Self.date.string(from: file.exportedAt)))))
        }
        .alert(importMessage ?? "", isPresented: Binding(get: { importMessage != nil }, set: { if !$0 { importMessage = nil } })) {
            Button(L10n.text("set.backup.ok"), role: .cancel) {}
        }
    }

    // MARK: pieces

    /// What is coming, before its day (T-082), in Italian or else in English. Nothing is listed in the store's app, nor when nothing is left.
    @ViewBuilder private var comingSection: some View {
        let now = AppClock.now(), language = L10n.language, items = store.coming.items(now, calendar: .current)
        if !items.isEmpty {
            let choice = store.coming.choice(now, language: language, calendar: .current)
            SectionTitle(Coming.title(language))
            VStack(spacing: 0) {
                toggle(Coming.toggle(language), Binding(get: { store.coming.isOn }, set: { on in
                    withAnimation(.easeInOut(duration: still ? 0.2 : 0.25)) { store.changeComing { $0.turn(on) } }
                }))
                if store.coming.isOn {
                    if items.count > 1 {
                        ForEach(items) { item in
                            DashedLine()
                            ChoiceRow(title: item.title(language), detail: item.when(language), on: item == choice) { store.changeComing { $0.choose(item) } }
                        }
                    } else if let item = items.first {
                        DashedLine()
                        VStack(alignment: .leading, spacing: 0) {
                            WholeText(item.title(language), 17, .semibold).foregroundStyle(c.ink)
                            WholeText(item.when(language), 14, .medium, relativeTo: .footnote).foregroundStyle(c.muted)
                        }
                        .multilineTextAlignment(.leading).accessibilityElement(children: .combine)
                        .padding(.horizontal, 15).padding(.vertical, 6)
                        .frame(maxWidth: .infinity, minHeight: 51, alignment: .leading).fixedSize(horizontal: false, vertical: true)
                    }
                }
            }
            .paperCard()
        }
    }

    private func row<Value: View>(_ title: String, @ViewBuilder value: () -> Value) -> some View {
        let layout = type.isAccessibilitySize ? AnyLayout(VStackLayout(alignment: .leading, spacing: 4)) : AnyLayout(HStackLayout(spacing: 12))
        return layout {
            Text(title).slo(17, .semibold).foregroundStyle(c.ink)
            if !type.isAccessibilitySize { Spacer(minLength: 0) }
            value()
        }
        .padding(.horizontal, 15).padding(.vertical, 8)
        .frame(maxWidth: .infinity, minHeight: 51, alignment: .leading)
        .fixedSize(horizontal: false, vertical: true)
    }

    private func started(_ date: DateFormatter) -> some View {
        row(L10n.text("set.streak.started")) {
            Text(L10n.text(Phrase("set.streak.startValue", .text(date.string(from: store.history.streakStart)), .number(HistoryStore.initialJolly))))
                .slo(17, .semibold).foregroundStyle(c.muted).fixedSize(horizontal: false, vertical: true)
        }
    }

    private func link(_ title: String, _ sign: String) -> some View {
        HStack {
            WholeText(title, 17, .semibold).multilineTextAlignment(.leading)
            Spacer()
            Sign(drawing: sign).ink().frame(width: 20, height: 20)
        }
        .foregroundStyle(c.ink)
        .padding(.horizontal, 15).padding(.vertical, 8).frame(minHeight: 51).fixedSize(horizontal: false, vertical: true).contentShape(Rectangle())
    }

    private func toggle(_ title: String, _ on: Binding<Bool>) -> some View {
        Toggle(isOn: on) { WholeText(title, 17, .semibold).multilineTextAlignment(.leading).foregroundStyle(c.ink) }
            .toggleStyle(SloToggle()).padding(.horizontal, 15).padding(.vertical, 8).frame(minHeight: 51).fixedSize(horizontal: false, vertical: true)
    }

    private func address(_ value: Address, _ title: String) -> some View {
        ChoiceRow(title: title, on: store.address == value) { store.address = value }
    }

    private func note(_ text: String) -> some View {
        WholeText(text, 14, .medium, relativeTo: .footnote).foregroundStyle(c.onSkyMuted)
            .padding(.top, 9).padding(.horizontal, 4)
    }

    // MARK: actions

    private var speedText: String {
        let v = store.unit.snap(store.unit.value(fromKm: store.speed))
        return LocalFormat.number(v, decimals: v == v.rounded() ? 0 : 1)
    }

    private func changeSpeed(_ direction: Int) {
        let u = store.unit
        let v = min(u.maxSpeed, max(u.minSpeed, u.snap(u.value(fromKm: store.speed)) + Double(direction) * u.step))
        let new = u.km(fromValue: v)
        if abs(new - store.speed) > 1e-9 { store.speed = new }
    }

    private func endEditing() { goalFocused = false; nameFocused = false }
    private func leave() { endEditing(); onBack() }

    /// Reads the chosen file (outside the app's sandbox: security-scoped access) and asks for confirmation.
    private func readBackup(_ result: Result<URL, Error>) {
        guard case let .success(url) = result else { return }
        let scoped = url.startAccessingSecurityScopedResource()
        defer { if scoped { url.stopAccessingSecurityScopedResource() } }
        do {
            pendingBackup = try BackupFile.decode(Data(contentsOf: url))
        } catch BackupFile.ReadError.newerVersion {
            importMessage = L10n.text("set.backup.error.newer")
        } catch {
            importMessage = L10n.text("set.backup.error")
        }
    }

    private static let rules = ["set.rules.1", "set.rules.2", "set.rules.3", "set.rules.4", "set.rules.5"].map { L10n.text($0) }
    private static let date = dateFormat("dMMMMyyyy"), shortDate = dateFormat("dMMMyyyy")
    private static func dateFormat(_ template: String) -> DateFormatter {
        let f = DateFormatter()
        f.locale = .current
        f.setLocalizedDateFormatFromTemplate(template)
        return f
    }
    private static let privacyURL = URL(string: "https://castellanza-alt.github.io/StepTeller/neat/privacy/")!
    private static let supportURL = URL(string: "https://castellanza-alt.github.io/StepTeller/neat/supporto/")!
}

/// The red mark of a rule, four crooked corners.
private struct RuleMark: Shape {
    func path(in r: CGRect) -> Path { Path(CGPath.drawing("M1,1 L7,0 L7,7 L0,7 Z")).offsetBy(dx: r.minX, dy: r.minY) }
}

/// Backup file for the share sheet (Save to Files, AirDrop, Mail…): `NEAT-backup-2026-10-22.json`.
private struct BackupExport: Transferable {
    let file: BackupFile

    static var transferRepresentation: some TransferRepresentation {
        FileRepresentation(exportedContentType: .json) { item in
            let url = FileManager.default.temporaryDirectory.appendingPathComponent(item.fileName)
            try item.file.encoded().write(to: url, options: .atomic)
            return SentTransferredFile(url)
        }
    }

    private var fileName: String {
        let f = DateFormatter()
        f.locale = Locale(identifier: "en_US_POSIX")
        f.dateFormat = "yyyy-MM-dd"
        return "NEAT-backup-\(f.string(from: file.exportedAt)).json"
    }
}
