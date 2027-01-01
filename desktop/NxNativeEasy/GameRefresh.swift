import SwiftUI
import AppKit

struct ShaderPlan: Decodable {
    let plan: String?
    let bytes: Int64?
    let token: String?
    let saved: Int64?

    static func run(_ repo: URL, _ folder: URL, _ arguments: [String]) async -> ShaderPlan? {
        await Task.detached(priority: .utility) {
            let task = Process(), pipe = Pipe()
            task.executableURL = PortableRuntime.python
            task.environment = PortableRuntime.environment()
            task.arguments = [repo.appendingPathComponent("scripts/refresh_cache.py").path, folder.path] + arguments
            task.standardOutput = pipe
            task.standardError = FileHandle.nullDevice
            do {
                try task.run()
                let data = pipe.fileHandleForReading.readDataToEndOfFile()
                task.waitUntilExit()
                guard task.terminationStatus == 0 else { return nil }
                return try JSONDecoder().decode(ShaderPlan.self, from: data)
            } catch { return nil }
        }.value
    }

    static func message(_ key: String) -> String {
        switch key {
        case "missing": return "No hay gráficos preparados para este destino."
        case "chain": return "El motor cambió. Hay que preparar los gráficos de nuevo."
        case "tables": return "Se pueden recuperar las tablas desde los gráficos guardados."
        case "candidate": return "Hay gráficos guardados. Se reutilizarán si coinciden con tus archivos."
        case "compressed": return "Easy descomprimirá los gráficos y comprobará si siguen vigentes."
        case "incomplete": return "La caché está incompleta. Easy comprobará qué puede recuperar."
        default: return "El motor comprobará los gráficos al preparar el juego."
        }
    }
}

struct GraphicsPreview: View {
    let repo, folder: URL
    let title, target: String
    let text: (String) -> String
    @State private var key: String?
    var body: some View {
        Label(text(key.map(ShaderPlan.message) ?? "Revisando los gráficos…"),
              systemImage: key == "candidate" ? "checkmark.circle" : "cpu")
            .font(.callout).foregroundStyle(EasyDesign.muted)
            .fixedSize(horizontal:false,vertical:true)
            .task(id: folder.path + title + target) {
                key = nil
                let value = await ShaderPlan.run(repo,folder,["--plan",title,target])
                if !Task.isCancelled { key = value?.plan ?? "unknown" }
            }
    }
}

struct RefreshItem: Identifiable {
    let folder: URL
    let title, name, target: String
    let split: Bool
    let record: Data
    var unchanged: Bool {
        let url = folder.appendingPathComponent("nxnative-" + target + ".json")
        return (try? boundedLibraryData(url)) == record
    }
    var id: String { folder.path + "/" + target }
    var platform: String { target == "mac" ? "Mac" : "iPhone / iPad" }

    static func choices(_ games: [OwnedGameOutput], catalog: [CatalogGame]) -> [Self] {
        var result: [Self] = []
        var seen = Set<String>()
        for game in games where !game.missing {
            guard let title = game.titleID else { continue }
            let name = catalog.first { $0.id == title }?.name ?? game.folder.lastPathComponent
            for target in ["mac","ios"] {
                guard target == "mac" ? game.macApp != nil : game.iosIPA != nil else { continue }
                let url = game.folder.appendingPathComponent("nxnative-" + target + ".json")
                guard let record = try? boundedLibraryData(url),
                      let fields = (try? JSONSerialization.jsonObject(with:record)) as? [String:Any],
                      ((fields["title_id"] as? String)?.uppercased() ?? title) == title else { continue }
                let item = Self(folder: game.folder.resolvingSymlinksInPath(), title: title,
                                name: name, target: target, split: game.romfs != nil, record: record)
                if seen.insert(item.id).inserted { result.append(item) }
            }
        }
        return result
    }
}

