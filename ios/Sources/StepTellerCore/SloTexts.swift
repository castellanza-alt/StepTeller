import Foundation

/// Italian words on how much of the road is done (T-048-testi.md, D-064): no names of places. All here, to change them at once.
/// Red parts between asterisks; `{nome}`, `{n}` (steps), `{passi}` («passo», «passi»), `{min}`, `{minuti}`, `{dove}`, `{obiettivo}` are filled by `SloVoice`.
enum SloTexts {
    /// «a un quarto», for each stop.
    static let stopWhere = ["a un quarto", "a metà", "a tre quarti"]
    static let stopTaken = ["*Un quarto è fatto!* Avanti così.", "*Siamo a metà!* L'altra metà è più corta.", "*Tre quarti fatti!* Manca l'ultimo tratto."]

    static let morning = ["Buongiorno, {nome}! Partiamo piano, come piace a me.", newDay]
    /// Also after midnight.
    static let newDay = "Oggi sono {obiettivo}. Io sono pronta."
    /// On the road, last stretch included.
    static let towards = ["Ancora {n} {passi} e siamo {dove}.", "Cammina ancora {min} {minuti} e siamo {dove}."]
    static let near = ["Quasi {dove}: ancora {n} {passi}."]
    static let almostDone = ["Quasi finito! Ancora {n} {passi}."]
    /// Compared with the usual (T-049): `{solito}`, the steps of distance; `{pari}`, the minutes to walk them.
    static let ahead = "Sei avanti: {solito} passi più del solito."
    static let level = "Sei in linea col tuo solito."
    static let behind = "{solito} passi meno del solito. Cammina {pari} e sei in pari."
    static let thereIsTime = "C'è tempo. Cammina ancora {min} {minuti} e siamo {dove}."
    static let eveningFar = "Ogni passo conta, anche stasera."
    static let touch = ["Vado piano, ma arrivo sempre.", "Un passo tuo, un passo mio."]

    /// The red line before and after each stop: Slo's own phrases on the stops go with these.
    static let stopNear = ["Quasi a un quarto", "Quasi a metà", "Quasi a tre quarti"]
    static let stopDone = ["Un quarto è fatto", "Metà è fatta", "Tre quarti fatti"]

    /// Where the road is, from the first percent that is no longer inside: the red line under the days, and the end of a day without the goal
    /// in the History (nil: only the steps).
    static let stretches: [(below: Int, now: String, history: String?)] = [
        (1, "Si parte", nil),
        (15, "Ancora all'inizio", nil),
        (25, stopNear[0], "quasi un quarto di strada"),
        (40, stopDone[0], "più di un quarto di strada"),
        (50, stopNear[1], "quasi metà strada"),
        (65, stopDone[1], "più di metà strada"),
        (75, stopNear[2], "quasi tre quarti di strada"),
        (90, stopDone[2], "più di tre quarti di strada"),
        (100, "Quasi finito", "quasi all'obiettivo"),
    ]
    static let flagTaken = "Obiettivo raggiunto"
    /// Slo's shout at the finish.
    static let shout = "Obiettivo!"
}

/// The words of the comic Home (T-042), Italian only for now.
public enum HomeTexts {
    public static let jolly = "Jolly", back = "Torna da Slo", ahead = "Guarda avanti", done = "Obiettivo raggiunto!"
    public static func word(_ steps: Int) -> String { steps == 1 ? "passo" : "passi" }
    public static func goal(_ n: String) -> String { "su \(n)" }
    public static func left(_ minutes: String) -> String { "\(minutes) min all'obiettivo" }
    /// The same for VoiceOver.
    public static func spoken(_ p: Plan) -> String { p.isDone ? "obiettivo raggiunto" : "\(p.minutes) \(p.minutes == 1 ? "minuto" : "minuti") all'obiettivo" }
}
