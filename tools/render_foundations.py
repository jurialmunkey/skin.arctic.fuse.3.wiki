"""Render external layout annotations without modifying screenshot content.

Usage: python tools/render_foundations.py --skin PATH_TO_SKIN
Requires Pillow. The skin supplies the screenshot and layout measurements.
"""

import argparse
import os
from pathlib import Path
import shutil
import xml.etree.ElementTree as ET

from PIL import Image, ImageChops, ImageDraw, ImageFont


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skin", type=Path, required=True)
    args = parser.parse_args()
    skin = args.skin
    wiki = Path(__file__).resolve().parents[1]
    constants = {
        node.attrib["name"]: float(node.text)
        for node in ET.parse(skin / "1080i/Includes_Constants.xml").getroot().findall("constant")
    }

    def include(filename, name):
        root = ET.parse(skin / "1080i" / filename).getroot()
        return root.find(f"include[@name='{name}']")

    def value(text):
        return constants[text] if text in constants else float(text)

    def param(node, name):
        return value(node.find(f"param[@name='{name}']").text)

    def number(n):
        return f"{n:g}"

    core = include("Includes_Lists.xml", "List_Core")
    panel = include("Includes_Info.xml", "Info_Panel_Dimensions")
    viewline = include("Includes_Views.xml", "View_Line")
    dimensions = ET.parse(skin / "1080i/Includes_Dimensions.xml").getroot()
    furniture = dimensions.find("include[@name='Dimension_Furniture']")
    bottombar = dimensions.find("include[@name='Dimension_Bottombar']")
    pad = constants["view_pad"]
    row = constants["view_row"]
    artwork_top = row + param(core, "offset_y")
    artwork_bottom = artwork_top + constants["view_poster_item_h"]
    line_y = param(viewline, "top")
    count_y = 1080 - value(bottombar.findtext("bottom")) - value(furniture.findtext("height"))
    panel_x, panel_y = value(panel.findtext("left")), value(panel.findtext("top"))
    panel_w, panel_h = value(panel.findtext("width")), value(panel.findtext("height"))

    original_path = skin / "extras/viewtypes/row-poster.jpg"
    original = Image.open(original_path).convert("RGB")
    if original.size != (1920, 1080):
        raise ValueError(f"Expected a 1920x1080 screenshot, got {original.size}")

    # The screenshot is a single immutable layer at exactly half size.
    screenshot = original.resize((960, 540), Image.Resampling.LANCZOS)
    left, top = 240, 110
    right, bottom = left + screenshot.width, top + screenshot.height
    canvas = Image.new("RGB", (1620, 720), "#10151b")
    draw = ImageDraw.Draw(canvas)
    fonts = Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts"
    regular = ImageFont.truetype(str(fonts / "segoeui.ttf"), 20)
    bold = ImageFont.truetype(str(fonts / "segoeuib.ttf"), 22)
    title_font = ImageFont.truetype(str(fonts / "segoeuib.ttf"), 30)
    cyan, white = "#7dd9ee", "#e8edf0"

    def label(x, y, title, *lines):
        draw.text((x, y), title, font=bold, fill=cyan)
        for i, text in enumerate(lines):
            draw.text((x, y + 32 + i * 27), text, font=regular, fill=white)

    def edge_callout(y, text_y):
        edge_y = top + y / 2
        draw.line([(right + 1, edge_y), (right + 24, edge_y), (right + 38, text_y + 14)], fill=cyan, width=2)

    def left_callout(y):
        edge_y = top + y / 2
        draw.line([(left - 1, edge_y), (left - 16, edge_y)], fill=cyan, width=2)

    draw.text((32, 25), "Poster-row layout", font=title_font, fill=white)
    canvas.paste(screenshot, (left, top))
    draw.rectangle((left - 1, top - 1, right, bottom), outline="#69747c")

    # All measurement geometry stays outside the screenshot rectangle.
    bracket_y = top - 24
    draw.line((left, bracket_y, left + pad / 2, bracket_y), fill=cyan, width=2)
    for x in (left, left + pad / 2):
        draw.line((x, bracket_y - 7, x, bracket_y + 7), fill=cyan, width=2)
    draw.text((left + 8, bracket_y - 30), number(pad), font=regular, fill=cyan)
    bracket_x = left - 24
    draw.line((bracket_x, top, bracket_x, top + pad / 2), fill=cyan, width=2)
    for y in (top, top + pad / 2):
        draw.line((bracket_x - 7, y, bracket_x + 7, y), fill=cyan, width=2)
    draw.text((bracket_x - 46, top + 6), number(pad), font=regular, fill=cyan)

    label(1250, 134, "Information parent", f"x {number(panel_x)} / y {number(panel_y)}", f"{number(panel_w)} wide / {number(panel_h)} high")
    label(1250, 330, "Row container", f"top y {number(row)}")
    edge_callout(row, 330)
    label(1250, 420, "Artwork top", f"y {number(artwork_top)}")
    edge_callout(artwork_top, 420)
    label(1250, 550, "Artwork bottom", f"y {number(artwork_bottom)}")
    edge_callout(artwork_bottom, 550)
    label(32, 350, "Viewline", f"x {number(pad)} / centre y {number(line_y)}")
    left_callout(line_y)
    label(32, 565, "Item-count gutter", f"x {number(pad)} / centre y {number(count_y)}")
    left_callout(count_y)

    # Verify the annotations have left every screenshot pixel untouched.
    region = canvas.crop((left, top, right, bottom))
    if ImageChops.difference(region, screenshot).getbbox() is not None:
        raise ValueError("An annotation overlaps the screenshot")
    sources = wiki / "images/source"
    sources.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(original_path, sources / "row-poster.jpg")
    output = wiki / "images/01-layout-coordinates.png"
    canvas.save(output)
    print(f"Saved {output}; screenshot pixels verified unchanged at 50% scale.")


if __name__ == "__main__":
    main()
