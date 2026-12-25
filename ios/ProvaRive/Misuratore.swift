import MetalKit
import UIKit

/// Counts the frames of the Rive view where they really are: at the screen (T-038).
///
/// Rive draws from its own thread, so a display link of ours would only say that the main thread is free. Here every
/// drawable the Metal layer hands out reports when it was shown (`presentedTime`, given by the system).
/// The Simulator has no such report: there the instant is the one at which the frame was asked for (`dalloSchermo` false),
/// and the numbers say nothing about an iPhone.
final class Misuratore: @unchecked Sendable {
    private let lucchetto = NSLock()
    private var inCorso = false
    private var tratto = Statistiche()
    private var recenti: [Double] = []
    private var chiesti = 0
    private var mostrati = 0

    // MARK: reading (main thread)

    /// Starts a new stretch and gives back the one just ended. If it was already counting, there is no hole between the
    /// two: a stutter while the screen changes is counted (in the new one).
    @discardableResult
    func nuovoTratto() -> Statistiche {
        lucchetto.withLock {
            let finito = tratto
            tratto = inCorso ? Statistiche(dopo: finito) : Statistiche()
            inCorso = true
            return finito
        }
    }

    /// Stops counting (scene still, being restarted, app in the background): the gap is not a lost frame.
    @discardableResult
    func ferma() -> Statistiche {
        lucchetto.withLock {
            var finito = tratto
            if inCorso { finito.chiudi(CACurrentMediaTime()) }
            tratto = Statistiche()
            recenti = []
            inCorso = false
            return finito
        }
    }

    var attuale: Statistiche { lucchetto.withLock { tratto } }

    /// Frames shown in the last second.
    func ultimoSecondo() -> Int {
        let ora = CACurrentMediaTime()
        return lucchetto.withLock { recenti.filter { $0 > ora - 1 && $0 <= ora }.count }
    }

    /// Whether the instants come from the screen; nil until some frames have gone by.
    var dalloSchermo: Bool? {
        lucchetto.withLock { chiesti < 30 ? nil : mostrati > chiesti / 2 }
    }

    // MARK: hook on the Metal layer

    /// Hooks the Metal layer inside `vista` (the `RiveUIView`). False if there is none yet.
    @MainActor
    func aggancia(a vista: UIView) -> Bool {
        guard let livello = Self.livelloMetal(in: vista) else { return false }
        if agganciato === livello { return true }
        guard Self.sostituisci(livello, con: { [weak self] in self?.consegnato($0) }) else { return false }
        agganciato = livello
        return true
    }
    @MainActor private weak var agganciato: CAMetalLayer?

    @MainActor
    private static func livelloMetal(in vista: UIView) -> CAMetalLayer? {
        if let livello = vista.layer as? CAMetalLayer { return livello }
        for figlia in vista.subviews { if let trovato = livelloMetal(in: figlia) { return trovato } }
        return nil
    }

    /// Gives this one layer a subclass whose `nextDrawable` also tells `avviso`: no other layer is touched.
    private static func sostituisci(_ livello: CAMetalLayer, con avviso: @escaping (CAMetalDrawable) -> Void) -> Bool {
        let selettore = #selector(CAMetalLayer.nextDrawable)
        guard let base = object_getClass(livello), let metodo = class_getInstanceMethod(base, selettore) else { return false }
        typealias Originale = @convention(c) (AnyObject, Selector) -> AnyObject?
        let originale = unsafeBitCast(method_getImplementation(metodo), to: Originale.self)
        contatore += 1
        guard let nuova = objc_allocateClassPair(base, "ProvaRiveLivello\(contatore)", 0) else { return false }
        let blocco: @convention(block) (AnyObject) -> AnyObject? = { questo in
            let consegnato = originale(questo, selettore)
            if let d = consegnato as? CAMetalDrawable { avviso(d) }
            return consegnato
        }
        class_addMethod(nuova, selettore, imp_implementationWithBlock(blocco), method_getTypeEncoding(metodo))
        objc_registerClassPair(nuova)
        object_setClass(livello, nuova)
        return true
    }
    nonisolated(unsafe) private static var contatore = 0

    private func consegnato(_ disegno: CAMetalDrawable) {
        lucchetto.withLock { chiesti += 1 }
        #if targetEnvironment(simulator)
        registra(CACurrentMediaTime())
        #else
        disegno.addPresentedHandler { [weak self] d in
            // 0: the system threw the frame away; the hole it leaves is counted by the next one
            guard let self, d.presentedTime > 0 else { return }
            self.lucchetto.withLock { self.mostrati += 1 }
            self.registra(d.presentedTime)
        }
        #endif
    }

    private func registra(_ istante: Double) {
        lucchetto.withLock {
            guard inCorso else { return }
            tratto.aggiungi(istante)
            recenti.append(istante)
            if recenti.count > 300 { recenti.removeFirst(150) }
        }
    }
}

/// What the phone says about itself: what is needed to read the numbers.
@MainActor
enum Telefono {
    /// Memory of the app as iOS counts it (the one it closes apps for), in MB.
    static var memoria: Double {
        var dati = task_vm_info_data_t()
        var quanti = mach_msg_type_number_t(MemoryLayout<task_vm_info_data_t>.size / MemoryLayout<natural_t>.size)
        let esito = withUnsafeMutablePointer(to: &dati) {
            $0.withMemoryRebound(to: integer_t.self, capacity: Int(quanti)) {
                task_info(mach_task_self_, task_flavor_t(TASK_VM_INFO), $0, &quanti)
            }
        }
        return esito == KERN_SUCCESS ? Double(dati.phys_footprint) / 1_048_576 : 0
    }

    static var modello: String {
        #if targetEnvironment(simulator)
        return "SIMULATORE " + (ProcessInfo.processInfo.environment["SIMULATOR_MODEL_IDENTIFIER"] ?? "")
        #else
        var info = utsname()
        uname(&info)
        return withUnsafeBytes(of: &info.machine) { String(decoding: $0.prefix { $0 != 0 }, as: UTF8.self) }
        #endif
    }

    static var calore: String {
        switch ProcessInfo.processInfo.thermalState {
        case .nominal: "normale"
        case .fair: "tiepido"
        case .serious: "caldo"
        case .critical: "molto caldo"
        @unknown default: "?"
        }
    }

    static var risparmio: Bool { ProcessInfo.processInfo.isLowPowerModeEnabled }
}
