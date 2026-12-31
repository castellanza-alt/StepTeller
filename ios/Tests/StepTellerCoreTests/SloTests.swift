import XCTest
@testable import StepTellerCore

final class SloTests: XCTestCase {
    private func day(_ steps: Int, at hour: Int, goal: Int = 10_000, streak: Int = 0, jolly: Bool = false, breaks: Bool = false,
                     data: Bool = true, before: Int? = nil, minute: Int = 0, usual: Usual.Standing? = nil) -> SloDay {
        SloDay(steps: steps, goal: goal, stepsPerMinute: 100, minuteOfDay: hour * 60 + minute, streak: streak, willUseJolly: jolly,
               willBreak: breaks, hasData: data, stepsBefore: before, standing: usual)
    }

    /// Back in the app (T-085): the QA's morning, with yesterday's 8,225 steps still in the picture and Health's 900 of today known or not.
    func testPlaceWhenTheAppComesBack() {
        let road = Road(goal: 10_000), home = 0.0, yesterday = road.position(steps: 8_225), today = road.position(steps: 900)
        // a new day: at the start, whether today's steps are known or not; asleep on after midnight, where they want her
        XCTAssertEqual(Road.place(now: nil, left: home, there: false), 0)
        XCTAssertEqual(Road.place(now: nil, left: home, there: true), 0)
        XCTAssertEqual(Road.place(now: today, left: home, there: false), 0)
        XCTAssertEqual(Road.place(now: today, left: home, there: true), today)
        // the same day: where she was left, and she walks from there; asleep, already at the new steps
        XCTAssertEqual(Road.place(now: yesterday, left: today, there: false), today)
        XCTAssertEqual(Road.place(now: yesterday, left: today, there: true), yesterday)
        XCTAssertEqual(Road.place(now: nil, left: today, there: true), today)
        // never beyond the steps of now (a higher goal, or fewer steps in Health)
        XCTAssertEqual(Road.place(now: today, left: yesterday, there: false), today)
    }

    func testStops() {
        XCTAssertEqual(Road(goal: 10_000).stops.map(\.steps), [2_500, 5_000, 7_500])
        // always three, also with a short goal (D-064)
        XCTAssertEqual(Road(goal: 3_999).stops.map(\.steps), [1_000, 2_000, 3_000])
        XCTAssertEqual(Road(goal: 3_500).stops.map(\.steps), [875, 1_750, 2_625])
        XCTAssertEqual(Road(goal: 3_500).stops.map(\.fraction), [0.25, 0.5, 0.75])
        XCTAssertTrue(Road(goal: 0).stops.isEmpty)
    }

    func testPosition() {
        let r = Road(goal: 8_000)
        XCTAssertEqual(r.position(steps: 0), 0)
        XCTAssertEqual(r.position(steps: 2_000), 0.25)
        XCTAssertEqual(r.position(steps: 20_000), 1)
        XCTAssertEqual(Road(goal: 0).position(steps: 0), 1)
        XCTAssertEqual(r.next(steps: 2_000)?.index, 1)
        XCTAssertNil(r.next(steps: 6_000))
    }

    /// Which stop is near or just done: each limit belongs to the next stretch, and agrees with the stops.
    func testStretches() {
        let r = Road(goal: 10_000)
        func at(_ steps: Int, of road: Road) -> String {
            road.stops.map { road.isNear($0, steps: steps) ? "near \($0.index)" : road.isPast($0, steps: steps) ? "past \($0.index)" : "" }.joined()
        }
        let stretches: [(Int, String)] = [(0, ""), (1_499, ""), (1_500, "near 0"), (2_499, "near 0"), (2_500, "past 0"), (4_000, "near 1"), (5_000, "past 1"),
                                          (6_500, "near 2"), (7_500, "past 2"), (9_000, ""), (9_999, ""), (10_000, ""), (30_000, "")]
        for (steps, stretch) in stretches { XCTAssertEqual(at(steps, of: r), stretch, "\(steps)") }
        for goal in [3_333, 9_999] {
            let road = Road(goal: goal)
            for stop in road.stops { XCTAssertEqual([at(stop.steps, of: road), at(stop.steps - 1, of: road)], ["past \(stop.index)", "near \(stop.index)"]) }
        }
        XCTAssertNil(r.whereEnded(steps: 1_499))
        let day = Phrase.Value.text("Sabato")
        XCTAssertEqual([1_500, 2_500, 4_000, 5_000, 6_500, 7_500, 9_000].map { plain(SloVoice.historyDay(day, steps: $0, goal: 10_000, status: .missed, isToday: false)) },
                       ["1.500 passi, quasi un quarto di strada.", "2.500 passi, più di un quarto di strada.", "4.000 passi, quasi metà strada.", "5.000 passi, più di metà strada.",
                        "6.500 passi, quasi tre quarti di strada.", "7.500 passi, più di tre quarti di strada.", "9.000 passi, quasi all'obiettivo."].map { "Sabato: " + $0 })
    }

