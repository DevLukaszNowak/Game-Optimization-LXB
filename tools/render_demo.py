import argparse
import runpy
import os
import struct
import zlib
from urllib.request import urlopen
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
STEAM_ART = {
    '990101': ('1091500', 'Cyberpunk 2077'), '990102': ('1245620', 'Elden Ring'),
    '990103': ('292030', 'The Witcher 3'), '990104': ('2767030', 'Marvel Rivals'),
    '990105': ('1551360', 'Forza Horizon 5'), '990106': ('1174180', 'Red Dead Redemption 2'),
    '990107': ('990080', 'Hogwarts Legacy'), '990108': ('782330', 'DOOM Eternal'),
    '990109': ('1086940', "Baldur's Gate 3"), '990110': ('1593500', 'God of War'),
    '990111': ('1716740', 'Starfield'), '990112': ('1145350', 'Hades II'),
}
fixture['make_library']()
demo = Path('/tmp/gameopti-demo')
home = demo / 'home'


def art_png(width, height, top, bottom, motif):
    pixels = []
    for y in range(height):
        row = []
        f = y / max(1, height - 1)
        base = tuple(int(top[i] * (1 - f) + bottom[i] * f) for i in range(3))
        for x in range(width):
            glow = int(18 * max(0, 1 - abs(x / width - .5) * 2))
            row.append(tuple(min(255, channel + glow) for channel in base))
        pixels.append(row)

    def paint(x, y, colour):
        if 0 <= y < height and 0 <= x < width:
            pixels[y][x] = colour

    def line(x1, y1, x2, y2, colour, thickness=2):
        steps = max(abs(x2 - x1), abs(y2 - y1), 1)
        for step in range(steps + 1):
            x = round(x1 + (x2 - x1) * step / steps)
            y = round(y1 + (y2 - y1) * step / steps)
            for dx in range(-thickness, thickness + 1):
                for dy in range(-thickness, thickness + 1):
                    paint(x + dx, y + dy, colour)

    def circle(cx, cy, radius, colour):
        for y in range(max(0, cy - radius), min(height, cy + radius + 1)):
            for x in range(max(0, cx - radius), min(width, cx + radius + 1)):
                if (x - cx) ** 2 + (y - cy) ** 2 <= radius ** 2:
                    paint(x, y, colour)

    glow = (255, 220, 126)
    shadow = (10, 12, 31)
    accent = (220, 75, 120)
    if motif % 4 == 0:
        circle(width // 2, height // 3, width // 3, (31, 55, 119))
        for i in range(7):
            line(width // 2, height // 3, i * width // 6, height, (80, 161, 220), 1)
        circle(width // 2, height // 3, width // 12, glow)
    elif motif % 4 == 1:
        for i in range(6):
            line(0, height - i * height // 8, width, height // 3 + i * height // 10, glow, 1)
        circle(width // 2, height // 3, width // 7, (194, 125, 64))
        circle(width // 2, height // 3, width // 12, shadow)
    elif motif % 4 == 2:
        for i in range(9):
            line(width // 2, height // 2, i * width // 8, i * height // 8, accent, 1)
            line(width // 2, height // 2, width - i * width // 8, height - i * height // 8, glow, 1)
        circle(width // 2, height // 2, width // 8, shadow)
        circle(width // 2, height // 2, width // 14, glow)
    else:
        for i in range(13):
            x = (i * 47 + motif * 31) % width
            y = (i * 83 + motif * 19) % height
            circle(x, y, max(2, width // 35), (151, 196, 232))
        line(width // 6, height * 3 // 4, width * 5 // 6, height // 5, glow, 3)
        circle(width * 3 // 4, height // 4, width // 9, accent)

    raw = b''.join(b'\x00' + bytes(channel for pixel in row for channel in pixel) for row in pixels)
    def chunk(kind, data):
        return struct.pack('>I', len(data)) + kind + data + struct.pack('>I', zlib.crc32(kind + data) & 0xffffffff)
    return b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', width, height, 8, 2, 0, 0, 0)) + chunk(b'IDAT', zlib.compress(raw, 6)) + chunk(b'IEND', b'')


for index, game in enumerate(fixture['GAMES']):
    app_id, _, _, top, bottom, _ = game
    cache = home / '.local' / 'share' / 'Steam' / 'appcache' / 'librarycache' / app_id
    cache.mkdir(parents=True, exist_ok=True)
    steam_id, _ = STEAM_ART[app_id]
    for filename in ('library_600x900_2x.jpg', 'library_600x900.jpg'):
        with urlopen(f'https://cdn.cloudflare.steamstatic.com/steam/apps/{steam_id}/{filename}', timeout=20) as response:
            cache.joinpath(filename).write_bytes(response.read())
    with urlopen(f'https://cdn.cloudflare.steamstatic.com/steam/apps/{steam_id}/library_hero.jpg', timeout=20) as response:
        cache.joinpath('library_hero.jpg').write_bytes(response.read())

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
