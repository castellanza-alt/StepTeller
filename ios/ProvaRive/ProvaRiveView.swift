import RiveRuntime
import SwiftUI

/// Test page of T-038: Slo's animated first launch, live and full screen, with the measures on top. Only in the builds
/// made from `project-prova.yml`; its texts are in Italian, for William.
struct ProvaRiveView: View {
    let onClose: () -> Void

    @State private var scena = ScenaProva()
    @State private var misura = Misuratore()
    @State private var letture = Letture()
    @State private var giro: Giro?
    @State private var partenza = Date.distantPast
    @State private var riassunto: Riassunto?
    @State private var comandi = true
    /// What a tap started (next screen, restart): only one at a time, and none during a lap.
    @State private var manuale: Task<Void, Never>?
    @State private var lavoro: Task<Void, Never>?
    @Environment(\.accessibilityReduceMotion) private var riduci
    @Environment(\.scenePhase) private var fase

    /// What the box shows, read twice a second.
    struct Letture {
        var alSecondo = 0
        var tratto = Statistiche()
        var memoria = 0.0
        var massima = 0.0
    }
    struct Giro { var notte = false, schermata = 1 }

    var body: some View {
        ZStack(alignment: .top) {
            Color.black
            if let rive = scena.rive {
                RiveUIViewRepresentable(rive: rive)
                    .frameRate(.fps(Int(Statistiche.obiettivo)))
                    .paused(scena.inPausa)
                    .background(Aggancio(misura: misura))
                    .accessibilityLabel("Scena di Slo, schermata \(scena.schermata)")
            } else if let errore = scena.errore {
                Text(errore).font(.body.bold()).foregroundStyle(.white).padding(24)
                    .frame(maxHeight: .infinity)
            } else {
                ProgressView().tint(.white).frame(maxHeight: .infinity)
            }
        }
        .ignoresSafeArea()
        .overlay(alignment: .top) { if riassunto == nil { riquadro.padding(.top, 4) } }
        .overlay(alignment: .bottom) { if riassunto == nil { barra.padding(.bottom, 4) } }
        .overlay { if let riassunto { RiassuntoView(riassunto: riassunto) { self.riassunto = nil; riprova(da: 1) } } }
        .statusBarHidden()
        .task {
            UIApplication.shared.isIdleTimerDisabled = true
            scena.ridotta = riduci
            await scena.carica()
            await riparti(da: max(1, min(7, UserDefaults.standard.integer(forKey: "provaRive.schermata"))))
            if UserDefaults.standard.bool(forKey: "provaRive.giro") { avviaGiro() }
        }
        .task {
            while !Task.isCancelled {
                try? await Task.sleep(for: .milliseconds(500))
                let memoria = Telefono.memoria
                letture = Letture(alSecondo: misura.ultimoSecondo(), tratto: misura.attuale, memoria: memoria,
                                  massima: max(letture.massima, memoria))
            }
        }
        .onChange(of: riduci) { _, ora in
            fermaGiro()             // a lap over a still scene would look perfect
            scena.ridotta = ora
            riprova(da: scena.schermata)
        }
        .onChange(of: fase) { _, ora in
            // in the background nothing is drawn: a measure across it would be false
            if ora != .active { fermaGiro(); misura.ferma() } else if giro == nil, !riduci { misura.nuovoTratto() }
        }
        .onDisappear {
            lavoro?.cancel()
            manuale?.cancel()
            UIApplication.shared.isIdleTimerDisabled = false
        }
    }

    // MARK: measures

    private var riquadro: some View {
        VStack(alignment: .leading, spacing: 2) {
            if riduci {
                Text("RIDUCI MOVIMENTO: scena ferma").bold()
                Text("memoria \(letture.memoria, specifier: "%.0f") MB")
            } else {
                HStack(spacing: 12) {
                    Text("\(letture.alSecondo) al secondo").bold()
                    Text("persi \(letture.tratto.persi)")
                    Text("peggiore \(letture.tratto.peggiore, specifier: "%.0f") ms")
                }
                Text("media \(letture.tratto.alSecondo, specifier: "%.1f") · memoria \(letture.memoria, specifier: "%.0f") MB (max \(letture.massima, specifier: "%.0f"))")
            }
            if let giro {
                Text("GIRO: \(giro.notte ? "notte" : "giorno"), schermata \(giro.schermata) di 7. Non toccare.").bold()
            }
            if let avviso { Text(avviso).bold().foregroundStyle(.yellow) }
        }
        .font(.system(size: 13, design: .monospaced))
        .foregroundStyle(.white)
        .padding(.horizontal, 12).padding(.vertical, 8)
        .background(.black.opacity(0.78), in: RoundedRectangle(cornerRadius: 10))
        .accessibilityElement(children: .combine)
    }

    /// What makes the numbers not worth reading.
    private var avviso: String? {
        #if targetEnvironment(simulator)
        "SIMULATORE: non vale per l'iPhone"
        #else
        if Telefono.risparmio { "Risparmio energetico acceso: spegnilo" }
        else if misura.dalloSchermo == false { "Misura non dallo schermo" }
        else { nil }
        #endif
    }

    // MARK: commands

