// The launcher's storage (LauncherSettings.swift LauncherModel), run by test_launcher_storage.py on macOS: only choices that differ from the game's default are
// stored, Reset to tested defaults followed by Play forgets the choices, an env file's values are kept. Arguments: the iOS and the Mac launcher.json of Breath of the Wild (settings.py, GFXAPI=nvn), and a temporary folder;
// or --cloud-saves, the Mac launcher.json and the folder (launcher_layout_check.swift checkCloudSavesDuringPlay)
import CryptoKit
import Foundation
import zlib

private final class StubManifestProtocol: URLProtocol {
    static var handler: ((URLRequest) -> (Int, [String: String], Data))?
    override class func canInit(with request: URLRequest) -> Bool { true }
    override class func canonicalRequest(for request: URLRequest) -> URLRequest { request }
    override func startLoading() {
        let (status, headers, body) = Self.handler?(request) ?? (500, [:], Data())
        let response = HTTPURLResponse(url: request.url!, statusCode: status, httpVersion: nil, headerFields: headers)!
        client?.urlProtocol(self, didReceive: response, cacheStoragePolicy: .notAllowed)
        client?.urlProtocol(self, didLoad: body)
        client?.urlProtocolDidFinishLoading(self)
    }
    override func stopLoading() {}
}

