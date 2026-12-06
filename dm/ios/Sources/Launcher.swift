// Launcher: the settings screen shown before the game starts (front_ios.m dm_show_launcher). Its settings come from the app's dm/launcher.json (an app of several programs: dm/p<N>/launcher.json),
// which build_ipa.sh writes for this game from dm/games/settings.tsv (dm/games/settings.py): each sets an environment variable the host reads when the game starts. A variable an env file set
// (Documents/env.txt, the bundle's dm/env.txt; main.m lists them in DM_ENV_FILE_KEYS) is shown but kept. Shares the Switch-style card/row system and Basic/Advanced split with the Mac settings
// window (LauncherRow.swift). Choices that differ from the game's default are kept in UserDefaults; Reset to Tested Defaults shows the defaults, and Play then forgets them. DM_LAUNCHER=0 in
// Documents/env.txt starts the game at once with the saved choices; DM_SAVED_CHOICES=0 ignores them (and keeps them).
import SwiftUI
import UIKit
import UniformTypeIdentifiers
import os

private func info(_ key: String) -> Any? { Bundle.main.object(forInfoDictionaryKey: key) }

private struct LauncherView: View {
    @ObservedObject var m: LauncherModel
    @ObservedObject var cloud: CloudSaveModel
    let play: () -> Void
    @State private var memory = os_proc_available_memory()
    @State private var inAdvanced = false
    private var checking: Bool { !cloud.ready || cloud.busy || cloud.blocked }
    @Environment(\.accessibilityReduceMotion) private var reduceMotion

    private static let publisher: String? = LauncherPublisher.read()

    private var advancedChangedCount: Int {
        m.settings.filter { !$0.basic && !m.fixed.contains($0.env) && !$0.isDefault(m.values[$0.env] ?? $0.def) }.count
    }

    private func openAdvanced() {
        if reduceMotion { inAdvanced = true } else { withAnimation(.snappy(duration: 0.24, extraBounce: 0)) { inAdvanced = true } }
    }

    private func closeAdvanced() {
        if reduceMotion { inAdvanced = false } else { withAnimation(.snappy(duration: 0.24, extraBounce: 0)) { inAdvanced = false } }
    }

    var body: some View {
        GeometryReader { geometry in
            // Landscape: the game's tile, name and Play on the left third, the settings beside them; upright (Rotation, an iPad turned), the header above the settings
            if geometry.size.width >= geometry.size.height {
                HStack(spacing: 0) {
                    header(icon: 96)
                        .padding(16)
                        .frame(width: geometry.size.width / 3, height: geometry.size.height)
                    settingsPane.frame(width: geometry.size.width * 2 / 3)
                }
            } else {
                VStack(spacing: 0) {
                    header(icon: 72).padding(.horizontal, 16).padding(.vertical, 12)
                    settingsPane
                }
            }
        }
        .background(Surface.ground.ignoresSafeArea())
        .preferredColorScheme(.dark)
        .task {
            while !Task.isCancelled {
                memory = os_proc_available_memory()
                try? await Task.sleep(for: .seconds(2))
            }
        }
        // Rotation turns the screen as soon as it is picked, before Play (front_ios.m dm_rotation_set); the saved pick at once when the screen shows
        .onAppear {
            LanPlay.follow(m)
            if let v = m.values["DM_ROTATION"] { dm_rotation_set(v) }
        }
        .onChange(of: m.values["DM_NETWORK"] ?? "") { _, _ in LanPlay.follow(m) }
        .onChange(of: m.values["DM_ROTATION"]) { _, v in if let v { dm_rotation_set(v) } }
    }



    private func header(icon size: CGFloat) -> some View {
        VStack(spacing: size > 72 ? 14 : 8) {
            GameIcon(art: appIcon().map { Image(uiImage: $0) }, side: size)
            Text((info("CFBundleDisplayName") as? String) ?? "Game")
                .font(.system(.title, design: .rounded).weight(.bold)).multilineTextAlignment(.center).lineLimit(3)
            Text(([Self.publisher] + ["Ver. \((info("CFBundleShortVersionString") as? String) ?? "1.0")"]).compactMap { $0 }.joined(separator: " · "))
                .font(.callout).foregroundStyle(.secondary).lineLimit(1)
            playButton
        }
    }

    private var settingsPane: some View {
        ZStack {
            if inAdvanced {
                advancedPage
                    .transition(reduceMotion ? .opacity : .asymmetric(insertion: .move(edge: .trailing), removal: .move(edge: .trailing)))
            } else {
                mainPage
                    .transition(reduceMotion ? .opacity : .asymmetric(insertion: .move(edge: .leading), removal: .move(edge: .leading)))
            }
        }
        .clipped()
    }