    func testSituations() {
        XCTAssertEqual(day(0, at: 8, data: false).situation, .noData)
        XCTAssertEqual(day(50, at: 8).situation, .morning)
        XCTAssertEqual(day(1_500, at: 10).situation, .towards)
        XCTAssertEqual(day(2_100, at: 10).situation, .near)
        XCTAssertEqual(day(2_600, at: 10).situation, .stopTaken)
        XCTAssertEqual(day(3_500, at: 10).situation, .towards)
        // told at one opening only: at the next one she was already past it
        XCTAssertEqual(day(2_600, at: 10, before: 2_000).situation, .stopTaken)
        XCTAssertEqual(day(2_600, at: 10, before: 2_600).situation, .towards)
        XCTAssertEqual(day(2_600, at: 10, before: 2_500).situation, .towards)
        XCTAssertEqual(day(8_000, at: 15).situation, .lastStretch)
        // the usual, only where nothing else is to be said
        XCTAssertEqual([nil, .level, .ahead(700), .behind(700)].map { day(1_500, at: 16, usual: $0).situation }, [.towards, .towards, .ahead, .behind])
        XCTAssertEqual(day(20, at: 13).situation, .towards)
        for (steps, hour) in [(50, 8), (2_100, 10), (2_600, 10), (8_000, 15), (8_000, 19), (3_000, 19), (3_000, 20), (3_000, 23), (3_000, 1), (10_000, 15)] {
            XCTAssertEqual(day(steps, at: hour, usual: .behind(700)).situation, day(steps, at: hour).situation, "\(steps) \(hour)")
        }
        XCTAssertEqual(day(8_000, at: 19).situation, .eveningNear)
        XCTAssertEqual(day(3_000, at: 19).situation, .eveningFar)
        XCTAssertEqual(day(3_000, at: 23).situation, .night)
        // after midnight she sleeps (T-085)
        XCTAssertEqual([day(12_000, at: 3), day(10_000, at: 0), day(0, at: 6)].map(\.situation), [.night, .night, .night])
        XCTAssertEqual(day(12_000, at: 21).situation, .night)
        XCTAssertTrue(SloDay.isNight(minuteOfDay: 6 * 60 + 29)); XCTAssertFalse(SloDay.isNight(minuteOfDay: 6 * 60 + 30))
        XCTAssertFalse(SloDay.isNight(minuteOfDay: 22 * 60 - 1)); XCTAssertTrue(SloDay.isNight(minuteOfDay: 22 * 60))
        XCTAssertEqual(day(10_000, at: 15).situation, .done)
        XCTAssertEqual(day(10_600, at: 15).situation, .beyond)
        XCTAssertEqual(day(8_000, at: 21, streak: 5, jolly: true).situation, .push)
        XCTAssertEqual(day(8_000, at: 21, streak: 5, breaks: true).situation, .riskWithoutJolly)
        XCTAssertEqual(day(8_000, at: 19, streak: 5, breaks: true).situation, .eveningNear)
        XCTAssertEqual(day(0, at: 9, goal: 0).situation, .done)
    }

    /// «Siamo a metà!» from 50% to 55% of the goal, whenever the app was last opened; the same for the other two (T-059).
    func testAStopIsToldOnlyNearIt() {
        func said(_ steps: Int, goal: Int = 10_000, before: Int? = 0) -> String {
            plain(SloVoice.lines(day(steps, at: 15, goal: goal, before: before), name: nil, address: .neutral)[0])
        }
        let half = "Siamo a metà! L'altra metà è più corta."
        XCTAssertEqual([4_999, 5_000, 5_500, 5_501, 6_240].map { said($0) == half }, [false, true, true, false, false])
        XCTAssertEqual(said(5_501), "Ancora 1.999 passi e siamo a tre quarti.")
        XCTAssertEqual(said(6_240), "Ancora 1.260 passi e siamo a tre quarti.")
        XCTAssertEqual([4_000, 4_400, 4_401].map { said($0, goal: 8_000) == half }, [true, true, false])
        XCTAssertEqual([2_499, 2_500, 3_000, 3_001, 3_500].map { said($0) == "Un quarto è fatto! Avanti così." }, [false, true, true, false, false])
        XCTAssertEqual([7_499, 7_500, 8_000, 8_001, 8_500].map { said($0) == "Tre quarti fatti! Manca l'ultimo tratto." }, [false, true, true, false, false])
        // a short goal, without knowing the last opening: 150 steps are too many
        XCTAssertEqual([500, 550, 551, 650].map { said($0, goal: 1_000, before: nil) == half }, [true, true, false, false])
    }

