import XCTest
@testable import StepTellerCore

/// Every text shown is in the catalogs, in ten languages, and is used (T-048).
final class TextsTests: XCTestCase {
    private var app: [String: [String: Catalogs.Text]] {
        Catalogs.shared.texts["Localizable"]!.merging(Catalogs.shared.texts["Widget"]!) { a, _ in a }
    }

    // MARK: the code

    /// Words in the code that nobody reads on the screen, or that are the same in every language. Any other has its place in the sheet of
    /// `localizzazione/`.
    private static let allowed: [String: Set<String>] = [
        "*": ["NEAT", "Slo", "Anton-Regular",
              // names of drawings, by light and by pose
              "giorno", "sera", "notte", "medio", "piccolo", "testina", "luna", "bagliore", "lucciola", "cammina", "corre", "dorme", "esulta",
              "felice", "ferma", "saluta", "Strada", "Sfondi", "webp",
              // Rive
              "Entrata", "annuisce", "luce", "parla", "slo", "tocco", "intro", "riv",
              // languages, tables, formats
              "it", "ja", "ko", "zh", "lproj", "Widget", "Localizable", "EEE", "EEEE", "EEEEdMMMM", "MMMMy", "MMMy",
              // the version in the bundle, the kind of the widget, the letters of an SVG path
              "CFBundleShortVersionString", "StepsWidget", "MLHVQZ"],
        // names of screens and of animations, never shown
        "*code": ["contents", "opacity", "wave", "fade", "hop", "in", "jump", "party", "flow", "glow", "trip", "fall", "lands", "sway", "cut", "tab",
                  "case", "light", "best", "steps", "storico", "impostazioni", "oggi", "goal", "gift", "reminder", "events", "touch", "stepteller",
                  "earned", "used", "break", "calibration", "jolly", "speed", "streak", "theme", "units",
                  "notif.", "stepteller.reminder.", "stepteller.roast.", "roast.", "stepteller.event."],
        // the log, for who develops
        "EventNotifier.swift": ["events:  marked, not sent (on: , allowed: , app open: )", "events:  sent", " for 08:00", "events:  withdrawn, no longer true"],
        "WidgetReminder.swift": ["widget: no reminder pending for today", "widget: goal reached with  steps, reminder cancelled",
                                 "widget: reminder already up to date", "widget: reminder rewritten with  steps"],
        "IntroScene.swift": ["slo-entrata.riv: "], "SloFigure.swift": ["slo.riv: "],
        // titles of notifications of the first builds, only to recognise them and write them again
        "OldVoicePlan.swift": ["Due passi insieme?", "Quanto manca", "Bandierina presa!", "Obiettivo raggiunto!", "alla bandierina", "all'obiettivo"],
    ]
    /// The Italian dates of the web app, golden in `HistoryStats`; the other languages take theirs from iOS. The bad voice has texts of its own
    /// and is off in 2.0.
    private static let aside = ["HistoryLabels.swift", "NastyCatalog.swift", "NastyCatalog+Bordo.swift", "NastyPicker.swift", "NastyBubble.swift"]

    /// The literals of a file that are words and are neither keys nor allowed.
    private func loose(_ file: SwiftFile, keys: Set<String>) -> [String] {
        guard !Self.aside.contains(file.name) else { return [] }
        let here = Self.allowed["*"]!.union(Self.allowed["*code"]!).union(Self.allowed[file.name] ?? [])
        return file.literals.compactMap { literal in
            // what the interpolations add has its own literals
            let text = Self.withoutInterpolations(literal.text)
            guard !keys.contains(text), !here.contains(text), text.range(of: "\\p{L}{2}", options: .regularExpression) != nil else { return nil }
            // «stepteller.goal», «transform.scale», «%04d-%02d», «jollyGifts», «https://…»: one word with a mark or a capital inside
            let technical = "^(https?://\\S+|[%\\w/]*[A-Za-z0-9]?[._/:%-][\\w./:%-]*|\\\\u\\{\\w+\\}|[a-z]+([A-Z][a-z0-9]*)+)$"
            return text.range(of: technical, options: .regularExpression) != nil && !text.hasSuffix(".") ? nil : "\(file.name):\(literal.line) «\(literal.text)»"
        }
    }

    private static func withoutInterpolations(_ text: String) -> String {
        var out = "", depth = 0, before: Character = " "
        for c in text {
            if depth > 0 { depth += c == "(" ? 1 : c == ")" ? -1 : 0 }
            else if c == "(", before == "\\" { depth = 1; out.removeLast() } else { out.append(c) }
            before = c
        }
        return out
    }

    func testNoTextOutsideTheCatalogs() throws {
        let files = try SwiftFile.all(), keys = Set(app.keys)
        XCTAssertGreaterThan(files.count, 40)
        XCTAssertEqual(files.flatMap { loose($0, keys: keys) }, [])
    }