    @ViewBuilder private var barra: some View {
        if giro != nil {
            // it comes up under the finger: a double tap on «Giro di prova» must not stop what it started
            tasto("Ferma il giro") { if Date().timeIntervalSince(partenza) > 2 { fermaGiro() } }
        } else if !comandi {
            tasto("Comandi") { comandi = true }
        } else {
            VStack(spacing: 8) {
                HStack(spacing: 8) {
                    tasto(scena.schermata < 7 ? "Avanti" : "Da capo") {
                        if scena.schermata < 7 { passaAvanti() } else { riprova(da: 1) }
                    }
                    tasto("Esulta") { scena.esulta() }
                    tasto("Annuisce") { scena.annuisce() }
                    tasto(scena.notte ? "Giorno" : "Notte") { scena.notte.toggle() }
                }
                HStack(spacing: 8) {
                    Menu {
                        ForEach(1...7, id: \.self) { n in Button("Schermata \(n)") { riprova(da: n) } }
                    } label: { etichetta("Da: \(scena.schermata)") }
                    tasto("Giro di prova", forte: true) { avviaGiro() }.disabled(riduci || scena.rive == nil)
                    tasto("Nascondi") { comandi = false }
                    tasto("Esci") { onClose() }
                }
            }
            .padding(8)
            .background(.black.opacity(0.55), in: RoundedRectangle(cornerRadius: 14))
        }
    }

    private func tasto(_ testo: String, forte: Bool = false, _ azione: @escaping () -> Void) -> some View {
        Button(action: azione) { etichetta(testo, forte: forte) }
    }

    private func etichetta(_ testo: String, forte: Bool = false) -> some View {
        Text(testo).font(.system(size: 14, weight: .semibold)).lineLimit(1).fixedSize()
            .foregroundStyle(.white)
            .padding(.horizontal, 10).frame(minHeight: 44)
            .background(forte ? Color.red : Color.white.opacity(0.22), in: RoundedRectangle(cornerRadius: 10))
    }

    private func riprova(da schermata: Int) {
        manuale?.cancel()
        manuale = Task { await riparti(da: schermata) }
    }

    /// Starts from a screen. The restart itself is not measured: the last frames of the scene before and the first of the
    /// new one are left out (0.3 s). False if meanwhile something else took over.
    @discardableResult
    private func riparti(da schermata: Int) async -> Bool {
        misura.ferma()
        await scena.parti(da: schermata)
        try? await Task.sleep(for: .milliseconds(300))
        guard !Task.isCancelled else { return false }
        if !riduci { misura.nuovoTratto() }
        return true
    }

    private func passaAvanti() {
        manuale?.cancel()
        manuale = Task {
            await scena.avanti()
            if !riduci, !Task.isCancelled { misura.nuovoTratto() }
        }
    }

    // MARK: test lap

    /// The seven screens by day and by night, each for its whole length, one after the other as in the app, with the two
    /// reactions on the fifth: about 90 seconds, then the summary.
    private func avviaGiro() {
        guard giro == nil, !riduci else { return }
        partenza = Date()
        giro = Giro()               // at once: a second tap must not start another
        manuale?.cancel()
        riassunto = nil
        letture.massima = 0
        let caldoPrima = Telefono.calore
        lavoro = Task {
            var righe: [Riassunto.Riga] = []
            for notte in [false, true] {
                giro = Giro(notte: notte, schermata: 1)
                misura.ferma()
                scena.notte = notte
                guard await riparti(da: 1) else { return }
                for n in 1...7 {
                    if n > 1 {
                        await scena.avanti()
                        if Task.isCancelled { return }
                        righe.append(.init(schermata: n - 1, notte: notte, dati: misura.nuovoTratto()))
                    }
                    giro = Giro(notte: notte, schermata: n)
                    // at the moments of the video: on the fifth she cheers after 1.75 s and nods after 3.35 s
                    let pause = n == 5 ? [1.75, 1.6, ScenaProva.durate[4] - 3.35] : [ScenaProva.durate[n - 1]]
                    for (i, pausa) in pause.enumerated() {
                        try? await Task.sleep(for: .seconds(pausa))
                        if Task.isCancelled { return }
                        if n == 5, i == 0 { scena.esulta() }
                        if n == 5, i == 1 { scena.annuisce() }
                    }
                }
                righe.append(.init(schermata: 7, notte: notte, dati: misura.ferma()))
            }
            giro = nil
            riassunto = Riassunto(righe: righe, memoriaPrima: scena.memoriaPrima, memoria: Telefono.memoria,
                                  massima: max(letture.massima, Telefono.memoria), apertura: scena.apertura,
                                  impronta: scena.impronta, calore: "\(caldoPrima) → \(Telefono.calore)",
                                  risparmio: Telefono.risparmio, dalloSchermo: misura.dalloSchermo == true)
        }
    }

    private func fermaGiro() {
        guard giro != nil else { return }
        lavoro?.cancel()
        giro = nil
        misura.ferma()
        if !riduci { misura.nuovoTratto() }
    }
}

/// Finds the Rive view next to it and hooks the meter on its Metal layer, as soon as there is one.
private struct Aggancio: UIViewRepresentable {
    let misura: Misuratore

    func makeUIView(context: Context) -> Cercatore { Cercatore(misura: misura) }
    func updateUIView(_ vista: Cercatore, context: Context) { vista.cerca() }

    final class Cercatore: UIView {
        let misura: Misuratore
        private var ricerca: Task<Void, Never>?

        init(misura: Misuratore) {
            self.misura = misura
            super.init(frame: .zero)
            isUserInteractionEnabled = false
        }
        required init?(coder: NSCoder) { nil }

        override func didMoveToWindow() { cerca() }

        func cerca() {
            ricerca?.cancel()
            ricerca = Task { [weak self] in
                for _ in 0..<100 {                  // the Metal view is created a moment after the Rive one
                    guard let self, !Task.isCancelled else { return }
                    if let finestra = self.window, let rive = Self.rive(in: finestra), self.misura.aggancia(a: rive) { return }
                    try? await Task.sleep(for: .milliseconds(30))
                }
            }
        }

        private static func rive(in vista: UIView) -> UIView? {
            if vista is RiveUIView { return vista }
            for figlia in vista.subviews { if let trovata = rive(in: figlia) { return trovata } }
            return nil
        }
    }
}