    /// Slo's phrases on the stops only in their stretch of road.
    func testStopWordsFollowTheRoad() {
        XCTAssertEqual(day(4_990, at: 10, before: 0).situation, .near)
        XCTAssertEqual(day(20, at: 10, goal: 2_000).situation, .towards)
        for goal in [150, 1_000, 2_000, 3_333, 10_000, 30_000] {
            let road = Road(goal: goal), nearly = ["Quasi a un quarto", "Quasi a metà", "Quasi a tre quarti"]
            for steps in stride(from: 0, to: goal, by: max(1, goal / 400)) {
                for hour in [8, 13, 17] {
                    for before in [nil, 0, steps] {
                        let d = day(steps, at: hour, goal: goal, before: before), past = road.stops.first { road.isPast($0, steps: steps) }
                        if let stop = d.justTaken { XCTAssertEqual(past, stop, "\(steps)/\(goal)") }
                        if before == 0, steps > 0, let past, road.isAt(past, steps: steps) { XCTAssertNotNil(d.justTaken, "\(steps)/\(goal)") }
                        for line in SloVoice.lines(d, name: nil, address: .neutral).map({ it($0) }) where line.hasPrefix("Quasi a") {
                            let near = road.stops.first { road.isNear($0, steps: steps) }
                            XCTAssertTrue(near.map { line.hasPrefix(nearly[$0.index]) } == true, "\(steps)/\(goal): \(line)")
                        }
                    }
                }
            }
        }
    }