    private var mainPage: some View {
        ScrollView {
            VStack(spacing: 12) {
                Box {
                    ForEach(m.settings.filter { $0.basic && m.visible($0) }) { SettingLine($0, m).equatable() }
                    AccountUserRow(checking: checking)
                    CloudSavePanel(model: cloud)
                    Text(cloud.text("iCloud sync covers User 1. Other local users keep separate saves on this device.", "iCloud sincroniza al Usuario 1. Los demás usuarios conservan sus partidas por separado en este dispositivo.")).font(.footnote).foregroundStyle(.secondary)
                }
                if PrewarmManifestUpdate.available || PrewarmUpload.available {
                    Box {
                        if PrewarmManifestUpdate.available { PrewarmManifestRow() }
                        if PrewarmUpload.available { PrewarmUploadRow() }
                    }
                }
                Box(inset: false) {
                    AdvancedNavRow(changed: advancedChangedCount, open: openAdvanced)
                }
                Box {
                    HStack(spacing: 12) {
                        RowLabel(icon: "memorychip") { Text("Memory available") }
                        Spacer(minLength: 8)
                        Text(ByteCountFormatter.string(fromByteCount: Int64(memory), countStyle: .memory))
                            .monospacedDigit().foregroundStyle(.secondary)
                    }
                }
            }
            .padding(.horizontal, 16).padding(.vertical, 16)
        }
        .scrollBounceBehavior(.basedOnSize)
    }

    private var advancedPage: some View {
        VStack(spacing: 0) {
            HStack(spacing: 10) {
                Button(action: closeAdvanced) {
                    Label("Back", systemImage: "chevron.left")
                }
                .accessibilityLabel("Back to game settings")
                Text("Advanced settings").font(.headline).lineLimit(1)
                Spacer(minLength: 8)
            }
            .padding(.horizontal, 16).padding(.vertical, 12)
            .background(Surface.ground)
            .overlay(alignment: .bottom) { Divider() }
            ScrollView {
                AdvancedSettingsContent(m: m)
            }
            .scrollBounceBehavior(.basedOnSize)
        }
    }

    @ViewBuilder var playButton: some View {
        let button = Button {
            AccountUsers.applyToEnv()
            cloud.start(play)
        } label: {
            Label(cloud.status == "conflict" || cloud.status == "error" || cloud.status == "waiting" ? "Play local save" : "Play", systemImage: "play.fill")
                .font(.system(.title3, design: .rounded).weight(.semibold)).frame(maxWidth: 220)
        }.controlSize(.large).disabled(checking)
        if #available(iOS 26.0, *) { button.buttonStyle(.glassProminent) } else { button.buttonStyle(.borderedProminent) }
    }

    private func appIcon() -> UIImage? {
        if let i = UIImage(named: "AppIcon") { return i }
        guard let icons = info("CFBundleIcons") as? [String: Any], let primary = icons["CFBundlePrimaryIcon"] as? [String: Any],
              let files = primary["CFBundleIconFiles"] as? [String], let last = files.last else { return nil }
        return UIImage(named: last)
    }
}

// Shows the launcher over the root view controller and calls done once the settings are in the environment; false (done is not called) when there is no launcher
@_cdecl("dm_show_launcher")
@MainActor public func dmShowLauncher(_ viewController: UnsafeMutableRawPointer, _ done: @convention(c) () -> Void) -> Bool {
    // a game of several programs (main.m): the running program's settings, in its dm/p<N>
    let dir = getenv("DM_APP_DM").map { URL(fileURLWithPath: String(cString: $0)) } ?? Bundle.main.resourceURL?.appendingPathComponent("dm")
    guard let url = dir?.appendingPathComponent("launcher.json"), let data = try? Data(contentsOf: url) else { return false }
    guard let file = try? JSONDecoder().decode(SettingsFile.self, from: data), !file.settings.isEmpty else { fputs("[RED] launcher: dm/launcher.json cannot be read; starting the game\n", stderr); return false }
    let model = LauncherModel(file.settings)
    gameMenuModel = model   // the in-game menu shows and saves the same choices (GameMenu.swift)
    if ProcessInfo.processInfo.environment["DM_LAUNCHER"] == "0" && !CloudSaveModel.hasFolder { fputs("launcher: off (DM_LAUNCHER=0)\n", stderr); model.apply(persist: false); return false }
    let parent = Unmanaged<UIViewController>.fromOpaque(viewController).takeUnretainedValue()
    var host: UIViewController?
    let view = LauncherView(m: model, cloud: .shared) {
        guard let h = host else { return }
        model.apply()
        LanPlay.finish()
        host = nil
        h.dismiss(animated: false) { done() }
    }
    let h = DmHostingController(rootView: view)
    h.modalPresentationStyle = .fullScreen
    host = h
    parent.present(h, animated: false)
    fputs("launcher: \(file.settings.count) settings shown\n", stderr)
    return true
}
