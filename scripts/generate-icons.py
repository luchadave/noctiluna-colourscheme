#!/usr/bin/env python3
"""Generate original Noctiluna SVG icons.

SPDX-License-Identifier: MIT
"""

from pathlib import Path
import json
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "desktop/icons/scalable"

palette = json.loads(
    (ROOT / "palette/noctiluna.json").read_text()
)

core = palette["core"]
normal = palette["terminal"]["normal"]
bright = palette["terminal"]["bright"]

BG = core["background"]
SURFACE = core["surface"]
FG = core["foreground"]
PINK = core["accent"]
GREEN = normal[2]
AMBER = normal[3]
PURPLE = normal[4]
MAGENTA = normal[5]
CYAN = normal[6]
RED = bright[1]
MUTED = bright[0]

generated = []


def write_icon(category, name, size, artwork):
    directory = OUTPUT / category
    directory.mkdir(parents=True, exist_ok=True)

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg"
     width="{size}" height="{size}"
     viewBox="0 0 {size} {size}">
  <!-- Noctiluna original artwork; MIT licence -->
{artwork}
</svg>
'''

    ET.fromstring(svg)

    path = directory / f"{name}.svg"
    path.write_text(svg)
    generated.append(path)


def folder(name, color, glyph=""):
    artwork = f'''
  <g stroke-linecap="round" stroke-linejoin="round">
    <path d="M4 13V8Q4 5 7 5H19L25 11H41
             Q44 11 44 15V39Q44 43 40 43H8
             Q4 43 4 39Z"
          fill="{SURFACE}"
          stroke="{color}"
          stroke-width="1.8"/>
    <g fill="none" stroke="{color}" stroke-width="1.7">
      {glyph}
    </g>
  </g>'''

    write_icon("places", name, 48, artwork)


# Places and folders

folder("folder", PINK)

folder("user-home", PINK, '''
<path d="M14 26L24 17L34 26
         M17 24V36H31V24
         M21 36V29H27V36"/>
''')

folder("folder-documents", PURPLE, '''
<path d="M17 16H27L32 21V37H17Z
         M27 16V22H32
         M21 27H28M21 32H28"/>
''')

folder("folder-download", CYAN, '''
<path d="M24 16V31
         M18 25L24 31L30 25
         M15 33V37H33V33"/>
''')

folder("folder-pictures", MAGENTA, '''
<rect x="13" y="17" width="22" height="20" rx="2"/>
<circle cx="20" cy="23" r="2.5"/>
<path d="M14 35L21 27L26 32L30 26L34 32"/>
''')

folder("folder-music", PURPLE, '''
<path d="M21 32V19L32 16V29
         M21 24L32 21"/>
<ellipse cx="17.5" cy="32" rx="3.5" ry="3"/>
<ellipse cx="28.5" cy="29" rx="3.5" ry="3"/>
''')

folder("folder-videos", RED, '''
<rect x="13" y="18" width="22" height="18" rx="2"/>
<path d="M21 23L29 27L21 32Z"/>
''')

folder("user-desktop", CYAN, '''
<rect x="12" y="17" width="24" height="16" rx="2"/>
<path d="M24 33V38M18 38H30"/>
''')

folder("folder-projects", GREEN, '''
<path d="M19 20L13 27L19 34
         M29 20L35 27L29 34
         M27 17L21 37"/>
''')

folder("folder-publicshare", AMBER, '''
<circle cx="24" cy="27" r="11"/>
<ellipse cx="24" cy="27" rx="5" ry="11"/>
<path d="M13 27H35"/>
''')

folder("folder-templates", MUTED, '''
<rect x="16" y="16" width="16" height="22" rx="2"/>
<path d="M20 22H28M20 27H28M20 32H26"/>
''')

folder("folder-locked", AMBER, '''
<rect x="17" y="26" width="14" height="12" rx="2"/>
<path d="M19 26V21
         A5 5 0 0 1 29 21V26
         M24 30V34"/>