    func testLines() {
        func line(_ d: SloDay, _ n: Int, name: String? = "Marta", _ a: Address = .feminine) -> String {
            plain(SloVoice.lines(d, name: name, address: a)[n])
        }
        func all(_ d: SloDay) -> [String] { SloVoice.lines(d, name: nil, address: .neutral).map { plain($0) } }
        XCTAssertEqual(line(day(0, at: 8), 0), "Buongiorno, Marta! Partiamo piano, come piace a me.")
        XCTAssertEqual(all(day(0, at: 8)), ["Buongiorno! Partiamo piano, come piace a me.", "Oggi sono 10.000 passi. Io sono pronta."])
        let two = ["Ancora 1.500 passi e siamo a tre quarti.", "Cammina ancora 15 minuti e siamo a tre quarti."]
        XCTAssertEqual(all(day(6_000, at: 15)), two)
        XCTAssertEqual(all(day(6_000, at: 15, usual: .level)), two + ["Sei in linea col tuo solito."])
        XCTAssertEqual(all(day(6_000, at: 15, usual: .ahead(1_300))), ["Sei avanti: 1.300 passi più del solito."])
        XCTAssertEqual(all(day(1_500, at: 16, usual: .behind(1_200))),
                       ["C'è tempo. Cammina ancora 10 minuti e siamo a un quarto.", "1.200 passi meno del solito. Cammina 12 minuti e sei in pari."])
        XCTAssertEqual(all(day(7_499, at: 15)), ["Quasi a tre quarti: ancora 1 passo."])
        XCTAssertEqual(all(day(8_000, at: 15)), ["Ancora 2.000 passi e siamo all'obiettivo.", "Cammina ancora 20 minuti e siamo all'obiettivo."])
        XCTAssertEqual(SloVoice.lines(day(9_000, at: 15), name: nil, address: .neutral).map { it($0) }, ["Quasi finito! Ancora *1.000* passi."])
        XCTAssertEqual(line(day(5_000, at: 15), 0), "Siamo a metà! L'altra metà è più corta.")
        XCTAssertEqual(line(day(2_550, at: 15), 0), "Un quarto è fatto! Avanti così.")
        XCTAssertEqual(line(day(2_950, at: 15, goal: 3_900), 0), "Tre quarti fatti! Manca l'ultimo tratto.")
        // from 18 to 20
        XCTAssertEqual(all(day(8_000, at: 19)), ["Un giro di 20 minuti e per oggi abbiamo finito."])
        XCTAssertEqual(all(day(9_950, at: 19)), ["Un giro di 1 minuto e per oggi abbiamo finito."])
        XCTAssertEqual(all(day(3_000, at: 19, usual: .level)), ["Ogni passo conta, anche stasera."])
        XCTAssertEqual(all(day(3_000, at: 19, usual: .ahead(500))), ["Ogni passo conta, anche stasera.", "Sei avanti: 500 passi più del solito."])
        XCTAssertEqual(all(day(8_000, at: 18, usual: .behind(500)))[1], "500 passi meno del solito. Cammina 5 minuti e sei in pari.")
        // night, and after midnight only good night: nothing about the day that is over
        XCTAssertEqual(line(day(3_000, at: 23), 0), "Buonanotte, Marta. A domani.")
        XCTAssertEqual(all(day(3_000, at: 23)), ["Buonanotte. A domani.", "Oggi va così. Domani si riparte."])
        XCTAssertEqual(all(day(10_200, at: 23)), ["Buonanotte. A domani."])
        XCTAssertEqual([day(0, at: 0), day(3_000, at: 3), day(10_000, at: 5), day(12_000, at: 6)].map(all), Array(repeating: ["Buonanotte. A domani."], count: 4))
        XCTAssertEqual(plain(SloVoice.asleep(name: "Marta").phrase), "Buonanotte, Marta. A domani.")
        XCTAssertEqual(SloVoice.asleep(name: nil), SloVoice.home(day(3_000, at: 1), name: nil, address: .neutral, day: 1))
        // up all night, at New Year
        var up = day(300, at: 1)
        up.staysUp = true
        XCTAssertEqual(all(up), ["Oggi sono 10.000 passi. Io sono pronta."])
        XCTAssertNil(SloVoice.refreshed("night.1", day(0, at: 1), name: nil, address: .neutral))
        XCTAssertEqual(line(day(10_000, at: 15), 0), "Obiettivo raggiunto! Brava, Marta.")
        XCTAssertEqual(line(day(10_000, at: 15), 0, .masculine), "Obiettivo raggiunto! Bravo, Marta.")
        XCTAssertEqual(line(day(10_000, at: 15), 0, .neutral), "Obiettivo raggiunto! Ottimo, Marta.")
        XCTAssertEqual(SloVoice.touch().map { it($0) }, ["Vado piano, ma arrivo sempre.", "Un passo tuo, un passo mio.", "Che freddo! Camminando passa.", "Ti piace la sciarpa?"])
        XCTAssertEqual(it(SloVoice.ready(name: "Marta", address: .feminine)), "Pronta, *Marta*?\nSi parte!")
        XCTAssertEqual(it(SloVoice.ready(name: nil, address: .neutral)), "Si parte!")
    }

    /// A goal much lower than the usual: never more steps than the goal still asks (T-051).
    func testBehindNeverAsksMoreThanTheGoal() {
        func all(_ steps: Int, at hour: Int, goal: Int = 3_000, behind n: Int) -> [String] {
            SloVoice.lines(day(steps, at: hour, goal: goal, before: steps, usual: .behind(n)), name: nil, address: .neutral).map { plain($0) }
        }
        let time = "C'è tempo. Cammina ancora 7 minuti e siamo a metà.", evening = "Un giro di 22 minuti e per oggi abbiamo finito."
        let behind = "2.200 passi meno del solito. Cammina 22 minuti e sei in pari."
        XCTAssertEqual([2_200, 2_300, 8_500].map { all(800, at: 15, behind: $0) }, [[time, behind], [time], [time]])
        XCTAssertEqual([2_200, 2_300, 8_500].map { all(800, at: 19, behind: $0) }, [[evening, behind], [evening], [evening]])
        XCTAssertEqual(all(500, at: 18, goal: 6_000, behind: 5_600), ["Ogni passo conta, anche stasera."])
        // whatever the hour, the number said never goes past the goal
        for hour in 0..<24 { for steps in stride(from: 0, to: 3_000, by: 50) { for n in stride(from: 500, through: 9_000, by: 500) {
            for line in SloVoice.lines(day(steps, at: hour, goal: 3_000, usual: .behind(n)), name: nil, address: .neutral) where line.key == "slo.behind" {
                XCTAssertLessThanOrEqual(n, 3_000 - steps, "\(steps) \(hour)")
            }
        } } }
    }

