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
            SectionTitle("Tu")
            row("Come ti chiami") {
                TextField("", text: $name, prompt: Text("Il tuo nome").foregroundColor(c.muted))
                    .environment(\.colorScheme, c.colorScheme)       // the keyboard with the light of the page, not with the clock
                    .slo(17, .bold).foregroundStyle(c.ink).tint(c.redText)
                    .multilineTextAlignment(type.isAccessibilitySize ? .leading : .trailing)
                    .textContentType(.givenName).textInputAutocapitalization(.words).autocorrectionDisabled()
                    .submitLabel(.done).focused($nameFocused)
                    .accessibilityLabel("Come ti chiami")
            }
            .contentShape(Rectangle()).onTapGesture { nameFocused = true }
            .paperCard()
            Text("Come mi rivolgo a te").slo(16, .bold, relativeTo: .callout).foregroundStyle(c.onSky)
                .padding(.top, 15).padding(.bottom, 8).padding(.leading, 4)
            VStack(spacing: 0) {
                address(.feminine, "Al femminile")
                DashedLine()
                address(.masculine, "Al maschile")
                DashedLine()
                address(.neutral, "Senza genere")
            }
            .paperCard()
            note("Restano su questo iPhone.")

            SectionTitle(L10n.text("set.goal.section"))
            SloStepper(minus: L10n.text("goal.minus.vo"), plus: L10n.text("goal.plus.vo"),
                       step: { store.goal = min(max(100_000, store.goal), max(500, store.goal + $0 * 500)) }) {
                VStack(spacing: 0) {
                    NumberField(value: store.goal, alignment: .center, onEdit: { store.goal = $0 }, isFocused: $goalFocused)
                        .anton(42).foregroundStyle(c.ink).tint(c.redText)
                        .minimumScaleFactor(0.7)
                        .accessibilityLabel(L10n.text("goal.field.vo"))
                    Text(L10n.text("goal.unit")).slo(14, .bold, relativeTo: .footnote).foregroundStyle(c.muted)
                }
            }
            .paperCard().id("goal")
            note("Vale da oggi. I giorni passati restano valutati con l'obiettivo che avevi allora, quindi la serie non cambia.")

            SectionTitle("Passo per contare i minuti")
            SloStepper(minus: "Più piano", plus: "Più veloce", step: changeSpeed) {
                VStack(spacing: 0) {
                    Text(speedText).anton(42).foregroundStyle(c.ink).lineLimit(1).minimumScaleFactor(0.7)
                    Text(store.unit == .miles ? "mph" : "km/h").slo(14, .bold, relativeTo: .footnote).foregroundStyle(c.muted)
                }
                .accessibilityElement(children: .combine)
            }
            .paperCard()
            note("Serve a dirti quanti minuti mancano.")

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
            note("Se l'obiettivo non è chiuso: i minuti che ti servono e, se serve, un avviso sulla serie o sul Jolly.")
            toggle(L10n.text("set.notify.toggle"), $store.eventNotificationsOn).paperCard().padding(.top, 12)
            note(L10n.text("set.notify.note"))

            SectionTitle(L10n.text("set.theme.section"))
            SloTabs(items: ThemeMode.allCases.map { ($0.rawValue, $0.label) }, selection: $themeMode)
            note("Sistema: il cielo segue l'ora vera, e resta notte se il telefono è in aspetto scuro. Orario: giorno dalle 7 alle 19. Giorno e Notte restano fissi.")

            SectionTitle(L10n.text("set.units.section"))
            SloTabs(items: [(UnitPreference.automatic, L10n.text("set.units.auto")), (.kilometers, L10n.text("set.units.km")),
                            (.miles, L10n.text("set.units.mi"))], selection: $store.unitPreference)
            note(L10n.text("set.units.note"))

            SectionTitle("Serie e Jolly")
            VStack(spacing: 0) {
                row(L10n.text("set.streak.started")) {
                    Text(L10n.format("set.streak.startValue", Self.date.string(from: store.history.streakStart), "\(HistoryStore.initialJolly)"))
                        .slo(17, .semibold).foregroundStyle(c.muted)
                }
                .accessibilityElement(children: .combine)
                DashedLine()
                Button { Haptic.light(); withAnimation(.easeInOut(duration: still ? 0.2 : 0.25)) { showRules.toggle() } } label: {
                    link(L10n.text("set.streak.how"), showRules ? Sign.up : Sign.down)
                }
                .buttonStyle(.plain)
                .accessibilityValue(showRules ? "aperto" : "chiuso")
                if showRules {
                    VStack(alignment: .leading, spacing: 8) {
                        ForEach(Self.rules, id: \.self) { rule in
                            HStack(alignment: .firstTextBaseline, spacing: 9) {
                                RuleMark().fill(c.redText).frame(width: 8, height: 8).accessibilityHidden(true)
                                Text(rule).slo(15, .medium, relativeTo: .subheadline).foregroundStyle(c.ink)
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
            note("Un file con inizio della serie, storico degli obiettivi e impostazioni, da salvare dove vuoi. I passi non ci sono: restano in Salute. Se usi iCloud, una copia si salva anche lì da sola.")

            SectionTitle(L10n.text("set.info.section"))
            VStack(spacing: 0) {
                Link(destination: Self.privacyURL) { link(L10n.text("set.info.privacy"), Sign.out) }.buttonStyle(.plain)
                DashedLine()
                Link(destination: Self.supportURL) { link(L10n.text("set.info.support"), Sign.out) }.buttonStyle(.plain)
                DashedLine()
                Button { endEditing(); onReplayIntro() } label: { link("Rivedi la presentazione di Slo", Sign.right) }.buttonStyle(.plain)
            }
            .paperCard()
            note(L10n.format("set.version", Bundle.main.object(forInfoDictionaryKey: "CFBundleShortVersionString") as? String ?? "—"))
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
            Text("Obiettivi e impostazioni verranno sostituiti con quelli del backup (\(Self.date.string(from: file.exportedAt))). La serie non si accorcia.")
        }
        .alert(importMessage ?? "", isPresented: Binding(get: { importMessage != nil }, set: { if !$0 { importMessage = nil } })) {
            Button(L10n.text("set.backup.ok"), role: .cancel) {}
        }
    }

    // MARK: pieces

    private func row<Value: View>(_ title: String, @ViewBuilder value: () -> Value) -> some View {
        let layout = type.isAccessibilitySize ? AnyLayout(VStackLayout(alignment: .leading, spacing: 4)) : AnyLayout(HStackLayout(spacing: 12))
        return layout {
            Text(title).slo(17, .semibold).foregroundStyle(c.ink)
            if !type.isAccessibilitySize { Spacer(minLength: 0) }
            value()
        }
        .padding(.horizontal, 15).padding(.vertical, 8)
        .frame(maxWidth: .infinity, minHeight: 51, alignment: .leading)
    }

    private func link(_ title: String, _ sign: String) -> some View {
        HStack {
            Text(title).slo(17, .semibold).multilineTextAlignment(.leading)
            Spacer()
            Sign(drawing: sign).ink().frame(width: 20, height: 20)
        }
        .foregroundStyle(c.ink)
        .padding(.horizontal, 15).padding(.vertical, 8).frame(minHeight: 51).contentShape(Rectangle())
    }

    private func toggle(_ title: String, _ on: Binding<Bool>) -> some View {
        Toggle(isOn: on) { Text(title).slo(17, .semibold).foregroundStyle(c.ink) }
            .toggleStyle(SloToggle()).padding(.horizontal, 15).padding(.vertical, 8).frame(minHeight: 51)
    }

    private func address(_ value: Address, _ title: String) -> some View {
        ChoiceRow(title: title, on: store.address == value) { store.address = value }
    }

    private func note(_ text: String) -> some View {
        Text(text).slo(14, .medium, relativeTo: .footnote).foregroundStyle(c.onSkyMuted).fixedSize(horizontal: false, vertical: true)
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

    private static let rules = [
        "Un giorno è riuscito se i passi raggiungono l'obiettivo di quel giorno. Oggi non rompe mai la serie.",
        "Ogni 15 giorni riusciti di fila matura 1 Jolly (nessun limite).",
        "Se manchi un giorno, un Jolly salva la serie da solo: la serie resta, non aumenta e il conto verso il prossimo Jolly riparte da 0.",
        "Senza Jolly, un giorno mancato azzera la serie. Il record resta.",
        "Nessun Jolly viene speso se la serie è a 0.",
    ]
    private static let date: DateFormatter = {
        let f = DateFormatter()
        f.locale = .current
        f.setLocalizedDateFormatFromTemplate("dMMMMyyyy")
        return f
    }()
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
