"""Build the Foundations figures from local skin assets and verified XML.

Usage: python tools/render_foundations.py --skin PATH_TO_SKIN
Requires Pillow. Screenshot layers are checked for annotation overlap.
"""
import argparse
import math
import os
from pathlib import Path
import shutil
import xml.etree.ElementTree as ET
from PIL import Image, ImageChops, ImageDraw, ImageFont

BG = '#101820'
FG = '#edf3f7'
MUTED = '#a8b9c8'
CYAN = '#78dded'
GOLD = '#f0c783'
LINE = '#455968'
FILL = '#223a49'
W = 1440
FONTS = Path(os.environ.get('WINDIR', 'C:/Windows')) / 'Fonts'
REG = ImageFont.truetype(str(FONTS / 'segoeui.ttf'), 28)
BOLD = ImageFont.truetype(str(FONTS / 'segoeuib.ttf'), 28)
TITLE = ImageFont.truetype(str(FONTS / 'segoeuib.ttf'), 36)


class Figure:
    def __init__(self, title, height):
        self.im = Image.new('RGB', (W, height), BG)
        self.d = ImageDraw.Draw(self.im)
        self.layers = []
        self.text(40, 24, title, TITLE, FG)

    def text(self, x, y, label, font=REG, color=FG, anchor=None):
        self.d.text((x, y), label, font=font, fill=color, anchor=anchor)

    def label(self, x, y, *lines, color=CYAN):
        for i, line in enumerate(lines):
            self.text(x, y + i * 36, line, BOLD if i == 0 else REG,
                      color if i == 0 else MUTED)

    def image(self, source, xy, size=None, crop=None):
        layer = source.crop(crop) if crop else source.copy()
        if size:
            layer = layer.resize(size, Image.Resampling.LANCZOS)
        self.im.paste(layer, xy)
        x, y = xy
        self.layers.append((layer, (x, y, x + layer.width, y + layer.height)))

    def leader(self, points, color=CYAN):
        self.d.line(points, fill=color, width=2)

    def arrow(self, start, end, color=CYAN, both=False):
        self.leader([start, end], color)
        def head(a, b):
            angle = math.atan2(b[1] - a[1], b[0] - a[0])
            pts = [b] + [(b[0] - 13 * math.cos(angle + delta),
                          b[1] - 13 * math.sin(angle + delta))
                         for delta in (-0.45, 0.45)]
            self.d.polygon(pts, fill=color)
        head(start, end)
        if both:
            head(end, start)

    def dimension(self, x1, x2, y, label, color=CYAN):
        self.leader([(x1, y), (x2, y)], color)
        for x in (x1, x2):
            self.leader([(x, y - 8), (x, y + 8)], color)
        self.text((x1 + x2) / 2, y - 44, label, REG, color, 'mt')

    def save(self, directory, filename):
        for layer, bounds in self.layers:
            if ImageChops.difference(layer, self.im.crop(bounds)).getbbox():
                raise ValueError(f'Annotation overlaps screenshot: {filename}')
        self.im.save(directory / filename, optimize=True)
        print(filename)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--skin', type=Path, required=True)
    skin = parser.parse_args().skin
    wiki = Path(__file__).resolve().parents[1]
    output = wiki / 'images'
    sources = output / 'source'
    sources.mkdir(parents=True, exist_ok=True)
    constants = {n.attrib['name']: float(n.text) for n in
                 ET.parse(skin / '1080i/Includes_Constants.xml').getroot().findall('constant')}
    def include(file, name):
        return ET.parse(skin / '1080i' / file).getroot().find(f"include[@name='{name}']")
    def value(text):
        return constants[text] if text in constants else float(text)
    def parameter(node, name):
        return value(node.find(f"param[@name='{name}']").text)

    core = include('Includes_Lists.xml', 'List_Core')
    panel = include('Includes_Info.xml', 'Info_Panel_Dimensions')
    viewline = include('Includes_Views.xml', 'View_Line')
    row = include('Includes_Views_Row.xml', 'View_Row_Include')
    assert row.find('.//top').text == 'view_row'
    landscape = include('Includes_Lists.xml', 'List_Landscape_Row')
    square = include('Includes_Lists.xml', 'List_Square_Row')
    pad = constants['view_pad']
    offx = parameter(core, 'offset_x')
    offy = parameter(core, 'offset_y')
    row_y = constants['view_row']
    art_y = row_y + offy
    line_y = parameter(viewline, 'top')
    panel_y = value(panel.findtext('top'))
    assert value(panel.findtext('left')) == pad
    # These callers retain the shared list offsets. Never infer from defaults alone.
    for item in (landscape, square):
        for key in ('offset_x', 'offset_y'):
            assert item.find(f"param[@name='{key}']") is None
        assert item.find('.//include[@content="List_Core"]') is not None
    dimensions = ET.parse(skin / '1080i/Includes_Dimensions.xml').getroot()
    bottom = dimensions.find("include[@name='Dimension_Bottombar']")
    furniture = dimensions.find("include[@name='Dimension_Furniture']")
    count_y = 1080 - value(bottom.findtext('bottom')) - value(furniture.findtext('height'))
    shots = {}
    for name in ('row-landscape', 'row-square'):
        path = skin / 'extras/viewtypes' / f'{name}.jpg'
        shots[name] = Image.open(path).convert('RGB')
        assert shots[name].size == (1920, 1080)
        shutil.copyfile(path, sources / path.name)
    shot = shots['row-landscape']

    # A conceptual relationship diagram, not a proposed screen layout.
    f = Figure('Collection context and item identity', 420)
    for yy, title, detail in [(120, 'Collection', 'Viewline · item count'),
                               (270, 'Current item', 'Artwork · information')]:
        f.d.rounded_rectangle((80, yy, 530, yy + 100), radius=12, fill=FILL, outline=LINE, width=2)
        f.text(305, yy + 28, title, BOLD, FG, 'mt')
        f.arrow((560, yy + 50), (700, yy + 50))
        f.text(740, yy + 28, detail, BOLD, CYAN)
    f.save(output, 'foundations-overview.png')

    # Full composition, labels and leaders entirely outside the screenshot.
    f = Figure('The parts of a viewtype', 740)
    x, y = 240, 120
    f.image(shot, (x, y), (960, 540))
    for label, target, ly in [('Information', 230, 205), ('Viewline', line_y, 365),
                              ('Browsing area', 750, 475), ('Item count', count_y, 590)]:
        f.label(30, ly, label)
        f.leader([(218, ly + 20), (230, y + target / 2), (239, y + target / 2)])
    f.label(1230, 180, 'Background')
    f.leader([(1201, 205), (1220, 205)])
    f.save(output, 'foundations-composition.png')

    # Coordinate diagram: deliberately schematic, not an interface reconstruction.
    f = Figure('Canvas coordinates', 800)
    x, y, width, height = 240, 150, 960, 540
    f.d.rectangle((x, y, x + width, y + height), fill='#192933', outline=LINE, width=2)
    f.dimension(x, x + width, 118, '1920')
    f.leader([(1240, y), (1240, y + height)])
    for yy in (y, y + height):
        f.leader([(1232, yy), (1248, yy)])
    f.label(1260, 390, '1080')
    f.d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=CYAN)
    f.label(45, 143, 'Origin', '(0, 0)')
    f.arrow((x + 30, y + 35), (x + 350, y + 35))
    f.text(x + 365, y + 15, 'x', BOLD, CYAN)
    f.arrow((x + 30, y + 35), (x + 30, y + 320))
    f.text(x + 50, y + 300, 'y', BOLD, CYAN)
    f.text(x + width, y + height + 24, '(1920, 1080)', REG, MUTED, 'rt')
    f.save(output, 'foundations-canvas.png')

    f = Figure('Shared edges and outer space', 780)
    x, y = 240, 160
    f.image(shots['row-square'], (x, y), (960, 540))
    f.dimension(x, x + pad / 2, 130, f'{pad:g}')
    f.text(x + pad / 2 + 32, 87, 'Shared inset', REG, MUTED)
    for lines, target, ly in [(('Information',), panel_y, 180),
                              (('Viewline',), line_y, 385),
                              (('First artwork',), art_y, 480),
                              (('Item count',), count_y, 625)]:
        f.label(30, ly, *lines)
        f.leader([(218, ly + 20), (230, y + target / 2), (239, y + target / 2)])
    f.save(output, 'foundations-alignment.png')

    # Abstract geometry derived from List_Landscape_Row and List_Core; no example
    # dimensions are presented as general viewtype measurements.
    f = Figure('Item geometry · schematic', 740)
    slot_w = parameter(landscape, 'itemlayout_w')
    slot_h = parameter(landscape, 'itemlayout_h')
    art_w = parameter(landscape, 'item_w')
    art_h = parameter(landscape, 'item_h')
    x, y = 150, 220
    scale = 1.1
    for i in range(2):
        sx = x + i * slot_w * scale
        f.d.rectangle((sx, y, sx + slot_w * scale, y + slot_h * scale), outline=LINE, width=2)
        ax, ay = sx + offx * scale, y + offy * scale
        f.d.rectangle((ax, ay, ax + art_w * scale, ay + art_h * scale), fill=FILL, outline=CYAN, width=2)
        f.text(ax + art_w * scale / 2, ay + art_h * scale / 2 - 20, 'Artwork', BOLD, FG, 'mt')
    f.dimension(x, x + slot_w * scale, 185, 'Item slot', GOLD)
    ax = x + offx * scale
    f.dimension(x, ax, y + 40, 'Offset', GOLD)
    first_end = ax + art_w * scale
    next_start = ax + slot_w * scale
    f.leader([(first_end, y + slot_h * scale + 24), (next_start, y + slot_h * scale + 24)], CYAN)
    for xx in (first_end, next_start):
        f.leader([(xx, y + slot_h * scale + 16), (xx, y + slot_h * scale + 32)])
    f.text((first_end + next_start) / 2, y + slot_h * scale + 44, 'Visible gap', REG, CYAN, 'mt')
    f.save(output, 'foundations-items.png')

    f = Figure('Information hierarchy', 650)
    x, y = 240, 130
    f.image(shot, (x, y), crop=(40, 50, 1000, 490))
    for label, source_y, ly in [('Identity', 145, 175), ('Details', 260, 305),
                                ('Plot', 365, 410), ('Metadata', 460, 525)]:
        yy = y + source_y - 50
        f.label(30, ly, label)
        f.leader([(210, ly + 20), (230, yy), (239, yy)])
    f.save(output, 'foundations-hierarchy.png')

    f = Figure('Focus within the browsing rhythm', 530)
    # A scoped detail retaining both items, labels, and the complete focus border.
    x, y = 210, 145
    f.image(shot, (x, y), crop=(40, 560, 960, 900))
    first_mid = x + offx + parameter(landscape, 'item_w') / 2 - 40
    next_mid = first_mid + slot_w
    f.text(first_mid, 90, 'Current selection', BOLD, CYAN, 'mt')
    f.text(next_mid, 90, 'Neighbouring item', BOLD, MUTED, 'mt')
    for xx in (first_mid, next_mid):
        f.leader([(xx, 128), (xx, 144)])
    f.arrow((first_mid, 507), (next_mid, 507), both=True)
    f.save(output, 'foundations-focus.png')

    f = Figure('Reusing alignment and visual treatments', 1040)
    # Matched full-screen examples at identical scale, without overlays.
    for key, yy in [('row-square', 120), ('row-landscape', 580)]:
        f.image(shots[key], (320, yy), (720, 405))
        for label, target in [('Information', 200), ('Viewline', line_y), ('Artwork', 710), ('Item count', count_y)]:
            ty = yy + target * 0.375
            f.text(50, ty - 18, label, BOLD, CYAN)
            f.leader([(252, ty), (319, ty)])
    f.save(output, 'foundations-patterns.png')


if __name__ == '__main__':
    main()
