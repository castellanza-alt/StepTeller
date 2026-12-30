import Foundation

/// How the app opens: Slo's whole opening the first time, then only her big face over the Home (T-059). The same in TestFlight and in the
/// store (D-078); from TestFlight there is only one more row in Settings (T-078).
public enum Opening {
    /// Only her face: a launch from nothing with no opening of its own.
    public static func showsFace(introDone: Bool, sloMet: Bool, meetsAgain: Bool) -> Bool { introDone && sloMet && !meetsAgain }

    /// Installed from TestFlight, from the name of the App Store's receipt: known at once, without network and without asking anything. Apple does
    /// not write the name down and calls the property old since iOS 18, but what it offers instead answers later and may need the network. A build
    /// from Xcode has the same name, and a profile inside that TestFlight and the store take away. In doubt the app is the one of the store.
    public static func isTestFlight(receipt: String?, hasProfile: Bool) -> Bool { receipt == "sandboxReceipt" && !hasProfile }

    /// Seconds her face may ask for after the Home's first frame; later than this there is no face. More at the first launch of an app just
    /// installed or updated, when iOS has nothing ready yet.
    public static func patience(firstLaunch: Bool) -> Double { firstLaunch ? 1 : 0.35 }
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