    /// The check itself: it sees the texts, and only them.
    func testTheCheckSees() {
        let code = #"""
        // "Un commento"
        Text("Ciao")                    /* "altro" */
        Text("passi")
        Text("\(n) giorni di \(ok ? "fila" : "home.back")")
        Text(L10n.text("home.back")); x("stepteller.goal"); y("%02d"); image("slo_\(n)"); url("https://a.b/c")
        #if DEBUG
        Text("Solo prova")
        #else
        Text("Anche questo")
        #endif
        Text("Fine.")
        """#
        XCTAssertEqual(loose(SwiftFile(name: "Prova.swift", code), keys: ["home.back"]),
                       ["Prova.swift:2 «Ciao»", "Prova.swift:3 «passi»", #"Prova.swift:4 «\(n) giorni di \(ok ? "fila" : "home.back")»"#, "Prova.swift:4 «fila»",
                        "Prova.swift:9 «Anche questo»", "Prova.swift:11 «Fine.»"])
        let calls = SwiftFile(name: "Prova.swift", #"a(Phrase("a.b", .number(f(1, 2)), .text("x, y"), plural: n)); Phrase("c.d"); Phrase(key, .number(1))"#).phrases
        XCTAssertEqual(calls.map { "\($0.key) \($0.values) \($0.plural)" }, ["a.b 2 true", "c.d 0 false"])
    }

    func testCodeAndCatalogsHaveTheSameKeys() throws {
        let files = try SwiftFile.all(), written = Set(files.flatMap(\.literals).map(\.text))
        XCTAssertEqual(app.keys.filter { !written.contains($0) }.sorted(), [], "nei cataloghi, ma il codice non li usa")
        let asked = files.flatMap(\.phrases).map(\.key) + files.flatMap(\.texts)
        XCTAssertEqual(Set(asked).subtracting(app.keys).sorted(), [], "nel codice, ma non nei cataloghi")
        XCTAssertGreaterThan(asked.count, 150)
        for (table, keys) in Catalogs.shared.texts where table == "Widget" || table == "Localizable" {
            for key in keys.keys { XCTAssertEqual(Phrase.table(of: key), table, key) }
        }
    }

    /// As many values as placeholders, and a number for each plural.
    func testValuesMatchThePlaceholders() throws {
        let core = Set(try SwiftFile.all(in: ["Sources"]).map(\.name))
        for file in try SwiftFile.all() {
            let calls = file.phrases
            for call in calls {
                guard let text = app[call.key]?["it"] else { continue }
                XCTAssertEqual(call.values, Set(placeholders(text.forms["other"] ?? text.forms[""]!)).count, "\(file.name):\(call.line) \(call.key)")
                XCTAssertEqual(call.plural, text.substitutions != nil, "\(file.name):\(call.line) \(call.key)")
            }
            // a key alone has nothing to put in; the core gives its own to keys chosen elsewhere, seen by the test below
            guard !core.contains(file.name) else { continue }
            let inPhrases = Set(calls.map(\.key))
            for key in Set(file.literals.map(\.text)).subtracting(inPhrases) {
                guard let text = app[key]?["it"] else { continue }
                XCTAssertNil(text.substitutions, "\(file.name) \(key)")
                XCTAssertEqual(text.forms.values.flatMap(placeholders), [], "\(file.name) \(key)")
            }
        }
    }

    /// Everything the core can say, resolved: `it` fails on a wrong value.
    func testEveryPhraseOfTheCore() throws {
        var said: Set<String> = []
        func say(_ p: Phrase) { said.insert(p.key); XCTAssertFalse(it(p).isEmpty) }
        for goal in [500, 10_000] {
            for percent in stride(from: 0.0, through: 112, by: 0.5) {
                let steps = Int(Double(goal) * percent / 100), road = Road(goal: goal), plan = Plan(goal: goal, steps: steps, speed: 5)
                say(road.whereNow(steps: steps)); say(HomeTexts.left(plan)); say(HomeTexts.spoken(plan)); say(HomeTexts.goal(goal))
                say(HomeTexts.word(steps)); say(HomeTexts.days(steps)); say(SloVoice.readyRoad(goal: goal, steps: steps))
                for status in [nil, DayStatus.reached, .saved, .missed] {
                    for today in [true, false] { for n in [nil, steps] {
                        say(SloVoice.historyDay(.day(Date(), dated: today), steps: n, goal: goal, status: status, isToday: today))
                    } }
                }
                for hour in [0, 8, 14, 18, 20, 21, 23] { for standing in [nil, Usual.Standing.level, .ahead(300), .behind(300)] { for risk in 0..<4 { for name in [nil, "Marta"] {
                    let day = SloDay(steps: steps, goal: goal, stepsPerMinute: 100, minuteOfDay: hour * 60, streak: 5, willUseJolly: risk == 1, willBreak: risk == 2,
                                     hasData: risk < 3, stepsBefore: percent == 26 || percent == 51 || percent == 76 ? 0 : steps, standing: standing)
                    for address in [Address.feminine, .masculine, .neutral] where address == .neutral || steps >= goal {
                        SloVoice.lines(day, name: name, address: address).forEach(say)
                    }
                } } } }
            }
        }
        for a in [Address.feminine, .masculine, .neutral] { for name in [nil, "Marta"] { say(SloVoice.ready(name: name, address: a)) } }
        var notices = [SloVoice.goalNotice, SloVoice.reminder(.generic)]
        for steps in [1, 9_000, 9_999] { for state in 0..<3 {
            var streak = StreakState(); streak.streak = 4; streak.todayWouldUseJolly = state == 1; streak.todayWouldBreak = state == 2
            if let m = ReminderPlanner.message(for: Plan(goal: 10_000, steps: steps, speed: 4), streak: streak) { notices.append(SloVoice.reminder(m)) }
        } }
        for kind in [StreakEvent.Kind.goalReached, .jollyEarned, .jollyUsed] { for days in [1, 9] { for jolly in 0...2 {
            notices.append(SloVoice.event(StreakEvent(kind: kind, day: "2026-12-21", streak: days, jolly: jolly), steps: 9_000))
        } } }
        say(HomeTexts.spoken(Plan(goal: 10_000, steps: 1, speed: 4)))
        SloVoice.lines(SloDay(steps: 9_999, goal: 10_000, stepsPerMinute: 100, minuteOfDay: 20 * 60), name: nil, address: .neutral).forEach(say)
        for n in notices { say(n.title); say(n.body) }
        for back in [1, 2, 9] {
            let now = Date(), day = DayKey.of(now, minusDays: back, calendar: .current)
            say(SloVoice.jollyUsed(day: day, streak: 3, now: now, calendar: .current))
        }
        (SloVoice.touch + [SloVoice.flagShout, HomeTexts.back, HomeTexts.ahead, HomeTexts.done, SloVoice.historyDay(.text("Sabato"), steps: 1, goal: 10_000, status: .missed, isToday: false)]).forEach(say)

        let core = try SwiftFile.all(in: ["Sources"]).flatMap(\.literals).map(\.text).filter { app[$0] != nil }
        XCTAssertEqual(Set(core).subtracting(said).sorted(), [], "mai dette in questa prova")
    }

    // MARK: the languages

    /// The keys still to translate, in `localizzazione/in_attesa.txt`: the only ones that may miss a language. Translated, they leave the list.
    func testEveryTextInEveryLanguage() throws {
        let list = try String(contentsOf: Catalogs.ios.appendingPathComponent("localizzazione/in_attesa.txt"), encoding: .utf8)
        let waiting = Set(list.split(whereSeparator: \.isWhitespace).map(String.init))
        let permissions = ["App NSHealthShareUsageDescription": "p.health.read", "App NSHealthUpdateUsageDescription": "p.health.write",
                           "Extension NSHealthShareUsageDescription": "p.health.widget"]
        var missing: Set<String> = []
        for (table, keys) in Catalogs.shared.texts {
            for (key, languages) in keys {
                let id = permissions["\(table) \(key)"] ?? key
                XCTAssertNotNil(languages["it"], id)
                XCTAssertEqual(Set(languages.keys).subtracting(Catalogs.languages), [], id)
                if Catalogs.languages.contains(where: { l in languages[l].map { t in t.stringUnit.state != "translated" || t.forms.values.contains("") } ?? true }) { missing.insert(id) }
            }
        }
        XCTAssertEqual(missing.subtracting(waiting).sorted(), [], "manca una lingua")
        XCTAssertEqual(waiting.subtracting(missing).sorted(), [], "da togliere da in_attesa.txt")
    }

    /// In each language the same placeholders, the same number of red parts, the plural where Italian has it.
    func testLanguagesHaveTheSameParts() {
        for (table, keys) in Catalogs.shared.texts {
            for (key, languages) in keys {
                guard let italian = languages["it"] else { continue }
                let model = italian.forms["other"] ?? italian.forms[""]!
                for (language, text) in languages {
                    let at = "\(table) \(key) \(language)"
                    XCTAssertEqual(text.substitutions == nil, italian.substitutions == nil, at)
                    if let n = text.substitutions?["n"] {
                        XCTAssertEqual(text.stringUnit.value, "%#@n@", at)
                        XCTAssertEqual(n.argNum, Set(placeholders(model)).count + 1, at)
                        XCTAssertNotNil(text.forms["other"], at)
                        if !["ja", "ko", "zh-Hans", "zh-Hant"].contains(language) { XCTAssertNotNil(text.forms["one"], at) }
                    }
                    for form in text.forms.values {
                        XCTAssertEqual(placeholders(form).sorted(), placeholders(model).sorted(), at)
                        XCTAssertEqual(form.filter { $0 == "*" }.count, model.filter { $0 == "*" }.count, at)
                        XCTAssertEqual(form.filter { $0 == "*" }.count % 2, 0, at)
                        XCTAssertFalse(form.contains("{") || form.contains("}"), at)
                    }
                }
            }
        }
    }
}
