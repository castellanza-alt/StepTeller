import Foundation
import StepTellerCore

/// The last count of the usual (T-049): kept so that Slo can talk at once, counted again once a day by the app. In the App Group, so that
/// the widget says the same (D-076). It comes from Health: only on this phone, locked with it (then nobody reads it), and out of the phone's
/// own backup too.
struct UsualFile: Codable {
    /// `DayKey` it was counted on.
    let day: String
    let usual: Usual

    private static let name = "solito.json"
    private static var url: URL? { FileManager.default.containerURL(forSecurityApplicationGroupIdentifier: SharedStore.suite)?.appending(path: name) }

    static func load() -> UsualFile? {
        url.flatMap { try? Data(contentsOf: $0) }.flatMap { try? JSONDecoder().decode(UsualFile.self, from: $0) }
    }

    func save() {
        // where the first builds of 2.0 kept it
        try? FileManager.default.removeItem(at: .applicationSupportDirectory.appending(path: Self.name))
        guard let data = try? JSONEncoder().encode(self), var url = Self.url else { return }
        guard (try? data.write(to: url, options: [.atomic, .completeFileProtection])) != nil else { return }
        var values = URLResourceValues()
        values.isExcludedFromBackup = true
        try? url.setResourceValues(values)
    }
}
