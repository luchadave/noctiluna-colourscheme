#!/usr/bin/env python3
"""Generate Noctiluna's Kvantum theme from KvFlatRed."""

from pathlib import Path
import json
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "desktop/kvantum/upstream/KvFlatRed"
OUTPUT = ROOT / "desktop/kvantum/Noctiluna"

palette = json.loads(
    (ROOT / "palette/noctiluna.json").read_text()
)

core = palette["core"]

BG = core["background"]
SURFACE = core["surface"]
FG = core["foreground"]
PINK = core["accent"]
SELECTION = core["selection"]

PURPLE = palette["terminal"]["normal"][4]
CYAN = palette["terminal"]["normal"][6]

OUTPUT.mkdir(parents=True, exist_ok=True)

# SVG colour mapping

colors = {
    # Backgrounds and surfaces
    "#000000": "#000000",
    "#101010": BG,
    "#141414": BG,
    "#171717": SURFACE,
    "#1e1e1e": SURFACE,
    "#232323": SURFACE,
    "#282828": SURFACE,
    "#2b2b2b": "#222222",
    "#373737": "#222222",
    "#383838": "#222222",
    "#3c3c3c": "#222222",
    "#3d3d3e": BG,
    "#414141": "#292929",
    "#464646": "#292929",
    "#4b4b4b": "#303030",
    "#505050": "#303030",
    "#555555": "#303030",
    "#5a5a5a": "#383838",
    "#5f5f5f": "#404040",
    "#626262": "#404040",
    "#646464": "#303030",
    "#666666": "#404040",
    "#6e6e6e": "#555555",
    "#787878": "#737373",
    "#7b7b7b": "#737373",
    "#828282": "#737373",
    "#8c8c8c": "#a3a3a3",
    "#969696": "#a3a3a3",
    "#a0a0a0": "#737373",
    "#aaaaaa": "#a3a3a3",
    "#d2d2d2": "#d4d4d4",
    "#dcdcdc": FG,
    "#e6e6e6": FG,
    "#f0f0f0": FG,
    "#ffffff": FG,

    # Dark red selection states
    "#650b0d": SELECTION,
    "#6a0c0d": SELECTION,
    "#700c0e": SELECTION,
    "#7e0e10": SELECTION,
    "#820003": SELECTION,
    "#830f11": SELECTION,
    "#870f11": SELECTION,
    "#890f11": SELECTION,
    "#8a1012": SELECTION,
    "#8c0003": SELECTION,
    "#8f1113": SELECTION,
    "#901012": SELECTION,

    # Primary accent states
    "#960003": "#db2777",
    "#981214": PINK,
    "#a21214": PINK,
    "#a21215": PINK,
    "#ad1316": PINK,
    "#b41416": PINK,
    "#be1416": PINK,
    "#bf1518": PINK,
    "#c61618": PINK,
    "#c61619": PINK,
    "#d8181b": "#f9a8d4",
    "#dc0003": "#f9a8d4",

    # Hover and focus states
    "#c86c00": PURPLE,
    "#ff6a00": PINK,
    "#ff8900": PINK,
    "#ff8c05": PINK,
    "#ffca00": PINK,

    # Secondary accents
    "#3daee9": CYAN,
    "#006edc": CYAN,
    "#2eb8e6": CYAN,
    "#b74aff": PURPLE,
    "#ff6666": PURPLE,

    # Bright red states
    "#fe0000": "#fb7185",
    "#ff2727": "#fb7185",
    "#ff2d30": "#fb7185",
}

hex_pattern = re.compile(
    r"#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b"
)


def recolor(match):
    value = match.group().lower()

    if len(value) == 4:
        value = "#" + "".join(c * 2 for c in value[1:])

    return colors.get(value, value)


# Recolour SVG paint attributes without modifying element IDs
# or references to gradients and other SVG resources.

svg = (SOURCE / "KvFlatRed.svg").read_text()

paint_pattern = re.compile(
    r'(\b(?:style|fill|stroke|stop-color|flood-color|lighting-color)=")([^"]*)(")'
)


def recolor_attribute(match):
    return (
        match.group(1)
        + hex_pattern.sub(recolor, match.group(2))
        + match.group(3)
    )


