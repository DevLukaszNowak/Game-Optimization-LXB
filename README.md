# Game Optimization LXB

![Game Optimization LXB](assets/screenshots/home.png)

Game Optimization LXB is a controller-first Linux game library and optimization workspace for a TV or a desktop session. It uses Python and [lxb-toolkit](https://github.com/Petexy/lxb-toolkit), the native toolkit behind [LineXinBar](https://github.com/Petexy/LineXinBar). Keyboard and pointer input remain available.

**Early development.** The project is being tested in stages on Fedora with an Xbox controller. There is no public source release or stable download yet.

## Available in the current build

- Steam, Heroic, Lutris and manually added games in one library
- D-pad, A, B, Y, LB and RB navigation
- Per-game Proton, Gamescope, GameMode and FPS settings
- MangoHud profiles, metric selection, logging and a local preview
- Read-only game and storage analysis
- Guarded Btrfs compression workflows where the host supports them
- English and Polish interface
- Fullscreen startup, windowed mode and F11 switching

## Screenshots

These images come from an isolated demonstration library. The visible game covers are real Steam artwork fetched from the public CDN for the screenshots; their trademarks and artwork belong to their respective owners. The images contain no user paths, accounts or Steam data. Sources are listed in [`assets/screenshots/SOURCES.md`](assets/screenshots/SOURCES.md).

| Library | Game details |
| --- | --- |
| ![Library](assets/screenshots/library.png) | ![Game details](assets/screenshots/game-overview.png) |

| Optimization | MangoHud |
| --- | --- |
| ![Optimization](assets/screenshots/optimization.png) | ![MangoHud](assets/screenshots/mangohud.png) |

| Proton | Storage and compression |
| --- | --- |
| ![Proton](assets/screenshots/proton.png) | ![Storage](assets/screenshots/storage.png) |

## Planned

- Broader storage workflows and recovery testing
- More desktop and runner coverage
- More controller and accessibility testing

## Links

- Project site: https://devlukasznowak.github.io/Game-Optimization-LXB/
- Desktop Game Optimization Linux: https://github.com/DevLukaszNowak/Game-Optimization-Linux
- LineXinBar: https://github.com/Petexy/LineXinBar
- lxb-toolkit: https://github.com/Petexy/lxb-toolkit

Game Optimization LXB is by DevŁukaszNowak and is intended for GPL-3.0-only distribution. The project builds on LineXinBar and lxb-toolkit. Support the author on [PayPal](https://paypal.me/lukaszNowakPL).