private func gzipTest(_ text: String) -> Data {
    let src = Data(text.utf8)
    var zs = z_stream()
    precondition(deflateInit2_(&zs, Z_DEFAULT_COMPRESSION, Z_DEFLATED, 15 + 16, 8, Z_DEFAULT_STRATEGY, ZLIB_VERSION, Int32(MemoryLayout<z_stream>.size)) == Z_OK)
    defer { deflateEnd(&zs) }
    var out = Data()
    var chunk = [UInt8](repeating: 0, count: 4096)
    src.withUnsafeBytes { raw in
        zs.next_in = raw.bindMemory(to: Bytef.self).baseAddress.map { UnsafeMutablePointer(mutating: $0) }
        zs.avail_in = uInt(raw.count)
        while true {
            let rc: Int32 = chunk.withUnsafeMutableBytes { dst in
                zs.next_out = dst.bindMemory(to: Bytef.self).baseAddress
                zs.avail_out = uInt(dst.count)
                return deflate(&zs, Z_FINISH)
            }
            let have = chunk.count - Int(zs.avail_out)
            if have > 0 { out.append(contentsOf: chunk[0..<have]) }
            if rc == Z_STREAM_END { break }
            precondition(rc == Z_OK)
        }
    }
    return out
}
@main struct Check {
    @MainActor static func main() {
        var failed = 0
        func expect(_ c: Bool, _ what: String) { print((c ? "PASS " : "FAIL ") + what); if !c { failed += 1 } }
        let file = try! JSONDecoder().decode(SettingsFile.self, from: Data(contentsOf: URL(fileURLWithPath: CommandLine.arguments[1])))
        // The caller's temporary folder holds all this check writes, the defaults too: under a plain suite name they would stay in ~/Library/Preferences
        let scratch = URL(fileURLWithPath: CommandLine.arguments[3], isDirectory: true)
        let d = UserDefaults(suiteName: scratch.appendingPathComponent("launcher-test").path)!
        d.set("1", forKey: "launcher.DM_PRESENT_SNAP")   // stored by the old launcher, equal to the default
        d.set("30", forKey: "launcher.DM_FPS_TARGET")    // a changed game setting
        d.set("0", forKey: "launcher.DM_PSO_MTL4")       // a changed performance setting
        d.set("1", forKey: "launcher.DM_FPS_HOLD")       // a value the toggle does not take (on / off): the default
        setenv("DM_ENV_FILE_KEYS", "DM_METAL_HUD", 1); setenv("DM_METAL_HUD", "1", 1)   // set by Documents/env.txt
        let m = LauncherModel(file.settings, defaults: d)
        let scale = file.settings.first { $0.env == "DM_RENDER_SCALE" }!
        expect(["nan", "inf", "-inf", "0.49", "1.01", "invalid", "0x1p-1", "0X1", " 0.75"].allSatisfy { !scale.accepts($0) } && scale.accepts("0.5") && scale.accepts("1.00"), "saved ranges reject nonfinite, out-of-range, hex and padded values, as launcher.c does")
        d.set("nan", forKey: "launcher.DM_RENDER_SCALE")
        expect(LauncherModel(file.settings, defaults: d).values["DM_RENDER_SCALE"] == scale.def, "an invalid saved range loads the default")
        expect(m.values["DM_FPS_TARGET"] == "30" && m.values["DM_PSO_MTL4"] == "0" && m.values["DM_FPS_HOLD"] == "on" && m.values["DM_METAL_HUD"] == "1", "stored choices and the env file are read")
        expect(m.changed, "Reset is offered with changed settings")
        m.values["DM_RENDER_SCALE"] = "1.00"   // the slider's format of the default
        m.apply()
        expect(d.string(forKey: "launcher.DM_PRESENT_SNAP") == nil, "a value equal to the default is not stored (and an old one is dropped)")
        expect(d.string(forKey: "launcher.DM_RENDER_SCALE") == nil && d.string(forKey: "launcher.DM_OPMODE") == nil && d.string(forKey: "launcher.DM_FPS_HOLD") == nil, "defaults are not stored")
        expect(d.string(forKey: "launcher.DM_FPS_TARGET") == "30" && d.string(forKey: "launcher.DM_PSO_MTL4") == "0", "changed choices are stored")
        expect(d.string(forKey: "launcher.DM_METAL_HUD") == nil && String(cString: getenv("DM_METAL_HUD")) == "1", "the env file's value is kept and not stored")
        expect(String(cString: getenv("DM_PSO_MTL4")) == "0" && String(cString: getenv("DM_PRESENT_SNAP")) == "1" && String(cString: getenv("DM_FPS_HOLD")) == "on", "the environment gets every value")
        m.reset()
        expect(m.values["DM_PSO_MTL4"] == "1" && m.values["DM_FPS_TARGET"] == file.settings.first { $0.env == "DM_FPS_TARGET" }!.def, "Reset shows the defaults")
        expect(d.string(forKey: "launcher.DM_PSO_MTL4") == "0" && d.string(forKey: "launcher.DM_FPS_TARGET") == "30", "Reset alone forgets nothing: Quit after it keeps the choices")
        expect(m.values["DM_METAL_HUD"] == "1" && !m.changed, "Reset leaves the env file's value; nothing left to reset")
        m.apply()
        expect(d.string(forKey: "launcher.DM_PSO_MTL4") == nil && d.string(forKey: "launcher.DM_FPS_TARGET") == nil, "Play after Reset forgets the choices")
        d.set(30, forKey: "launcher.DM_FPS_TARGET"); d.set(false, forKey: "launcher.DM_RUMBLE")   // a number and a boolean, as defaults write -int / -bool stores them
        let typed = LauncherModel(file.settings, defaults: d)
        expect(typed.values["DM_FPS_TARGET"] == file.settings.first { $0.env == "DM_FPS_TARGET" }!.def && typed.values["DM_RUMBLE"] == "1", "a saved value that is not a string is ignored, as launcher.c ignores it")
        d.removeObject(forKey: "launcher.DM_FPS_TARGET"); d.removeObject(forKey: "launcher.DM_RUMBLE")
        // Sub-settings: a row with "needs" is drawn only while the setting it names has that value
        m.values["DM_RUMBLE"] = "1"
        expect(m.rows(in: "Controls").contains { $0.env == "DM_RUMBLE_GAIN" }, "a sub-setting is drawn while its setting is on")
        m.values["DM_RUMBLE"] = "0"
        expect(!m.rows(in: "Controls").contains { $0.env == "DM_RUMBLE_GAIN" }, "a sub-setting is hidden while its setting is off")
        expect(m.rows(in: "Controls").contains { $0.env == "DM_RUMBLE" }, "the setting it depends on stays drawn")
        m.values["DM_RUMBLE"] = "1"
        let viewportPicks = ["DM_VIEWPORT_CUSTOM": "1", "DM_VIEWPORT_SCALE": "0.60", "DM_VIEWPORT_X": "-1.00", "DM_VIEWPORT_Y": "0.50"]
        for (key, value) in viewportPicks {
            m.choose(file.settings.first { $0.env == key }!, value)
        }
        let reopened = LauncherModel(file.settings, defaults: d)
        for (key, value) in viewportPicks {
            expect(reopened.values[key] == value, "Custom viewport choices survive reopening")
        }
        expect(reopened.values["DM_RENDER_SCALE"] == scale.def, "Custom viewport keeps render scale independent")
        let customToggle = file.settings.first { $0.env == "DM_VIEWPORT_CUSTOM" }!
        reopened.choose(customToggle, "0")
        expect(!reopened.rows(in: "Game").contains { $0.env.hasPrefix("DM_VIEWPORT_") && $0.env != "DM_VIEWPORT_CUSTOM" }, "turning off Custom viewport hides its three ranges")
        reopened.choose(customToggle, "1")
        expect(reopened.rows(in: "Game").filter { $0.env.hasPrefix("DM_VIEWPORT_") && $0.env != "DM_VIEWPORT_CUSTOM" }.count == 3, "turning on Custom viewport restores its three ranges")
        for key in viewportPicks.keys {
            d.removeObject(forKey: "launcher." + key)
            unsetenv(key)
        }
        // DM_MENU_BUTTON choices persist normally, DM_LAUNCHER=0 applies them uniformly, and Reset to Tested Defaults clears DmMenuPosition only on Play
        d.set("{0.25, 0.75}", forKey: "DmMenuPosition")
        let movedModel = LauncherModel(file.settings, defaults: d)
        expect(movedModel.changed, "a moved menu button enables Reset to Tested Defaults")
        movedModel.values["DM_MENU_BUTTON"] = "off"
        movedModel.apply()
        expect(String(cString: getenv("DM_MENU_BUTTON")) == "off" && d.string(forKey: "launcher.DM_MENU_BUTTON") == "off" && d.string(forKey: "DmMenuPosition") == "{0.25, 0.75}", "changing Menu button does not clear its saved position")
        let resetModel = LauncherModel(file.settings, defaults: d)
        resetModel.reset()
        expect(!resetModel.changed && d.string(forKey: "DmMenuPosition") == "{0.25, 0.75}", "Reset alone keeps DmMenuPosition until Play")
        resetModel.apply()
        expect(d.object(forKey: "DmMenuPosition") == nil && d.object(forKey: "launcher.DM_MENU_BUTTON") == nil, "Play after Reset clears DmMenuPosition and Menu button choice")
        d.set("{0.25, 0.75}", forKey: "DmMenuPosition")
        setenv("DM_SAVED_CHOICES", "0", 1)
        let savedIgnored = LauncherModel(file.settings, defaults: d)
        expect(!savedIgnored.changed, "DM_SAVED_CHOICES=0 ignores DmMenuPosition")
        savedIgnored.reset(); savedIgnored.apply()
        expect(d.string(forKey: "DmMenuPosition") == "{0.25, 0.75}", "DM_SAVED_CHOICES=0 Reset then Play keeps DmMenuPosition")
        unsetenv("DM_SAVED_CHOICES"); d.removeObject(forKey: "DmMenuPosition")
        // Touch-control customization keys follow the same Reset-to-tested-defaults and DM_SAVED_CHOICES=0 contract.
        d.set(true, forKey: "DmPadSwapFace")
        d.set([0, 1, 1, 1], forKey: "DmPadShow")
        d.set(120, forKey: "DmPadScale")
        d.set(50, forKey: "DmPadOpacity")
        let padCustomModel = LauncherModel(file.settings, defaults: d)
        expect(padCustomModel.changed, "saved touch-control customizations enable Reset to Tested Defaults")
        padCustomModel.reset()
        expect(!padCustomModel.changed && d.object(forKey: "DmPadScale") as? Int == 120, "Reset alone keeps touch-control customizations until Play")
        padCustomModel.apply()
        for key in ["DmPadSwapFace", "DmPadShow", "DmPadScale", "DmPadOpacity"] {
            expect(d.object(forKey: key) == nil, "Play after Reset clears \(key)")
        }
        d.set(80, forKey: "DmPadScale")
        setenv("DM_SAVED_CHOICES", "0", 1)
        let padIgnored = LauncherModel(file.settings, defaults: d)
        expect(!padIgnored.changed, "DM_SAVED_CHOICES=0 ignores saved touch-control customizations")
        padIgnored.reset(); padIgnored.apply()
        expect(d.object(forKey: "DmPadScale") as? Int == 80, "DM_SAVED_CHOICES=0 Reset then Play keeps DmPadScale")
        unsetenv("DM_SAVED_CHOICES"); d.removeObject(forKey: "DmPadScale")
        // DM_LAUNCHER=0 skips the screen, applying saved choices and launcher.json defaults without writing UserDefaults; DM_SAVED_CHOICES=0 ignores saved choices and leaves them stored
        let fps = file.settings.first { $0.env == "DM_FPS_TARGET" }!
        let snap = file.settings.first { $0.env == "DM_PRESENT_SNAP" }!
        let mtl4 = file.settings.first { $0.env == "DM_PSO_MTL4" }!
        setenv("DM_LAUNCHER", "0", 1); unsetenv("DM_MENU_BUTTON")
        d.set("off", forKey: "launcher.DM_MENU_BUTTON")
        d.set("30", forKey: "launcher.DM_FPS_TARGET"); d.removeObject(forKey: "launcher.DM_PSO_MTL4")
        unsetenv("DM_FPS_TARGET"); unsetenv("DM_PRESENT_SNAP"); unsetenv("DM_PSO_MTL4")
        LauncherModel(file.settings, defaults: d).apply(persist: false)
        expect(String(cString: getenv("DM_FPS_TARGET")) == "30" && d.string(forKey: "launcher.DM_FPS_TARGET") == "30", "without the screen, a saved choice goes into the environment and stays saved")
        expect(String(cString: getenv("DM_MENU_BUTTON")) == "off" && d.string(forKey: "launcher.DM_MENU_BUTTON") == "off", "without the screen, a saved DM_MENU_BUTTON choice applies uniformly")
        d.set("fade", forKey: "launcher.DM_MENU_BUTTON"); unsetenv("DM_MENU_BUTTON")
        LauncherModel(file.settings, defaults: d).apply(persist: false)
        expect(String(cString: getenv("DM_MENU_BUTTON")) == "fade", "without the screen, DM_MENU_BUTTON=fade applies")
        unsetenv("DM_LAUNCHER"); unsetenv("DM_MENU_BUTTON"); d.removeObject(forKey: "launcher.DM_MENU_BUTTON")
        expect(String(cString: getenv("DM_PRESENT_SNAP")) == snap.def && String(cString: getenv("DM_PSO_MTL4")) == mtl4.def && d.string(forKey: "launcher.DM_PSO_MTL4") == nil, "without the screen, launcher.json defaults go into the environment without writing UserDefaults")
        expect(String(cString: getenv("DM_METAL_HUD")) == "1", "without the screen, fixed env-file values are kept ahead of defaults")
        let rot = try! JSONDecoder().decode(Setting.self, from: Data(#"{"env":"DM_ROTATION","kind":"choice","label":"Rotation","note":"","default":"auto","options":[["auto","Automatic"],["landscape","Landscape"]]}"#.utf8))
        unsetenv("DM_ROTATION")
        LauncherModel([rot], defaults: d).apply(persist: false)
        expect(String(cString: getenv("DM_ROTATION")) == "auto" && d.string(forKey: "launcher.DM_ROTATION") == nil, "without the screen, an auto default (DM_ROTATION) is exported so front_ios.m resolves it")
        setenv("DM_ENV_LAUNCH_KEYS", "DM_ROTATION", 1); setenv("DM_ROTATION", "landscape", 1)
        LauncherModel([rot], defaults: d).apply(persist: false)
        expect(String(cString: getenv("DM_ROTATION")) == "landscape", "without the screen, a launch override wins over the launcher.json default")
        unsetenv("DM_ROTATION"); setenv("DM_ENV_LAUNCH_KEYS", "", 1)
        setenv("DM_SAVED_CHOICES", "0", 1); unsetenv("DM_FPS_TARGET"); unsetenv("DM_PSO_MTL4")
        let plain = LauncherModel(file.settings, defaults: d)
        expect(plain.values["DM_FPS_TARGET"] == fps.def, "DM_SAVED_CHOICES=0 starts from the defaults")
        plain.apply(persist: false)
        expect(String(cString: getenv("DM_FPS_TARGET")) == fps.def && String(cString: getenv("DM_PSO_MTL4")) == mtl4.def && d.string(forKey: "launcher.DM_FPS_TARGET") == "30", "DM_SAVED_CHOICES=0 without the screen applies launcher.json defaults and leaves saved choices stored")
        plain.apply()
        expect(String(cString: getenv("DM_FPS_TARGET")) == fps.def && d.string(forKey: "launcher.DM_FPS_TARGET") == "30", "DM_SAVED_CHOICES=0: Play uses the screen's values and leaves the saved choices")
        plain.reset()
        expect(d.string(forKey: "launcher.DM_FPS_TARGET") == "30", "DM_SAVED_CHOICES=0: Reset leaves the saved choices too")
        unsetenv("DM_SAVED_CHOICES")
        // The Mac window's list (second argument): Basic first, then Advanced in the list's sections; Display mode; the render scale in pixels; values set at launch are fixed
        let mac = try! JSONDecoder().decode(SettingsFile.self, from: Data(contentsOf: URL(fileURLWithPath: CommandLine.arguments[2])))
        setenv("DM_ENV_FILE_KEYS", "", 1); unsetenv("DM_FULLSCREEN"); unsetenv("DM_OPMODE")
        let mm = LauncherModel(mac.settings, defaults: d)
        expect(mm.sections(basic: true) == ["Game", "Controls"] && mm.sections(basic: false) == ["Game", "Controls", "Performance"], "Basic and Advanced keep the list's sections")
        expect(mm.rows(in: "Game", basic: true).map(\.env) == ["DM_FPS_TARGET", "DM_RENDER_SCALE", "DM_OPMODE", "DM_LANG", "DM_FULLSCREEN"], "Basic rows in the list's order")
        expect(!file.settings.contains { $0.env == "DM_FULLSCREEN" } && mm.values["DM_FULLSCREEN"] == "0", "Display mode is the Mac's, Window by default")
        mm.values["DM_FULLSCREEN"] = "1"; mm.apply()
        expect(String(cString: getenv("DM_FULLSCREEN")) == "1" && d.string(forKey: "launcher.DM_FULLSCREEN") == "1", "Fullscreen goes into the environment and is saved")
        mm.values["DM_FULLSCREEN"] = "0"; mm.apply()
        expect(String(cString: getenv("DM_FULLSCREEN")) == "0" && d.string(forKey: "launcher.DM_FULLSCREEN") == nil, "Window is the default: set to 0, not saved")
        let macScale = mac.settings.first { $0.env == "DM_RENDER_SCALE" }!
        mm.values["DM_OPMODE"] = "1"
        expect(mm.rangeLabel(macScale, 1) == "1600 × 900 (100 %)" && mm.rangeLabel(macScale, 0.5) == "800 × 450 (50 %)", "docked size in pixels at 1.0 and 0.5")
        mm.values["DM_OPMODE"] = "0"
        expect(mm.rangeLabel(macScale, 0.75) == "960 × 540 (75 %)", "handheld size in pixels")
        let plainScale = try! JSONDecoder().decode(Setting.self, from: Data(#"{"env":"DM_X","kind":"range","label":"X","note":"","default":"1.0","min":0.5,"max":1.0,"step":0.05,"level":"expert"}"#.utf8))
        expect(mm.rangeLabel(plainScale, 0.5) == "50 %" && !plainScale.basic, "no base size: the percentage; an unknown level decodes as Advanced")
        d.set("1", forKey: "launcher.DM_OPMODE"); setenv("DM_ENV_LAUNCH_KEYS", "DM_OPMODE", 1); setenv("DM_OPMODE", "0", 1)   // a front end's launch override over a saved choice
        let launched = LauncherModel(mac.settings, defaults: d)
        expect(launched.values["DM_OPMODE"] == "0" && launched.fixed.contains("DM_OPMODE") && launched.fromLaunch.contains("DM_OPMODE"), "a variable set at launch is shown fixed, over the saved choice")
        launched.apply()
        expect(String(cString: getenv("DM_OPMODE")) == "0" && d.string(forKey: "launcher.DM_OPMODE") == "1", "Play keeps the launch value and leaves the saved choice")
        launched.reset(); launched.apply()
        expect(launched.values["DM_OPMODE"] == "0" && d.string(forKey: "launcher.DM_OPMODE") == "1", "Reset then Play keeps the saved choice of a setting fixed at launch")
        unsetenv("DM_OPMODE"); setenv("DM_ENV_LAUNCH_KEYS", "", 1); d.removeObject(forKey: "launcher.DM_OPMODE")
        failed += checkLauncherLayout(LauncherModel(mac.settings, defaults: d), defaults: d)
        print("launcher storage: \(failed) failed")
        exit(failed == 0 ? 0 : 1)
    }
}
