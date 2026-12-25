import SwiftUI

/// Result of a test lap: everything William's screenshot must say.
struct Riassunto {
    struct Riga: Identifiable {
        let schermata: Int
        let notte: Bool
        let dati: Statistiche
        var id: String { "\(schermata)\(notte)" }
    }
    let righe: [Riga]
    let memoriaPrima: Double
    let memoria: Double
    let massima: Double
    let apertura: Double
    let impronta: String
    let calore: String
    let risparmio: Bool
    let dalloSchermo: Bool

    var totale: Statistiche { righe.map(\.dati).reduce(Statistiche(), +) }
}

struct RiassuntoView: View {
    let riassunto: Riassunto
    let onClose: () -> Void

    var body: some View {
        let t = riassunto.totale
        VStack(alignment: .leading, spacing: 10) {
            Text("Prova di Slo: risultato").font(.system(size: 20, weight: .bold))
            VStack(alignment: .leading, spacing: 2) {
                Text("\(t.alSecondo, specifier: "%.1f") fotogrammi al secondo").font(.system(size: 24, weight: .heavy))
                    .lineLimit(1).minimumScaleFactor(0.7)
                Text("persi \(t.persi) su \(t.dovuti) (\(t.percentualePersi, specifier: "%.1f")%) · peggiore \(t.peggiore, specifier: "%.0f") ms")
                    .font(.system(size: 15))
            }
            Grid(alignment: .trailing, horizontalSpacing: 12, verticalSpacing: 3) {
                GridRow { Text("scherm.").gridColumnAlignment(.leading); Text("al sec."); Text("persi"); Text("tardi"); Text("peggiore") }.bold()
                ForEach(riassunto.righe) { r in
                    GridRow {
                        Text("\(r.schermata) \(r.notte ? "notte" : "giorno")")
                        Text("\(r.dati.alSecondo, specifier: "%.1f")")
                        Text("\(r.dati.persi)")
                        Text("\(r.dati.tardi)")
                        Text("\(r.dati.peggiore, specifier: "%.0f") ms")
                    }
                }
            }
            .font(.system(size: 13, design: .monospaced))
            VStack(alignment: .leading, spacing: 2) {
                Text("Memoria: prima \(riassunto.memoriaPrima, specifier: "%.0f"), alla fine \(riassunto.memoria, specifier: "%.0f"), massima \(riassunto.massima, specifier: "%.0f") MB")
                Text("Apertura del file: \(riassunto.apertura, specifier: "%.0f") ms · file \(riassunto.impronta)")
                Text("\(Telefono.modello) · iOS \(UIDevice.current.systemVersion) · schermo \(UIScreen.main.maximumFramesPerSecond) Hz")
                Text("Calore: \(riassunto.calore) · risparmio: \(riassunto.risparmio ? "ACCESO" : "spento")")
                Text(riassunto.dalloSchermo ? "Misura: fotogrammi arrivati allo schermo"
                                            : "Misura: fotogrammi chiesti, NON arrivati allo schermo")
            }
            .font(.system(size: 12))
            #if targetEnvironment(simulator)
            Text("SIMULATORE: questi numeri non dicono nulla sull'iPhone.").font(.system(size: 13, weight: .bold)).foregroundStyle(.red)
            #else
            Text("Fai uno screenshot di questa pagina.").font(.system(size: 14, weight: .semibold))
            #endif
            Button("Chiudi", action: onClose).font(.system(size: 17, weight: .semibold)).frame(maxWidth: .infinity, minHeight: 44)
        }
        .foregroundStyle(.black)
        .padding(18)
        .background(.white, in: RoundedRectangle(cornerRadius: 18))
        .padding(12)
        .frame(maxWidth: .infinity, maxHeight: .infinity)
        .background(.black.opacity(0.6))
        .environment(\.colorScheme, .light)
    }
}
