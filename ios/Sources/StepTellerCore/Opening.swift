import Foundation

/// Slo's opening again (D-076): in TestFlight at every launch from nothing, in the store only the first time. The build is the same, so it
/// is known while the app runs. In doubt the app is the one of the store.
public enum Opening {
    /// From the name of the App Store's receipt, known at once, without network and without asking anything. Apple does not write the name down
    /// and calls the property old since iOS 18, but what it offers instead answers later and may need the network. A build from Xcode has the
    /// same name, and a profile inside that TestFlight and the store take away.
    public static func isTestFlight(receipt: String?, hasProfile: Bool) -> Bool { receipt == "sandboxReceipt" && !hasProfile }

    /// Only for who has nothing left to see for the first time.
    public static func comesAgain(testFlight: Bool, introDone: Bool, sloMet: Bool, meetsAgain: Bool) -> Bool {
        testFlight && introDone && sloMet && !meetsAgain
    }

    /// Only Slo's big face over the Home (T-059): a launch from nothing with no opening of its own, neither the first nor the one seen again.
    public static func showsFace(testFlight: Bool, introDone: Bool, sloMet: Bool, meetsAgain: Bool) -> Bool {
        introDone && sloMet && !meetsAgain && !comesAgain(testFlight: testFlight, introDone: introDone, sloMet: sloMet, meetsAgain: meetsAgain)
    }
}

/// The time of Slo's big face (T-059), in the seconds of `slo-entrata.riv`.
public enum FaceFilm {
    /// The face is there, about to laugh; she is about to step back; she stands in her place.
    public static let starts = 1.45, leaves = 2.07, stands = 3.76
    /// How much faster on the way back, and how long to get there.
    static let faster = 0.5, ramp = 0.15

    /// Where the film is, `t` seconds after the face is seen: at its own pace while she laughs, then faster, without a jerk.
    public static func at(_ t: Double) -> Double {
        let u = max(0, t - (leaves - starts))
        return starts + t + faster * (u < ramp ? u * u / (2 * ramp) : u - ramp / 2)
    }
}
