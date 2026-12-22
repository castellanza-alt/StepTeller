import Foundation

/// Frames of one stretch of the scene, from the instants at which they reached the screen (T-038).
struct Statistiche: Equatable {
    /// Refresh rate asked for: 60 a second (D-058).
    static let obiettivo = 60.0

    private(set) var fotogrammi = 0
    private(set) var persi = 0
    /// Longest time between two frames, in milliseconds (16.7 when none is late).
    private(set) var peggiore = 0.0
    private(set) var durata = 0.0
    private var ultimo: Double?

    /// A frame shown at `istante` (seconds). A gap of two refreshes is one frame lost, of three is two…
    mutating func aggiungi(_ istante: Double) {
        defer { ultimo = max(istante, ultimo ?? istante) }
        guard let ultimo, istante > ultimo else {
            if ultimo == nil { fotogrammi = 1 }
            return
        }
        let passo = istante - ultimo
        fotogrammi += 1
        durata += passo
        persi += max(0, Int((passo * Self.obiettivo).rounded()) - 1)
        peggiore = max(peggiore, passo * 1000)
    }

    /// Frames a second really shown, over the whole stretch.
    var alSecondo: Double { durata > 0 ? Double(fotogrammi - 1) / durata : 0 }
    /// Lost frames out of those that should have been shown.
    var percentualePersi: Double {
        let dovuti = fotogrammi - 1 + persi
        return dovuti > 0 ? 100 * Double(persi) / Double(dovuti) : 0
    }

    /// Two stretches together (the gap between them does not count).
    static func + (a: Statistiche, b: Statistiche) -> Statistiche {
        guard a.fotogrammi > 0 else { return b }
        guard b.fotogrammi > 0 else { return a }
        var s = Statistiche()
        s.fotogrammi = a.fotogrammi + b.fotogrammi - 1
        s.persi = a.persi + b.persi
        s.peggiore = max(a.peggiore, b.peggiore)
        s.durata = a.durata + b.durata
        return s
    }
}
