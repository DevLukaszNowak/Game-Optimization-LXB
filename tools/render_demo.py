import argparse
import runpy
import os
from pathlib import Path

import lxb_toolkit as lxb

from gameopti_lxb.main import _open_screen, build


root = Path(__file__).parents[1]
fixture = runpy.run_path('/home/serwer/Dane/Projekty/GameOpti-LXB/gameopti-lxb/scripts/demo_screenshots.py')
fixture['GAMES'][:] = [
    ('990101', 'Cyberpunk 2077', 'Cyberpunk2077', (235, 91, 61), (30, 15, 44), 8_400_000_000),
    ('990102', 'Elden Ring', 'EldenRing', (214, 172, 70), (40, 26, 13), 7_200_000_000),
    ('990103', 'The Witcher 3', 'TheWitcher3', (126, 53, 42), (22, 38, 48), 6_400_000_000),
    ('990104', 'Marvel Rivals', 'MarvelRivals', (200, 39, 72), (31, 16, 49), 5_800_000_000),
    ('990105', 'Forza Horizon 5', 'ForzaHorizon5', (56, 160, 205), (15, 34, 69), 11000000000),
    ('990106', 'Red Dead Redemption 2', 'RedDead2', (147, 45, 37), (38, 16, 14), 12000000000),
    ('990107', 'Hogwarts Legacy', 'HogwartsLegacy', (116, 88, 194), (22, 15, 50), 8500000000),
    ('990108', 'DOOM Eternal', 'DoomEternal', (218, 73, 38), (54, 15, 13), 7200000000),
    ('990109', "Baldur's Gate 3", 'BaldursGate3', (63, 135, 186), (19, 30, 50), 14000000000),
    ('990110', 'God of War', 'GodOfWar', (85, 109, 131), (20, 26, 33), 9500000000),
    ('990111', 'Starfield', 'Starfield', (49, 99, 174), (9, 18, 38), 12000000000),
    ('990112', 'Hades II', 'Hades2', (214, 92, 176), (34, 14, 58), 3200000000),
]
fixture['make_library']()
demo = Path('/tmp/gameopti-demo')
home = demo / 'home'
os.environ.update({
    'HOME': str(home),
    'XDG_CONFIG_HOME': str(home / '.config'),
    'XDG_CACHE_HOME': str(home / '.cache'),
    'XDG_STATE_HOME': str(home / '.local/state'),
    'XDG_DATA_HOME': str(home / '.local/share'),
    'LXB_FILE_PORTAL': '0',
})


def render(name, screen, actions=()):
    app, ui = build(argparse.Namespace(size=(1920, 1080), language='en'), synchronous=True)
    ui.settings = ui.settings.with_(hints='controller')
    ui._last_input = 'controller'
    if name == 'mangohud':
        entry = ui.library.snapshot.by_id('steam-990101')
        ui.configs.load(entry)
        ui.jobs.drain()
        config = ui.configs.get(entry)
        if config is not None and config.mangohud is not None:
            ui.configs.update_mangohud(config, enabled=True, preset='extended')
    _open_screen(ui, screen)
    pending = list(actions)
    destination = root / 'assets' / 'screenshots' / f'{name}.png'

    def draw(page):
        ui.low_end = True
        ui.slide.place(0)
        if pending:
            for action in pending:
                ui._act(page, action)
            pending.clear()
        ui.frame(page)

    try:
        app.shot_after(destination, 1920, 1080, 10.0, 2, draw)
    finally:
        ui.jobs.close()
    print(destination)


render('home', 'home')
render('library', 'library')
render('game-overview', 'game:steam-990101/overview')
render('optimization', 'game:steam-990101/optimization')
render('proton', 'game:steam-990101/proton')
render('mangohud', 'game:steam-990101/mangohud')
render('storage', 'game:steam-990101/storage')
render('application-settings', 'settings')