    /// From 20 to 22 she pushes, whatever the usual (D-073).
    func testSheAlwaysPushesFromEight() {
        func all(_ d: SloDay) -> [String] { SloVoice.lines(d, name: nil, address: .neutral).map { plain($0) } }
        let near = "Dai, ti mancano 1.000 passi, bastano 10 minuti.", far = "Dai, anche 10 minuti contano: sono 1.000 passi in più."
        XCTAssertEqual(all(day(9_000, at: 20)), [near])
        XCTAssertEqual(all(day(9_999, at: 21, minute: 59)), ["Dai, ti manca 1 passo, basta 1 minuto."])
        // 45 minutes, and one step more
        XCTAssertEqual([day(5_500, at: 20), day(5_499, at: 20)].map(\.situation), [.push, .pushFar])
        XCTAssertEqual(all(day(3_000, at: 20)), [far])
        for usual in [nil, .level, .ahead(900), .behind(900)] as [Usual.Standing?] {
            // before the stop just taken, «quasi a…» and the last stretch
            for steps in [2_100, 2_600, 5_000, 8_000, 9_950] {
                XCTAssertTrue([.push, .pushFar].contains(day(steps, at: 20, before: 0, usual: usual).situation), "\(steps)")
            }
        }
        XCTAssertEqual([day(9_000, at: 19, minute: 59), day(9_000, at: 22)].map(\.situation), [.eveningNear, .night])
        // the streak at risk: with no Jolly, only if little is missing; with one, from 21 and if much is missing
        XCTAssertEqual(all(day(9_000, at: 20, streak: 5, breaks: true)), [near, "Ancora 1.000 passi e la serie arriva a 6 giorni."])
        XCTAssertEqual(all(day(3_000, at: 21, streak: 5, breaks: true)), [far])
        XCTAssertEqual(all(day(3_000, at: 21, streak: 5, jolly: true)), [far, "Se ti fermi qui, un Jolly salva la serie."])
        XCTAssertEqual(all(day(3_000, at: 20, streak: 5, jolly: true, minute: 59)), [far])
        XCTAssertEqual(all(day(9_000, at: 21, streak: 5, jolly: true)), [near])
        XCTAssertEqual([42, 44, 45, 118].map { SloDay.inTenMinutes(stepsPerMinute: $0) }, [400, 400, 500, 1_200])
    }

    /// Never the same twice in a row, never «zero steps», no placeholder left, no broken red marks.
    func testEveryLineIsClean() {
        var last: String?
        for d in 0..<40 {
            for hour in [0, 6, 9, 13, 16, 19, 21, 23] {
                for steps in [0, 90, 2_200, 2_550, 4_000, 7_600, 8_400, 9_990, 10_000, 12_000] {
                    for name in [nil, "Marta"] {
                        let now = day(steps, at: hour, usual: [nil, .level, .ahead(600), .behind(1_100)][d % 4])
                        let line = SloVoice.home(now, name: name, address: .neutral, day: d, avoiding: last)
                        if SloVoice.lines(now, name: nil, address: .neutral).count > 1 { XCTAssertNotEqual(line.id, last) }
                        let marked = it(line.phrase)
                        XCTAssertFalse(marked.contains("{") || marked.contains("%"), marked)
                        XCTAssertFalse(plain(line.phrase).contains(" 0 "), marked)
                        XCTAssertEqual(marked.filter { $0 == "*" }.count % 2, 0)
                        XCTAssertEqual(SloVoice.refreshed(line.id, now, name: name, address: .neutral), line)
                        last = line.id
                    }
                }
            }
        }
    }

    /// The ribbon under the road goes when Slo says the minutes to the goal, and only then; they are the same it would say (D-076).
    func testMinutesToTheGoalAreSaidOnce() {
        var telling: Set<String> = []
        for hour in 0..<24 {
            for steps in stride(from: 0, through: 10_500, by: 70) + [9_999] {
                for speed in [3.0, 5.5, 10] {
                    let plan = Plan(goal: 10_000, steps: steps, speed: speed)
                    for usual in [nil, .level, .ahead(600), .behind(1_100)] as [Usual.Standing?] {
                        for streak in [0, 5] {
                            let now = SloDay(steps: steps, goal: 10_000, stepsPerMinute: plan.cadence, minuteOfDay: hour * 60, streak: streak, willBreak: streak > 0, stepsBefore: steps, standing: usual)
                            for (i, phrase) in SloVoice.lines(now, name: nil, address: .neutral).enumerated() where SloLine(id: "\(i)", phrase: phrase).tellsGoalMinutes {
                                telling.insert(phrase.key)
                                XCTAssertFalse(plan.isDone)
                                XCTAssertTrue(phrase.key == "slo.push.last" ? plan.minutes == 1 : phrase.values.contains(.number(plan.minutes)), "\(phrase) \(plan.minutes)")
                            }
                        }
                    }
                }
            }
        }
        XCTAssertEqual(telling, SloTexts.goalMinutes)
        // steps to the goal, minutes to a stop or to the usual: another count
        for key in ["slo.steps.goal", "slo.walk.three", "slo.time.three", "slo.almost", "slo.behind", "slo.risk", "slo.ten"] {
            XCTAssertFalse(SloLine(id: "", phrase: Phrase(key)).tellsGoalMinutes, key)
        }
    }

