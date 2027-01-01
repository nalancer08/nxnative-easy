# nxnative Easy

**[Download for Mac](https://github.com/nalancer08/nxnative-easy/releases/latest/download/nxnative-Easy-macOS-arm64.zip)** · **English** · [Español](README-es.md) · [Website](https://nalancer08.github.io/nxnative-easy/)

Organize your Switch games in one Mac library. Open a game to play on Mac, install it on your iPhone or iPad, or see which device sent your latest save.

![Easy on Mac with Metroid Dread selected, the Play button, an iPhone save and installation status for both devices](docs/readme/library-en.webp)

[View full size](docs/readme/library-en.webp) · [Metroid Dread test results](dm/games/010093801237C000/README.md)

*The library, devices and saves use sample data.*

## Install Easy on your Mac

1. Open the ZIP, drag **nxnative Easy.app** into **Applications**, then open it from there.
2. Preparing games requires an Apple silicon Mac with macOS 26.6 or later. [Install Xcode 27.2](https://developer.apple.com/news/releases/?id=10292026a) and open it once.
3. For iPhone or iPad, install iOS platform support in **Xcode → Settings → Components**.

If macOS asks you to approve the first launch of this download, go to **System Settings → Privacy & Security → Open Anyway** after trying to open the app. [Apple's instructions](https://support.apple.com/en-us/102445)

## Compatibility

<!-- BEGIN GENERATED COMPATIBILITY LINKS -->
[Nintendo Switch 1 · 695](https://nalancer08.github.io/nxnative-easy/?console=switch1#games) · [Nintendo Switch 2 · 95](https://nalancer08.github.io/nxnative-easy/?console=switch2#games) · [Full tested games table](dm/games/README.md#games)
<!-- END GENERATED COMPATIBILITY LINKS -->

The catalog filters by console and searches by title or version. Each game note lists tested builds, devices and known limitations. Switch 2 preparation is available on Mac from a NUP or extracted game folder. [Switch 2 formats and requirements](docs/switch2.md)

## Add your first game

Click **Add game**, choose **Mac** or **iPhone / iPad**, then select your files. Easy includes no games or keys. Encrypted Switch 1 packages require your own `prod.keys`.

Check which update will be applied before you build. Here Easy found the 1.0.0 base game and selected the 2.1.0 update.

<img src="docs/readme/update-en.webp" width="462" alt="Easy identifies Metroid Dread and selects update 2.1.0 for the build.">

Choose where to save the result and click **Prepare game**.

- **On Mac**, open your library and click **Play**.
- **On iPhone or iPad**, connect the device by USB, unlock it and tap **Trust** if prompted. Follow the steps in Easy to sign and install with your Apple Account.

Use an iPhone with A17 Pro or newer or an iPad with M1 or newer, running iOS or iPadOS 26 or later. [Installation and signature renewal](docs/game-maintenance.md)

## Update several games

Click the list icon next to **Engine**. In **Update games**, select the Mac and iPhone/iPad builds you want, then click **Prepare selected**. Easy checks your graphics cache and prepares one build at a time. Open the game in your library to install the new iPhone or iPad build.

If only the signature is expiring, click **Renew signature** on the game instead. You can also [compress generated graphics](docs/game-options-and-cleanup.md#compress-cached-graphics) to save disk space.

## Pick up your save on another device

Use the same game version and DLC on both devices. In the game's launch menu on iPhone or iPad, tap **Enable save sync** and select the folder Easy uses on your Mac. The default is **iCloud Drive → nxnative Easy → Saves**.

![iPhone launch menu showing Alex as local User 3 and the Link player option](docs/readme/iphone-en.webp)

Save in the game and close it. On the other device, wait for the save check to finish before playing. **User 1** keeps the original history. For another user, prepare the game with Easy 1.40 or later on both devices, then tap **Link player** and choose the same iCloud player number on each. Each player has a separate history. If both copies changed, Easy keeps both and lets you choose. [Setup and backups](docs/icloud-saves.md)

## Test your controller on Mac

Open **Settings → Controller**. Move the sticks and squeeze the triggers to check the response before launching a game. On iPhone and iPad you can also [customize the touch controls](docs/personal-ios.md#touch-editor).

<img src="docs/readme/controller-en.webp" width="560" alt="Controller test showing A and RB pressed, both stick positions and trigger pressure.">

## Credits and resources

[seedds/nxnative](https://github.com/seedds/nxnative) provides the engine and game profiles. Easy adds the library, guided preparation and device installation. [Game options and storage](docs/game-options-and-cleanup.md) · [Original credits](README-original.md#acknowledgements) · [MIT license](LICENSE)

[Portable app and updates](docs/portable-desktop.md) · [Source setup and commands](README-comandos.md) · [Development](docs/development.md)
