import Foundation
import StepTellerCore

/// A Jolly pop-up waiting to be shown: the latest event of its kind and how many were found together, or the
/// Christmas gift (T-015 §4).
struct JollyPopupItem: Identifiable, Equatable {
    enum Kind: Equatable { case used, earned, gift }
    let kind: Kind
    /// Streak after the event and Jollies at this point of the queue (`StreakEvents.stepCounts`, set by the store),
    /// for the texts.
    let streak: Int
    var jolly: Int
    let count: Int
    let id: String
    /// Day of the event (`DayKey`); empty for the gift.
    let day: String

    /// Change of the Jollies this pop-up tells.
    var delta: Int {
        switch kind {
        case .gift: 1
        case .earned: count
        case .used: -count
        }
    }

    init(event: StreakEvent, count: Int) {
        kind = event.kind == .jollyEarned ? .earned : .used
        streak = event.streak
        jolly = event.jolly
        self.count = count
        id = event.id
        day = event.day
    }

    private init(kind: Kind, streak: Int, jolly: Int, count: Int, id: String) {
        self.kind = kind; self.streak = streak; self.jolly = jolly; self.count = count; self.id = id; day = ""
    }

    static func gift(streak: Int, jolly: Int) -> JollyPopupItem {
        JollyPopupItem(kind: .gift, streak: streak, jolly: jolly, count: 1, id: "gift")
    }
}

/// «Jolly earned» / «Jolly used» pop-up (D-038, design `docs/design/T-005-popup-jolly.md`): at the first opening