    func testHistoryAndNotifications() {
        XCTAssertEqual(plain(SloVoice.historyDay(.text("Oggi"), steps: 11_000, goal: 10_500, status: .reached, isToday: true)),
                       "Oggi obiettivo raggiunto: 11.000 passi.")
        XCTAssertEqual(plain(SloVoice.historyDay(.text("Oggi"), steps: 7_200, goal: 10_500, status: .inProgress, isToday: true)),
                       "Oggi siamo a 7.200 passi, per ora.")
        XCTAssertEqual(plain(SloVoice.historyDay(.text("Sabato"), steps: 8_120, goal: 10_000, status: .missed, isToday: false)),
                       "Sabato: 8.120 passi, più di tre quarti di strada.")
        XCTAssertEqual(plain(SloVoice.historyDay(.text("Sabato"), steps: 900, goal: 10_000, status: .missed, isToday: false)),
                       "Sabato: 900 passi.")
        XCTAssertEqual(plain(SloVoice.historyDay(.text("Lunedì"), steps: nil, goal: 10_000, status: .saved, isToday: false)),
                       "Lunedì: ci ha pensato un Jolly.")
        XCTAssertEqual(plain(SloVoice.historyDay(.text("Lunedì"), steps: nil, goal: 10_000, status: nil, isToday: false)),
                       "Lunedì: di quel giorno non so niente.")
        XCTAssertEqual(it(SloVoice.event(StreakEvent(kind: .jollyUsed, day: "2026-12-21", streak: 22, jolly: 2), steps: 0)).body,
                       "La serie di 22 giorni è salva. Te ne restano 2.")
        func used(_ streak: Int, _ jolly: Int) -> String { it(SloVoice.event(StreakEvent(kind: .jollyUsed, day: "", streak: streak, jolly: jolly), steps: 0)).body }
        XCTAssertEqual([used(22, 1), used(1, 2), used(1, 1), used(22, 0), used(1, 0)],
                       ["La serie di 22 giorni è salva. Te ne resta 1.", "La serie di 1 giorno è salva. Te ne restano 2.", "La serie di 1 giorno è salva. Te ne resta 1.",
                        "La serie di 22 giorni è salva.", "La serie di 1 giorno è salva."])
        XCTAssertEqual(it(SloVoice.event(StreakEvent(kind: .jollyEarned, day: "", streak: 15, jolly: 3), steps: 0)), ReminderContent(title: "Un Jolly per te!", body: "15 giorni di fila. Ora ne hai 3."))
        XCTAssertEqual(SloVoice.cleanName("  Ma*rta\n "), "Marta")
        XCTAssertEqual(SloVoice.cleanName("Massimiliano Bartolomeo Pierfrancesco"), "Massimiliano Bartolomeo")
    }

    func testJollyUsedSaysTheTrueDay() {
        var cal = Calendar(identifier: .gregorian)
        cal.timeZone = TimeZone(identifier: "Europe/Rome")!
        let now = cal.date(from: DateComponents(year: 2026, month: 12, day: 23, hour: 14))!
        func say(_ day: String, _ streak: Int = 22) -> String { Catalogs.shared.italian(SloVoice.jollyUsed(day: day, streak: streak, now: now, calendar: cal), calendar: cal) }
        XCTAssertEqual(say("2026-12-22"), "Ieri l'obiettivo era lontano, ma la serie di *22 giorni* è salva.")
        XCTAssertEqual(say("2026-12-22", 1), "Ieri l'obiettivo era lontano, ma la serie di *1 giorno* è salva.")
        XCTAssertEqual(say("2026-12-20"), "Domenica l'obiettivo era lontano, ma la serie di *22 giorni* è salva.")
        XCTAssertEqual(say("2026-12-13"), "Domenica 13 dicembre l'obiettivo era lontano, ma la serie di *22 giorni* è salva.")
    }