// The batch uses a separate preparation session so the user's wizard, last
// folder and packaging preference never change behind their back.
@MainActor final class GameRefreshQueue: ObservableObject {
    enum Status: String {
        case pending = "En espera", checking = "Comprobando archivos", building = "Preparando…"
        case ready = "Listo en Mac", install = "Listo para instalar", cancelled = "Cancelado"
        case changed = "La preparación cambió. Vuelve a abrir la cola."
        case invalid = "Revisa los archivos y las llaves", failed = "No se pudo preparar"
    }
    @Published private(set) var states: [String: Status] = [:]
    @Published private(set) var running = false
    @Published private(set) var current: String?
    @Published private(set) var progress = ""
    @Published private(set) var stopping = false
    @Published var paused = false
    @Published private(set) var errors: [String:String] = [:]
    private var worker: BuildModel?
    var completed: Int { states.values.filter { $0 == .ready || $0 == .install }.count }

    func remove(_ id:String) {
        guard states[id] == .pending else { return }
        states[id] = .cancelled
    }
    func cancel() {
        guard running else { return }
        stopping = true
        worker?.cancel()
    }
    func run(_ jobs: [RefreshItem], source: BuildModel, canStart: @escaping () -> Bool,
             finished: @escaping (RefreshItem, String?) -> Void) async {
        guard !running, !source.running, !jobs.isEmpty, canStart() else { return }
        let domain = "easy.batch." + UUID().uuidString
        guard let defaults = UserDefaults(suiteName: domain) else { return }
        let session = BuildModel(defaults: defaults, sourceRepo: source.repo, restore: false)
        defaults.set(BuildCompletionNotice.enabled(source.defaults),forKey:"buildNotifications")
        session.language = source.language
        session.keysFolder = source.keysFolder
        worker = session
        running = true; stopping = false; paused = false; errors = [:]
        states = Dictionary(jobs.map { ($0.id, Status.pending) }, uniquingKeysWith: { first, _ in first })
        defer {
            for job in jobs where states[job.id] == .pending { states[job.id] = .cancelled }
            worker = nil; current = nil; progress = ""; running = false
            defaults.removePersistentDomain(forName: domain)
        }
        for job in jobs {
            while paused && states[job.id] == .pending && !stopping && !Task.isCancelled { try? await Task.sleep(for:.milliseconds(150)) }
            if stopping || Task.isCancelled || !canStart() { break }
            if states[job.id] != .pending { continue }
            current = job.id; progress = ""; states[job.id] = .checking
            guard job.unchanged else {states[job.id] = .changed;continue}
            session.expectedLibraryTitleID = job.title
            session.target = job.target
            session.splitIOS = job.split
            session.folder = job.folder
            while session.inspecting && !stopping {
                if Task.isCancelled { cancel(); break }
                try? await Task.sleep(for:.milliseconds(100))
            }
            if stopping || Task.isCancelled || !canStart() { states[job.id] = .cancelled; break }
            guard job.unchanged else {states[job.id] = .changed;continue}
            guard session.readableKeys || session.isKeylessInput, session.matchesExpectedGame, session.inspection?.ready == true,
                  !session.isKeylessInput || job.target == "mac" else {
                states[job.id] = .invalid; continue
            }
            session.output=nil; session.assets=nil
            session.build()
            guard session.running else { states[job.id] = .failed; continue }
            states[job.id] = .building
            while session.running {
                if Task.isCancelled && !stopping { cancel() }
                progress = source.text(session.phase)
                try? await Task.sleep(for:.milliseconds(300))
            }
            if session.output != nil && !session.failed {
                states[job.id] = job.target == "mac" ? .ready : .install
                finished(job,session.buildRevision)
            } else {
                states[job.id] = stopping ? .cancelled : .failed
                if !stopping { errors[job.id] = source.text(session.detail) }
            }
        }
    }
}

struct GameRefreshSheet: View {
    @ObservedObject var model: BuildModel
    @StateObject private var queue = GameRefreshQueue()
    let items: [RefreshItem]
    let canStart: () -> Bool
    let finished: (RefreshItem,String?) -> Void
    @State private var selection = Set<String>()
    @Environment(\.dismiss) private var dismiss
    private func t(_ key:String) -> String { model.text(key) }

