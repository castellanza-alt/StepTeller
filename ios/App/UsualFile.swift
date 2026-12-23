import Foundation
import StepTellerCore

/// The last count of the usual (T-049): kept so that Slo can talk at once, counted again once a day. It comes from Health: only on this
/// phone, locked with it, and out of the phone's own backup too.
struct UsualFile: Codable {
    /// `DayKey` it was counted on.
    let day: String
    let usual: Usual

    private static var url: URL { URL.applicationSupportDirectory.appending(path: "solito.json") }

    static func load() -> UsualFile? { (try? Data(contentsOf: url)).flatMap { try? JSONDecoder().decode(UsualFile.self, from: $0) } }

    func save() {
        guard let data = try? JSONEncoder().encode(self) else { return }
        try? FileManager.default.createDirectory(at: .applicationSupportDirectory, withIntermediateDirectories: true)
        var url = Self.url
        guard (try? data.write(to: url, options: [.atomic, .completeFileProtection])) != nil else { return }
        var values = URLResourceValues()
        values.isExcludedFromBackup = true
        try? url.setResourceValues(values)
    }
}