    func testLight() {
        func light(_ t: SloTheme, _ h: Int, _ m: Int = 0, dark: Bool = false) -> SloLight { .of(t, minuteOfDay: h * 60 + m, phoneIsDark: dark) }
        XCTAssertEqual([light(.system, 6, 29), light(.system, 6, 30), light(.system, 17, 59)], [.night, .day, .day])
        XCTAssertEqual([light(.system, 18), light(.system, 20, 29), light(.system, 20, 30)], [.evening, .evening, .night])
        XCTAssertEqual([light(.system, 12, dark: true), light(.day, 12, dark: true), light(.clock, 12, dark: true)], [.night, .day, .day])
        XCTAssertEqual([light(.clock, 6, 59), light(.clock, 7), light(.clock, 18), light(.clock, 18, 59), light(.clock, 19)],
                       [.night, .day, .evening, .evening, .night])
        XCTAssertEqual([light(.day, 19), light(.day, 23), light(.night, 12)], [.day, .day, .night])
    }
}

/// Slo's bed time and what is left of 1.3's notifications (T-040).
final class OldVoiceTests: XCTestCase {
    private var calendar: Calendar { var c = Calendar(identifier: .gregorian); c.timeZone = TimeZone(identifier: "Europe/Rome")!; return c }
    private func date(_ day: Int, _ hour: Int = 9) -> Date { calendar.date(from: DateComponents(year: 2026, month: 12, day: day, hour: hour))! }

    func testBedTime() {
        // until half past six, with the goal or without (T-085)
        for done in [false, true] {
            for m in [0, 10, 3 * 60, 6 * 60 + 29] { XCTAssertTrue(SloDay.sleeps(minuteOfDay: m, done: done), "\(m)") }
            for m in [6 * 60 + 30, 12 * 60, 20 * 60 + 29] { XCTAssertFalse(SloDay.sleeps(minuteOfDay: m, done: done), "\(m)") }
        }
        XCTAssertFalse(SloDay.sleeps(minuteOfDay: 21 * 60 + 59, done: false))
        XCTAssertTrue(SloDay.sleeps(minuteOfDay: 22 * 60, done: false))
        XCTAssertTrue(SloDay.sleeps(minuteOfDay: 23 * 60 + 59, done: true))
        XCTAssertFalse(SloDay.sleeps(minuteOfDay: 20 * 60 + 29, done: true))
        XCTAssertTrue(SloDay.sleeps(minuteOfDay: 20 * 60 + 30, done: true))
    }

    func testAsleepOnlyNightWords() {
        for steps in [0, 2_600, 5_100, 9_800, 10_000, 10_300, 12_500, 25_000] {
            for m in stride(from: 0, to: 24 * 60, by: 5) {
                let d = SloDay(steps: steps, goal: 10_000, stepsPerMinute: 100, minuteOfDay: m, streak: 22, willUseJolly: steps < 10_000, stepsBefore: 0)
                let asleep = SloDay.sleeps(minuteOfDay: m, done: steps >= 10_000)
                XCTAssertEqual(d.situation == .night, asleep, "\(steps) \(m)")
                for i in 0..<4 where asleep {
                    let line = plain(SloVoice.home(d, name: "Marta", address: .neutral, day: i).phrase)
                    XCTAssertTrue((["Buonanotte, Marta. A domani."] + (steps < 10_000 && m > 12 * 60 ? ["Oggi va così. Domani si riparte."] : [])).contains(line), line)
                }
            }
        }
    }

    func testStreakBeforeToday() {
        let start = calendar.startOfDay(for: date(20)), days = [20, 21, 22].map { calendar.startOfDay(for: date($0)) }
        func streak(today: Int) -> StreakState {
            var steps = Dictionary(uniqueKeysWithValues: days.map { ($0, 9_000) })
            steps[calendar.startOfDay(for: date(23))] = today
            return StreakEngine.compute(start: start, steps: steps, goals: GoalHistory(initialGoal: 8_500), now: date(23, 18), calendar: calendar)
        }
        let today = calendar.startOfDay(for: date(23)), tomorrow = calendar.startOfDay(for: date(24))
        XCTAssertEqual([false, true].map { streak(today: 4_000).shownStreak(arrived: $0, today: today) }, [3, 3])
        XCTAssertEqual([false, true].map { streak(today: 8_500).shownStreak(arrived: $0, today: today) }, [3, 4])
        // the morning after, before Health is read again: yesterday counts
        XCTAssertEqual(streak(today: 8_500).shownStreak(arrived: false, today: tomorrow), 4)
    }

