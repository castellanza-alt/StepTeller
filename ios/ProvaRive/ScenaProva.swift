import CryptoKit
import RiveRuntime
import SwiftUI

/// Opens the test page (from the row in Settings or `-provaRive.apri 1`): it takes the place of the whole app, so nothing
/// else draws while it measures.
@MainActor
@Observable
final class ProvaRive {
    static let shared = ProvaRive()
    var aperta = UserDefaults.standard.bool(forKey: "provaRive.apri")
}

/// Slo's first launch in Rive: loads the file, starts from a screen, passes the commands (T-038). The names are those of
/// the state machine (`docs/design/T-037-primo-avvio/animato/LEGGIMI.md`, Designer): a new file with the same names just
/// replaces `primo-avvio.riv`.
@MainActor
@Observable
final class ScenaProva {
    static let nomeFile = "primo-avvio"
    static let macchina = "PrimoAvvio"
    /// How long each screen's animation lasts, in seconds (`regia_b.py`, TAGLI); after that it waits.
    static let durate = [8.65, 4.15, 7.7, 4.4, 5.2, 5.2, 5.7]
    /// At the end of its animation a screen blends into its waiting loop for 0.3 s, and **an «avanti» that falls in the
    /// blend is lost** (tried on b508181, same transitions in 90bb9fa: Rive changes state only when it is not already between two). Until the file
    /// allows it, the command waits for the blend to be over, with some margin.
    static let sfumatura = -0.2...0.6

    private(set) var rive: Rive?
    private(set) var errore: String?
    private(set) var schermata = 1
    /// Reduce Motion: every screen shown already finished, and still.
    var ridotta = false
    private(set) var inPausa = false
    var notte = false { didSet { if notte != oldValue { cambiaLuce() } } }
    /// Size and fingerprint of the file, to know from a screenshot which one was tried.
    private(set) var impronta = ""
    /// Milliseconds to open the file, and memory before opening it (MB).
    private(set) var apertura = 0.0
    private(set) var memoriaPrima = 0.0

    private var file: File?
    private var ingressi: ViewModelInstance?
    private var ferma: Task<Void, Never>?
    private var inizioSchermata = 0.0
    /// Restarts in order: one overtaken by a later one gives up.
    private var turno = 0

    func carica() async {
        guard file == nil, errore == nil else { return }
        do {
            guard let url = Bundle.main.url(forResource: Self.nomeFile, withExtension: "riv") else {
                errore = "\(Self.nomeFile).riv non è nell'app"
                return
            }
            let dati = try Data(contentsOf: url)
            let sigla = SHA256.hash(data: dati).prefix(4).map { String(format: "%02x", $0) }.joined()
            impronta = String(format: "%.2f MB · %@", Double(dati.count) / 1_000_000, sigla)
            memoriaPrima = Telefono.memoria
            let inizio = CACurrentMediaTime()
            let lavoro = try await Worker()
            file = try await File(source: .data(dati), worker: lavoro)
            apertura = (CACurrentMediaTime() - inizio) * 1000
        } catch {
            errore = "Rive non apre il file: \(error.localizedDescription)"
        }
    }

    /// Starts the scene again from `schermata` (the state machine reads it only at the start). The file stays open.
    func parti(da schermata: Int) async {
        guard let file else { return }
        turno += 1
        let mio = turno
        do {
            let tavola = try await file.createArtboard(Self.macchina)
            let ingressi = try await file.createViewModelInstance(.viewModelDefault(from: .artboardDefault(tavola)))
            ingressi.setValue(of: NumberProperty(path: "schermata"), to: Float(schermata))
            ingressi.setValue(of: BoolProperty(path: "notte"), to: notte)
            ingressi.setValue(of: BoolProperty(path: "interfaccia"), to: true)      // texts and buttons drawn in the file
            let macchina = try await tavola.createStateMachine(Self.macchina, binding: ingressi)
            let nuova = try await Rive(file: file, artboard: tavola, stateMachine: macchina, fit: .cover(alignment: .center))
            guard mio == turno, !Task.isCancelled else { return }
            self.ingressi = ingressi
            self.schermata = schermata
            inizioSchermata = CACurrentMediaTime()
            rive = nuova
            assesta()
        } catch {
            errore = "La scena non parte: \(error.localizedDescription)"
        }
    }

    func avanti() async {
        guard schermata < Self.durate.count, let ingressi else { return }
        if ridotta { await parti(da: schermata + 1); return }
        let trascorso = CACurrentMediaTime() - inizioSchermata - Self.durate[schermata - 1]
        if Self.sfumatura.contains(trascorso) {
            try? await Task.sleep(for: .seconds(Self.sfumatura.upperBound - trascorso))
            guard !Task.isCancelled, self.ingressi == ingressi else { return }        // restarted or left meanwhile
        }
        schermata += 1
        inizioSchermata = CACurrentMediaTime()
        ingressi.fire(trigger: TriggerProperty(path: "avanti"))
    }

    /// The reactions are only movement: with Reduce Motion there is none.
    func esulta() { if !ridotta { ingressi?.fire(trigger: TriggerProperty(path: "esulta")) } }
    func annuisce() { if !ridotta { ingressi?.fire(trigger: TriggerProperty(path: "annuisce")) } }

    private func cambiaLuce() {
        guard rive != nil else { return }
        if ridotta { Task { await parti(da: schermata) } } else { ingressi?.setValue(of: BoolProperty(path: "notte"), to: notte) }
    }

    /// Reduce Motion: jumps to the end of the screen's animation, draws it and stops (always the same pose, eyes open);
    /// otherwise lets it run.
    private func assesta() {
        ferma?.cancel()
        inPausa = false
        guard ridotta, let macchina = rive?.stateMachine else { return }
        for _ in 0..<Int((Self.durate[schermata - 1] + 0.4) * 10) { macchina.advance(by: 0.1) }
        ferma = Task {
            try? await Task.sleep(for: .milliseconds(300))      // a few frames, so the view shows the arrival
            if !Task.isCancelled { inPausa = true }
        }
    }
}
