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
        "*": ["NEAT", "Slo"],
        // the core and the app underneath: names of states, prefixes, files, formats
        "SloVoice.swift": ["feast", "newyear", "touch", "wrap"], "Phrase.swift": ["Localizable", "Widget", "notif."], "Reminder.swift": ["stepteller.reminder."],
        "RoastPlan.swift": ["roast.", "stepteller.roast."], "StreakEvents.swift": ["earned", "goal", "used", "stepteller.event."],
        "JollyPopupItem.swift": ["gift"], "BackupFile.swift": ["neat-backup"], "UsualFile.swift": ["solito.json"],
        "SharedStore.swift": ["break", "calibration", "goal", "jolly", "jolly:", "speed", "streak", "units"],
        // the patterns of numbers and words, and the small Japanese words that begin a line
        "LineRule.swift": [#"(\\p{Nd}\\*?)[ \u{202F}]+(?!de )(\\*?\\p{L})"#, "あと この その あの どの もう まだ また ここ そこ いつ いい よく ただ ほぼ すぐ",
                           #"(\\p{Nd}\\*?)(\\*?[\\p{Han}\\p{Hiragana}\\p{Katakana}\\p{Hangul}])"#],
        "Opening.swift": ["sandboxReceipt"], "Onboarding.swift": ["embedded", "mobileprovision"], "Feast.swift": ["hans", "ko", "zh"], "Scenery.swift": ["case", "citta", "monte"],
        "HistoryLabels+System.swift": ["MMMMy", "MMMy"], "Localization.swift": ["EEEEdMMMM", "EEEE", "it", "ja", "zh", "lproj"],
        "ComicPen.swift": ["MLHVQZ", "ja", "ko", "zh"], "StepsWidget.swift": ["StepsWidget", "stepteller://oggi"],
        // drawings and animations, by light, pose and place
        "SloLight.swift": ["giorno", "sera", "notte"], "WorldArt.swift": ["Strada/", "cammina", "dorme", "esulta", "felice", "ferma", "saluta", "vicino", "vicino-festa"],
        "PaintedRoad.swift": ["Strada/mondo.json", "Strada", "bounds", "case", "json", "light", "luna", "muraglia/", "parigi/", "piani", "venezia/"], "RoadWorld.swift": ["contents", "jump", "opacity", "party", "wave"],
        "RoadLife.swift": ["bagliore", "lucciola", "contents", "flow", "glow", "opacity", "trip"], "Fireworks.swift": ["alone-", "change", "fire", "fuochi/", "fuochi/spettacolo.json", "opacity", "position", "scia", "scoppio"],
        "FireworkShow.swift": ["a", "b", "caduta", "colori", "dopo", "durata", "basso", "fermi", "goccia", "gruppi", "lunga", "ogni", "pezzi", "punti", "quante", "quanto", "raggio", "sale", "scala", "scaletta", "spinta", "stella-", "tipi", "tipo", "una", "vita"],
        "WrapPanels.swift": ["Strada/"], "Snow.swift": ["Strada/cade", "change", "cuore", "fall", "lands", "opacity", "rock", "stella", "sway"],
        "HourStrip.swift": ["fade"], "HomeView.swift": ["testina"], "ComicPieces.swift": ["testina"], "PageHeader.swift": ["webp"], "PanelCut.swift": ["cut"],
        "SloComponents.swift": ["fall", "tab"], "PartyView.swift": ["goal"], "HistoryView.swift": ["EEE", "storico"],
        "RootView.swift": ["oggi", "stepteller"],
        // «Anteprima» is only in the app from TestFlight, in Italian or in English (T-082)
        "Coming.swift": ["Anteprima", "Preview", "Vedi le novità in arrivo", "See what's coming", "Carnevale a Venezia", "Carnival in Venice", "Anno della Capra",
                         "Year of the Goat", "San Valentino a Parigi", "Valentine's Day in Paris", "it", "zh", "ko", "en", "dal", "al", "  to ", "Capodanno: fuochi e il tuo ", "New Year: fireworks and your ", "newyear.",
                         "guscio", "~", "Slo si addormenta", "Slo falls asleep", "ogni sera dalle 22", "every evening from 10 pm",
                         ", in cinese e coreano", ", in Chinese and Korean"],
        "SettingsView.swift": ["CFBundleShortVersionString", "NEAT-backup-.json", "goal", "impostazioni",
                               "https://castellanza-alt.github.io/StepTeller/neat/privacy/", "https://castellanza-alt.github.io/StepTeller/neat/supporto/"],
        // Rive, and its line in the log
        "SloFigure.swift": ["accessorio", "annuisce", "cammina", "corre", "guscio", "esulta", "luce", "parla", "riv", "saluta", "slo", "tocco", "slo.riv: "],
        "IntroScene.swift": ["Entrata", "accessorio", "intro", "notte", "slo-entrata.riv: "],
        // the log, for who develops
        "EventNotifier.swift": ["events", "events:  marked, not sent (on: , allowed: , app open: )", "events:  sent", " for 08:00", "events:  withdrawn, no longer true"],
        "WidgetReminder.swift": ["reminder", "widget: no reminder pending for today", "widget: goal reached with  steps, reminder cancelled",
                                 "widget: reminder already up to date", "widget: reminder rewritten with  steps"],
        // titles of notifications of the first builds, only to recognise them and write them again
        "OldVoicePlan.swift": ["Due passi insieme?", "Quanto manca", "Bandierina presa!", "Obiettivo raggiunto!", "alla bandierina", "all'obiettivo", "slo"],
    ]
    /// The Italian dates of the web app, golden in `HistoryStats`; the other languages take theirs from iOS. The bad voice has texts of its own
    /// and is off in 2.0.
    private static let aside = ["HistoryLabels.swift", "NastyCatalog.swift", "NastyCatalog+Bordo.swift", "NastyPicker.swift", "NastyBubble.swift"]

    /// Every word of the Italian catalogs: a literal with one of them is a text, whatever is around it («Passi/giorno»).
    private static func words(_ text: String) -> Set<String> {
        Set(text.lowercased().components(separatedBy: CharacterSet.letters.inverted).filter { $0.count > 2 })
    }
    private static let vocabulary = Catalogs.shared.texts.values.flatMap(\.values).compactMap { $0["it"] }.flatMap(\.forms.values)
        .reduce(into: Set<String>()) { $0.formUnion(words($1)) }.subtracting(["slo", "neat"])

    /// The literals of a file that are words and are neither keys nor allowed; and the keys that no catalog has.
    private func loose(_ file: SwiftFile, keys: Set<String>) -> [String] {
        guard !Self.aside.contains(file.name) else { return [] }
        let here = Self.allowed["*"]!.union(Self.allowed[file.name] ?? []), families = Set(keys.map { $0.prefix { $0 != "." } })
        return file.literals.compactMap { literal in
            // what the interpolations add has its own literals
            let text = Self.withoutInterpolations(literal.text), found = "\(file.name):\(literal.line) «\(literal.text)»"
            guard !keys.contains(text), !here.contains(text), text.range(of: "\\p{L}{2}", options: .regularExpression) != nil else { return nil }
            // «home.nuovo», wherever it is written
            if text.range(of: "^[a-z]+(\\.[A-Za-z0-9]+)+$", options: .regularExpression) != nil, families.contains(text.prefix { $0 != "." }) { return found }
            // «stepteller.goal», «transform.scale», «%04d-%02d», «jollyGifts», «https://…»: one word with a mark or a capital inside
            let technical = "^(https?://\\S+|[%\\w/]*[A-Za-z0-9]?[._/:%-][\\w./:%-]*|\\\\u\\{\\w+\\}|[a-z]+([A-Z][a-z0-9]*)+)$"
            let isTechnical = text.range(of: technical, options: .regularExpression) != nil && !text.hasSuffix(".") && Self.words(text).isDisjoint(with: Self.vocabulary)
            return isTechnical ? nil : found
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

    /// An allowed word that the code no longer has leaves the list.
    func testAllowedWordsAreWritten() throws {
        let written = Dictionary(grouping: try SwiftFile.all(), by: \.name).mapValues { Set($0.flatMap(\.literals).map { Self.withoutInterpolations($0.text) }) }
        for (file, words) in Self.allowed where file != "*" {
            XCTAssertEqual(words.subtracting(written[file] ?? []).sorted(), [], file)
        }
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
        Text("Passi/giorno"); Text("Obiettivo:\(n)"); Text("\(n)/giorno"); Text("giorno")
        L10n.text(flag ? "home.back" : "home.nuovo")
        """#
        XCTAssertEqual(loose(SwiftFile(name: "Prova.swift", code), keys: ["home.back"]),
                       ["Prova.swift:2 «Ciao»", "Prova.swift:3 «passi»", #"Prova.swift:4 «\(n) giorni di \(ok ? "fila" : "home.back")»"#, "Prova.swift:4 «fila»",
                        "Prova.swift:9 «Anche questo»", "Prova.swift:11 «Fine.»", "Prova.swift:12 «Passi/giorno»", #"Prova.swift:12 «Obiettivo:\(n)»"#,
                        #"Prova.swift:12 «\(n)/giorno»"#, "Prova.swift:12 «giorno»", "Prova.swift:13 «home.nuovo»"])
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

    /// `ItalianFormat` in the app would write «14.000» in every language: only `LocalFormat` may ask it.
    func testNumbersAreInTheLanguageOfThePhone() throws {
        for folder in ["App", "Shared", "LiveActivity"] {
            for case let file as URL in try XCTUnwrap(FileManager.default.enumerator(at: Catalogs.ios.appendingPathComponent(folder), includingPropertiesForKeys: nil))
            where file.pathExtension == "swift" && file.lastPathComponent != "Localization.swift" {
                XCTAssertFalse(try String(contentsOf: file, encoding: .utf8).contains("ItalianFormat."), file.lastPathComponent)
            }
        }
    }

    /// Where the three ways are the same words, the app does not ask how to be addressed (D-074): `addressed` must know them all.
    func testAddressIsAskedOnlyWhereItChangesSomething() {
        let three = [".f", ".m", ".n"]
        let families = Set(app.keys.filter { key in three.contains { key.hasSuffix($0) || key.hasSuffix($0 + ".name") } }
            .map { $0.replacingOccurrences(of: "\\.[fmn](\\.name)?$", with: "", options: .regularExpression) }).subtracting(["set.address", "first.address"])
        XCTAssertEqual(Set(Address.allCases.flatMap(SloVoice.addressed).map(\.key)),
                       Set(families.flatMap { family in three.flatMap { [family + $0, family + $0 + ".name"] } }))
        let asked = Catalogs.languages.filter { language in
            Set(Address.allCases.map { SloVoice.addressed($0).map { app[$0.key]?[language]?.forms } }).count > 1
        }
        XCTAssertEqual(asked, ["it", "es", "fr", "pt-BR"])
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
                say(HomeTexts.left(plan)); say(HomeTexts.walk(plan)); say(HomeTexts.spoken(plan)); say(HomeTexts.goal(goal))
                say(HomeTexts.word(steps)); say(SloVoice.readyRoad(goal: goal, steps: steps))
                for status in [nil, DayStatus.reached, .saved, .missed] {
                    for today in [true, false] { for n in [nil, steps] {
                        say(SloVoice.historyDay(.day(Date(), dated: today), steps: n, goal: goal, status: status, isToday: today))
                    } }
                }
                for standing in [Usual.Standing.level, .ahead(600), .behind(600)] { if let line = HomeTexts.widgetLine(plan, standing) { say(line) } }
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
        for new in [NewYear(ending: 2026, begun: false), NewYear(ending: 2026, begun: true)] { [new.greeting, new.offer, new.title].forEach(say) }
        for long in [0.00005, 0.00075] {
            let days = (0..<120).map { DayRecord(day: Date(timeIntervalSince1970: 1_768_000_000 + Double($0) * 86_400), steps: $0 % 2 == 0 ? 8_000 : 2_000, km: 5_000 * long) }
            let recap = try XCTUnwrap(YearRecap(HistoryStats(records: days, goals: GoalHistory(), now: Date(timeIntervalSince1970: 1_798_800_000), calendar: .current), year: 2026, goal: 8_000))
            for panel in recap.panels {
                let words = recap.words(panel, distance: "1", monthName: "giugno", dayName: "13 giugno")
                [words.text, words.slo].compactMap { $0 }.forEach(say)
            }
            say(recap.end)
        }
        SloVoice.lines(SloDay(steps: 9_999, goal: 10_000, stepsPerMinute: 100, minuteOfDay: 20 * 60), name: nil, address: .neutral).forEach(say)
        for n in notices { say(n.title); say(n.body) }
        for back in [1, 2, 9] {
            let now = Date(), day = DayKey.of(now, minusDays: back, calendar: .current)
            say(SloVoice.jollyUsed(day: day, streak: 3, now: now, calendar: .current))
        }
        Feast.Words.allCases.forEach { say(SloVoice.feast($0).phrase) }
        for feast in Feast.allCases { SloVoice.touch(feast).forEach(say) }
        (SloVoice.touch() + [SloVoice.flagShout, HomeTexts.back, HomeTexts.ahead, HomeTexts.done, SloVoice.historyDay(.text("Sabato"), steps: 1, goal: 10_000, status: .missed, isToday: false)]).forEach(say)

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
                    for (name, form) in text.forms {
                        // «una maratona»: the one may leave the number out
                        let missing = Set(placeholders(model)).subtracting(placeholders(form))
                        if name != "one" || missing.count != 1 { XCTAssertEqual(placeholders(form).sorted(), placeholders(model).sorted(), at) }
                        XCTAssertEqual(form.filter { $0 == "*" }.count, model.filter { $0 == "*" }.count, at)
                        XCTAssertEqual(form.filter { $0 == "*" }.count % 2, 0, at)
                        XCTAssertFalse(form.contains("{") || form.contains("}"), at)
                    }
                }
            }
        }
    }
}