    /// The Jolly of the 15th day comes with the flag, like the streak.
    func testJollyBeforeTheFlag() {
        let today = calendar.startOfDay(for: date(23)), tomorrow = calendar.startOfDay(for: date(24))
        func state(days n: Int, today steps: Int) -> StreakState {
            var all = Dictionary(uniqueKeysWithValues: (1..<n).map { (calendar.startOfDay(for: date(23 - $0)), 9_000) })
            all[today] = steps
            return StreakEngine.compute(start: calendar.startOfDay(for: date(24 - n)), steps: all, goals: GoalHistory(initialGoal: 8_500), now: date(23, 18), calendar: calendar)
        }
        XCTAssertEqual([false, true].map { state(days: 15, today: 9_000).shownJolly(arrived: $0, today: today) }, [3, 4])
        XCTAssertEqual([false, true].map { state(days: 15, today: 4_000).shownJolly(arrived: $0, today: today) }, [3, 3])
        XCTAssertEqual([false, true].map { state(days: 14, today: 9_000).shownJolly(arrived: $0, today: today) }, [3, 3])
        // earned yesterday
        XCTAssertEqual([false, true].map { state(days: 16, today: 9_000).shownJolly(arrived: $0, today: today) }, [4, 4])
        XCTAssertEqual(state(days: 15, today: 9_000).shownJolly(arrived: false, today: tomorrow), 4)
    }

    func testActions() {
        let roast = "stepteller.roast.2026-12-23.1742", reminder = "stepteller.reminder.2026-12-24", event = "stepteller.event.used.2026-12-22"
        for delivered in [false, true] {
            XCTAssertEqual(OldVoicePlan.action(id: roast, marked: false, delivered: delivered), .remove)
            XCTAssertEqual(OldVoicePlan.action(id: reminder, marked: true, delivered: delivered), .keep)
            XCTAssertEqual(OldVoicePlan.action(id: event, marked: true, delivered: delivered), .keep)
            XCTAssertEqual(OldVoicePlan.action(id: "something.else", marked: false, delivered: delivered), .keep)
        }
        XCTAssertEqual(OldVoicePlan.action(id: reminder, marked: false, delivered: false), .rewrite)
        XCTAssertEqual(OldVoicePlan.action(id: event, marked: false, delivered: false), .rewrite)
        XCTAssertEqual(OldVoicePlan.action(id: reminder, marked: false, delivered: true), .remove)
        // switched off in Settings: not written again; each switch counts for its own only
        XCTAssertEqual(OldVoicePlan.action(id: reminder, marked: false, delivered: false, reminders: false), .remove)
        XCTAssertEqual(OldVoicePlan.action(id: event, marked: false, delivered: false, events: false), .remove)
        XCTAssertEqual(OldVoicePlan.action(id: event, marked: false, delivered: false, reminders: false), .rewrite)
    }

    /// Whatever level, frequency and seed 1.3 had, its identifiers are among those removed without asking.
    func testEveryRoastIsNamed() {
        let ids = Set(OldVoicePlan.roastIDs(now: date(23), calendar: calendar))
        XCTAssertEqual(ids.count, 3 * 601)
        for level in [NastyLevel.piccante, .nasty] {
            for frequency in RoastFrequency.allCases {
                for salt in 0..<200 {
                    for minute in RoastPlan.minutes(level: level, frequency: frequency, seed: RoastPlan.seed(day: "2026-12-23", salt: UInt64(salt))) {
                        XCTAssertTrue(ids.contains(RoastPlan.identifier(day: "2026-12-23", minute: minute)))
                    }
                }
            }
        }
        XCTAssertTrue(ids.contains("stepteller.roast.2026-12-23.1000"))
        XCTAssertTrue(ids.contains("stepteller.roast.2026-12-22.2000"))
        XCTAssertFalse(ids.contains { !$0.hasPrefix(RoastPlan.notificationPrefix) })
    }

    /// Not over while a reminder written by 1.3 (today and six days more) may still be waiting.
    func testOverOnlyWhenNothingCanBeLeft() {
        for day in 16...23 { XCTAssertFalse(OldVoicePlan.isOver(since: "2026-12-16", now: date(day, 23), calendar: calendar), "\(day)") }
        XCTAssertTrue(OldVoicePlan.isOver(since: "2026-12-16", now: date(24, 0), calendar: calendar))
        XCTAssertFalse(OldVoicePlan.isOver(since: "2026-12-30", now: date(24), calendar: calendar))      // clock set back
    }
}