    var body: some View {
        VStack(alignment:.leading,spacing:16) {
            HStack {
                Text(t("Actualizar juegos")).font(.title.bold())
                Spacer()
                Button(t("Cerrar")) { dismiss() }.keyboardShortcut(.cancelAction).disabled(queue.running)
            }
            Text(t("Elige las versiones que quieres preparar. Para instalarlas en iPhone o iPad, abre cada juego desde la biblioteca."))
                .foregroundStyle(EasyDesign.muted).fixedSize(horizontal:false,vertical:true)
            if items.isEmpty {
                Text(t("Prepara tu primer juego para actualizarlo desde aquí."))
            } else {
                ScrollView {
                    LazyVStack(alignment:.leading,spacing:0) {
                        ForEach(items) { item in row(item); Divider() }
                    }
                }
                .frame(height:min(312,CGFloat(items.count) * 90 + 12))
                HStack {
                    if queue.running {
                        Text("\(queue.completed) / \(queue.states.count)").monospacedDigit()
                        Spacer()
                        Button(t(queue.paused ? "Reanudar" : "Pausar después del actual")) { queue.paused.toggle() }
                        Button(t("Cancelar cola")) { queue.cancel() }
                    } else {
                        Button(t(selection.count == items.count ? "Quitar selección" : "Seleccionar todo")) {
                            selection = selection.count == items.count ? [] : Set(items.map(\.id))
                        }
                        Spacer()
                        Button(t("Preparar selección") + " · \(selection.count)") {
                            let jobs = items.filter { selection.contains($0.id) }
                            Task {
                                await queue.run(jobs,source:model,canStart:canStart,finished:finished)
                                selection = selection.filter { queue.states[$0] != .ready && queue.states[$0] != .install }
                            }
                        }.buttonStyle(EasyPrimaryStyle()).disabled(selection.isEmpty || !canStart())
                    }
                }.disabled(queue.running && queue.stopping)
            }
        }.padding(24).frame(width:610).background(EasyDesign.background)
            .buttonStyle(EasySecondaryStyle()).interactiveDismissDisabled(queue.running)
            .onDisappear {queue.cancel()}
    }

    private func row(_ item: RefreshItem) -> some View {
        let status = queue.states[item.id]
        let active = queue.current == item.id
        return HStack(spacing:12) {
            let selected = Binding<Bool>(get:{selection.contains(item.id)},set:{if $0 {selection.insert(item.id)} else {selection.remove(item.id)}})
            Toggle(item.name,isOn:selected).labelsHidden().toggleStyle(.checkbox).disabled(queue.running)
            VStack(alignment:.leading,spacing:5) {
                    Text(item.name).font(.headline).lineLimit(2)
                    Text(item.platform).font(.callout).foregroundStyle(EasyDesign.muted)
                    if let status {
                        Text(active && !queue.progress.isEmpty ? queue.progress : t(status.rawValue))
                            .foregroundStyle(status == .failed || status == .invalid || status == .changed ? Color.orange : EasyDesign.muted)
                        if let note = queue.errors[item.id] { Text(note).font(.callout).textSelection(.enabled) }
                    } else {
                        GraphicsPreview(repo:model.repo,folder:item.folder,title:item.title,target:item.target,text:model.text)
                    }
                }.frame(maxWidth:.infinity,alignment:.leading).contentShape(Rectangle())
                .onTapGesture {if !queue.running {selected.wrappedValue.toggle()}}
            if active { ProgressView().controlSize(.small) }
            else if status == .pending { Button(t("Quitar")) { queue.remove(item.id) } }
            else if status == .ready || status == .install {
                Image(systemName:"checkmark.circle.fill").foregroundStyle(EasyDesign.accent)
            }
        }.padding(.vertical,12)
    }
}
