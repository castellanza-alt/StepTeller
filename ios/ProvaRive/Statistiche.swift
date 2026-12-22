import Foundation

/// Frames of one stretch of the scene, from the instants at which they reached the screen (T-038).
struct Statistiche: Equatable {
    /// Refresh rate asked for: 60 a second (D-058), one frame every 16.7 ms.
    static let obiettivo = 60.0
    /// Beyond this a frame is late. On a 120 Hz screen the next possible instant after 16.7 ms is 25 ms.
    static let ritardo = 0.0205

    /// Frames shown, each with the time since the one before.
    private(set) var fotogrammi = 0
    private(set) var tardi = 0
    /// Longest time between two frames, in milliseconds (16.7 when none is late).
    private(set) var peggiore = 0.0
    private(set) var durata = 0.0
    private(set) var ultimo: Double?
    /// Lost frames of the stretches already added up (`+`): each rounds its own.
    private var persiSommati: Int?

    init() {}
    /// The stretch after `precedente`, with no hole in between: a stutter at the change belongs to the new one.
    init(dopo precedente: Statistiche) { ultimo = precedente.ultimo }

    /// A frame shown at `istante` (seconds).
    mutating func aggiungi(_ istante: Double) {
        if passa(fino: istante) { fotogrammi += 1 }
    }

    /// The stretch ends now: if frames had stopped coming, the hole counts even without the frame that would close it.
    /// `tolleranza`: the last frames are reported a little after they are shown.
    mutating func chiudi(_ ora: Double, tolleranza: Double = 0.15) {
        if let ultimo, ora - ultimo > tolleranza { _ = passa(fino: ora) }
    }

    private mutating func passa(fino istante: Double) -> Bool {
        guard let prima = ultimo else { ultimo = istante; return false }
        guard istante > prima else { return false }
        let passo = istante - prima
        ultimo = istante
        durata += passo
        peggiore = max(peggiore, passo * 1000)
        if passo > Self.ritardo { tardi += 1 }
        return true
    }

    /// Frames missing from those the time asked for. Not from each single gap: on 120 Hz screens a 25 ms gap followed by
    /// one of 8 is a late frame, not a lost one.
    var persi: Int { persiSommati ?? max(0, Int((durata * Self.obiettivo).rounded()) - fotogrammi) }
    var dovuti: Int { fotogrammi + persi }
    /// Frames a second really shown, over the whole stretch.
    var alSecondo: Double { durata > 0 ? Double(fotogrammi) / durata : 0 }
    var percentualePersi: Double { dovuti > 0 ? 100 * Double(persi) / Double(dovuti) : 0 }

    static func + (a: Statistiche, b: Statistiche) -> Statistiche {
        var s = Statistiche()
        s.fotogrammi = a.fotogrammi + b.fotogrammi
        s.persiSommati = a.persi + b.persi
        s.tardi = a.tardi + b.tardi
        s.peggiore = max(a.peggiore, b.peggiore)
        s.durata = a.durata + b.durata
        return s
    }
}