''')


# Alternative icon names used by desktop environments.

aliases = {
    "folder-home": "user-home",
    "folder-downloads": "folder-download",
    "folder-desktop": "user-desktop",
    "folder-public": "folder-publicshare",
}

for alias, target in aliases.items():
    directory = OUTPUT / "places"
    source = directory / f"{target}.svg"
    destination = directory / f"{alias}.svg"
    destination.write_text(source.read_text())
    generated.append(destination)


# Directory MIME type compatibility

source = OUTPUT / "places/folder.svg"
destination = OUTPUT / "mimetypes/inode-directory.svg"

destination.parent.mkdir(parents=True, exist_ok=True)
destination.write_text(source.read_text())
generated.append(destination)


# Sidebar and special places

def outline_icon(category, name, glyph, color=PINK):
    artwork = f"""
  <g fill="none"
     stroke="{color}"
     stroke-width="2"
     stroke-linecap="round"
     stroke-linejoin="round">
    {glyph}
  </g>"""
    write_icon(category, name, 48, artwork)


trash = """
<path d="M9 14H39
         M13 14L15 41H33L35 14
         M18 14V7H30V14
         M21 21V34M27 21V34"/>
"""

outline_icon("places", "user-trash", trash)

outline_icon("places", "user-trash-full", trash + f"""
<path d="M16 24H32L31 39H17Z"
      fill="{PINK}" fill-opacity="0.35"
      stroke="none"/>
""")

outline_icon("devices", "computer", """
<rect x="5" y="7" width="38" height="27" rx="3"/>
<path d="M24 34V42M15 42H33"/>
""")

outline_icon("places", "network-workgroup", """
<rect x="17" y="4" width="14" height="12" rx="2"/>
<rect x="4" y="32" width="14" height="12" rx="2"/>
<rect x="30" y="32" width="14" height="12" rx="2"/>
<path d="M24 16V24M11 32V24H37V32"/>
""")

outline_icon("places", "applications-other", """
<rect x="6" y="6" width="15" height="15" rx="3"/>
<rect x="27" y="6" width="15" height="15" rx="3"/>
<rect x="6" y="27" width="15" height="15" rx="3"/>
<rect x="27" y="27" width="15" height="15" rx="3"/>
""")


# Special place compatibility aliases

place_aliases = [
    ("places", "trash", "places", "user-trash"),
    ("places", "trash-full", "places", "user-trash-full"),
    ("places", "network", "places", "network-workgroup"),
    ("places", "network-server", "places", "network-workgroup"),
    ("places", "applications-system", "places", "applications-other"),
    ("places", "folder-network", "places", "network-workgroup"),
    ("mimetypes", "inode-directory-trash", "places", "user-trash"),
]

for category, name, source_category, source_name in place_aliases:
    source = OUTPUT / source_category / f"{source_name}.svg"
    destination = OUTPUT / category / f"{name}.svg"
    destination.write_text(source.read_text())
    generated.append(destination)


# Application launcher compatibility

for name in (
    "applications",
    "applications-all",
    "system-software-install",
    "applications-accessories",
    "application-x-executable",
    "system-run",
    "start-here",
):
    source = OUTPUT / "places/applications-other.svg"
    destination = OUTPUT / "apps" / f"{name}.svg"
    destination.write_text(source.read_text())
    generated.append(destination)


# Additional special folders

folder("folder-applications", AMBER, """
<rect x="14" y="17" width="8" height="8" rx="1"/>
<rect x="26" y="17" width="8" height="8" rx="1"/>
<rect x="14" y="29" width="8" height="8" rx="1"/>
<rect x="26" y="29" width="8" height="8" rx="1"/>
""")

folder("folder-phone", FG, """
<rect x="17" y="15" width="14" height="24" rx="3"/>
<path d="M22 18H26M22 35H26"/>
""")

folder("folder-packages", AMBER, """
<path d="M13 20L24 15L35 20V33
         L24 39L13 33Z
         M13 20L24 26L35 20
         M24 26V39
         M18 18L30 24"/>
""")


print(f"Generated {len(generated)} Noctiluna icons.")

for path in sorted(generated):
    print(path.relative_to(ROOT))