svg = paint_pattern.sub(recolor_attribute, svg)

# Targeted Noctiluna widget refinements.
ET.register_namespace("", "http://www.w3.org/2000/svg")
ET.register_namespace("xlink", "http://www.w3.org/1999/xlink")

root = ET.fromstring(svg)

def set_style(element, **properties):
    style = dict(
        item.split(":", 1)
        for item in element.get("style", "").split(";")
        if ":" in item
    )

    style.update(properties)

    element.set(
        "style",
        ";".join(f"{k}:{v}" for k, v in style.items())
    )

for element in root.iter():
    name = element.get("id", "")
    tag = element.tag.rsplit("}", 1)[-1]

    if name == "button-normal":
        set_style(element, fill="#222222")

    elif name.startswith("progress-pattern-normal"):
        if tag in ("path", "rect", "circle"):
            set_style(element, fill=PINK)

    elif name.startswith("slider-toggled"):
        if tag in ("path", "rect"):
            set_style(element, fill=PINK)

    elif name == "slidercursor-normal":
        set_style(element, fill=PINK, stroke=PINK)

    elif name == "slidercursor-focused":
        set_style(element, fill="#f9a8d4", stroke=PINK)

    elif name == "slidercursor-pressed":
        set_style(element, fill=PINK, stroke="#f9a8d4")

    elif name == "tab-toggled":
        set_style(element, fill=SELECTION)

svg = ET.tostring(root, encoding="unicode")

# Verify that the generated SVG remains valid XML.
ET.fromstring(svg)

(OUTPUT / "Noctiluna.svg").write_text(svg)

# Generate Kvantum configuration.

config = (SOURCE / "KvFlatRed.kvconfig").read_text()

# Use solid, palette-based tooltips instead of inherited artwork.
tooltip_start = config.index("[ToolTip]")
tooltip_end = config.index("[StatusBar]", tooltip_start)

config = (
    config[:tooltip_start]
    + """[ToolTip]
inherits=GenericFrame
frame=false
interior=false
text.shadow=0
text.margin=4

"""
    + config[tooltip_end:]
)


general_colors = {
    "window.color": BG,
    "base.color": SURFACE,
    "alt.base.color": "#222222",
    "button.color": "#222222",
    "light.color": "#404040",
    "mid.light.color": "#303030",
    "dark.color": BG,
    "mid.color": "#303030",
    "highlight.color": SELECTION,
    "inactive.highlight.color": SELECTION,
    "tooltip.base.color": SURFACE,
    "text.color": FG,
    "window.text.color": FG,
    "button.text.color": FG,
    "disabled.text.color": "#737373",
    "tooltip.text.color": FG,
    "highlight.text.color": FG,
    "link.color": CYAN,
    "link.visited.color": PURPLE,
}

settings = {
    "comment": "Noctiluna dark theme, derived from KvFlatRed",
    "popup_blurring": "false",
    "blurring": "false",
    "blur_translucent": "false",
    "translucent_windows": "false",
    "animate_states": "false",
    "disabled_icon_opacity": "50",
    "menu_shadow_depth": "3",
    "tooltip_shadow_depth": "3",
}

lines = []
section = ""

for line in config.splitlines():
    if line.startswith("["):
        section = line

    if "=" in line and not line.startswith("#"):
        key, value = line.split("=", 1)

        if section == "[GeneralColors]" and key in general_colors:
            value = general_colors[key]
        elif section == "[Tab]" and key in (
            "text.press.color",
            "text.toggle.color",
        ):
            value = PINK
        elif key in settings:
            value = settings[key]
        elif key == "author":
            value = "Tsu Jan; Noctiluna adaptation by luchadave"
        elif key.startswith("text.") and key.endswith(".color"):
            value = hex_pattern.sub(recolor, value)
            if value.lower() in ("white", "black"):
                value = FG

        line = f"{key}={value}"

    lines.append(line)

(OUTPUT / "Noctiluna.kvconfig").write_text(
    "\n".join(lines) + "\n"
)

print("Noctiluna Kvantum theme generated.")
print(f"Output: {OUTPUT}")
