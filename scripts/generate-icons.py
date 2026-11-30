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


# Application icon foundation

def app_icon(name, color, glyph):
    artwork = f"""
  <rect x="3" y="3" width="58" height="58"
        rx="12"
        fill="{SURFACE}"
        stroke="{color}"
        stroke-width="1.8"/>
  <g fill="none"
     stroke="{color}"
     stroke-width="2.5"
     stroke-linecap="round"
     stroke-linejoin="round">
    {glyph}
  </g>"""

    write_icon("apps", name, 64, artwork)


# Applications — Internet

app_icon("vivaldi", RED, """
<path d="M15 17
         Q19 14 23 21
         L33 39L45 18
         Q48 14 51 18
         Q53 21 50 25
         L36 48
         Q32 53 28 46
         L14 23
         Q12 19 15 17Z"/>
""")

app_icon("librewolf", CYAN, """
<path d="M12 14L26 21L32 18L38 21L52 14
         L48 33L40 45L32 52L24 45L16 33Z"/>
<path d="M20 31L27 35
         M44 31L37 35
         M27 43L32 40L37 43
         M32 40V48"/>
""")

app_icon("org.torproject.torbrowser-launcher", PURPLE, """
<path d="M32 11
         C29 20 13 25 13 39
         A19 16 0 0 0 51 39
         C51 25 35 20 32 11Z"/>
<path d="M32 20
         C28 29 21 32 21 40
         A11 10 0 0 0 43 40
         C43 32 36 29 32 20Z
         M32 29V49"/>
""")


# Applications — Communications

app_icon("thunderbird", CYAN, """
<rect x="14" y="25" width="36" height="24" rx="3"/>
<path d="M14 27L32 40L50 27
         M14 25Q13 10 32 12
         Q45 12 50 25
         M37 13L49 15L45 21"/>
""")

app_icon("fluux-messenger", PURPLE, """
<path d="M13 15H51V40H31L20 50V40H13Z"/>
<path d="M19 29H24L28 21L34 35L39 27H45"/>
""")

app_icon("lightning", AMBER, """
<path d="M14 13H50V41H30L19 51V41H14Z"/>
<path d="M34 18L24 31H33L29 39L42 25H33Z"/>
""")


# Applications — Privacy and secure communications

app_icon("signal-desktop", CYAN, """
<path d="M32 12
         A19 19 0 0 0 15 40
         L12 51L24 47
         A19 19 0 1 0 32 12Z"
      stroke-dasharray="3 3"/>
<path d="M32 18
         A13 13 0 0 0 21 38
         L19 44L26 42
         A13 13 0 1 0 32 18Z"/>
""")

app_icon("onionshare", PURPLE, """
<path d="M32 12
         C28 21 14 26 14 39
         A18 15 0 0 0 50 39
         C50 26 36 21 32 12Z"/>
<path d="M32 21
         C28 29 22 33 22 40
         A10 9 0 0 0 42 40
         C42 33 36 29 32 21Z"/>
<path d="M32 29V44
         M26 35L32 29L38 35"/>
""")


# Additional application identifier aliases

for name, target in (
    ("signal", "signal-desktop"),
    ("org.signal.Signal", "signal-desktop"),
    ("org.onionshare.OnionShare", "onionshare"),
):
    source = OUTPUT / "apps" / f"{target}.svg"
    destination = OUTPUT / "apps" / f"{name}.svg"
    destination.write_text(source.read_text())
    generated.append(destination)


# Applications — Development and utilities

app_icon("com.mitchellh.ghostty", GREEN, """
<path d="M16 46V28
         A16 16 0 0 1 48 28
         V46L40 40L32 47L24 40Z"/>
<path d="M23 25L29 31L23 37
         M34 37H41"/>
""")

app_icon("sublime-text", AMBER, """
<path d="M18 17L43 10L47 22
         L24 29L46 36V47
         L20 54L16 42L39 35L18 28Z"/>
""")

app_icon("io.github.DenysMb.Kontainer", CYAN, """
<path d="M32 11L50 21V43
         L32 53L14 43V21Z
         M14 21L32 32L50 21
         M32 32V53
         M23 16L41 27"/>
""")

app_icon("copyq", PURPLE, f"""
<rect x="14" y="17" width="28" height="35" rx="3"/>
<rect x="22" y="12" width="12" height="9"
      rx="2" fill="{SURFACE}"/>
<path d="M20 28H35M20 34H29"/>
<circle cx="42" cy="40" r="10" fill="{SURFACE}"/>
<path d="M43 42L52 51"/>
""")


# Development application aliases

for name, target in (
    ("ghostty", "com.mitchellh.ghostty"),
    ("kontainer", "io.github.DenysMb.Kontainer"),
):
    source = OUTPUT / "apps" / f"{target}.svg"
    destination = OUTPUT / "apps" / f"{name}.svg"
    destination.write_text(source.read_text())
    generated.append(destination)


# Applications — Productivity

app_icon("libreoffice-writer", CYAN, """
<path d="M17 11H37L47 21V53H17Z
         M37 11V21H47
         M23 29H40
         M23 36H40
         M23 43H35"/>
""")

app_icon("libreoffice-calc", GREEN, """
<path d="M17 11H37L47 21V53H17Z
         M37 11V21H47"/>
<rect x="23" y="27" width="18" height="19" rx="1"/>
<path d="M23 33H41
         M23 39H41
         M29 27V46
         M35 27V46"/>
""")

app_icon("libreoffice-impress", AMBER, """
<path d="M17 11H37L47 21V53H17Z
         M37 11V21H47"/>
<rect x="22" y="27" width="20" height="14" rx="1"/>
<path d="M32 41V47
         M26 47H38
         M25 37L30 32L34 35L39 30"/>
""")

app_icon("qpdfview", RED, f"""
<path d="M14 12H34L44 22V52H14Z
         M34 12V22H44
         M20 29H35
         M20 36H29
         M20 43H27"/>
<circle cx="42" cy="40" r="10" fill="{SURFACE}"/>
<path d="M49 47L55 53"/>
""")


# Applications — Document security

app_icon("press.freedom.dangerzone", GREEN, f"""
<path d="M14 12H33L43 22V51H14Z
         M33 12V22H43
         M20 28H31M20 35H27"/>
<path d="M39 28L52 33V43
         Q52 51 39 56
         Q26 51 26 43V33Z"
      fill="{SURFACE}"/>
<path d="M33 41L38 46L46 37"/>
""")


# Applications — Multimedia

app_icon("krita", PINK, f"""
<path d="M15 34
         C7 17 23 8 38 14
         C53 19 52 31 42 32H35
         Q29 32 32 39
         Q39 52 25 51
         Q17 48 15 34Z"/>
<circle cx="21" cy="22" r="2"/>
<circle cx="30" cy="18" r="2"/>
<circle cx="39" cy="23" r="2"/>
<path d="M30 46L47 19L53 23L36 50
         Q29 56 24 53Z"
      fill="{SURFACE}"/>
""")

app_icon("haruna", PURPLE, """
<rect x="11" y="15" width="42" height="34" rx="4"/>
<path d="M26 23L42 32L26 41Z"/>
<path d="M17 15V49M47 15V49" stroke-width="1.2"/>
""")

app_icon("qmmp", GREEN, """
<rect x="11" y="14" width="42" height="36" rx="4"/>
<path d="M18 37V29
         M25 37V23
         M32 37V19
         M39 37V26
         M46 37V31
         M19 43H23
         M30 43H34
         M41 43H45"/>
""")

app_icon("phototonic", AMBER, """
<path d="M12 21H22L26 15H38
         L42 21H52V48H12Z"/>
<circle cx="32" cy="34" r="10"/>
<circle cx="32" cy="34" r="5"/>
<path d="M44 26H47"/>
""")

app_icon("lximage-qt", CYAN, """
<rect x="11" y="13" width="42" height="38" rx="4"/>
<circle cx="23" cy="24" r="4"/>
<path d="M13 45L25 32L34 40L42 29L51 40"/>
""")

app_icon("skanpage", PURPLE, f"""
<path d="M17 12H39L47 20V46H17Z
         M39 12V20H47
         M23 27H41M23 34H41"/>
<path d="M12 42H52V52H12Z"
      fill="{SURFACE}"/>
<path d="M18 47H38M44 47H46"/>
""")


# Applications — System utilities

app_icon("pcmanfm-qt", PINK, """
<path d="M12 23V15H27L34 22H52V49H12Z
         M12 27H52"/>
""")

app_icon("lxqt-archiver", AMBER, """
<rect x="13" y="12" width="38" height="40" rx="3"/>
<path d="M28 12V34H36V12
         M28 19H36
         M28 26H36
         M28 34V43H36V34"/>
""")

app_icon("blueman", CYAN, """
<path d="M32 10V54L46 40L18 20
         M32 10L46 24L18 44"/>
""")

app_icon("kvantum", PURPLE, """
<path d="M17 13V51
         M45 13L17 32L47 51"/>
<circle cx="45" cy="13" r="3"/>
<circle cx="47" cy="51" r="3"/>
""")

app_icon("labwc_tweaks", PINK, """
<rect x="11" y="12" width="42" height="40" rx="3"/>
<path d="M11 21H53
         M20 28V44
         M32 28V44
         M44 28V44"/>
<path d="M16 33H24
         M28 39H36
         M40 31H48"
      stroke-width="4"/>
""")

app_icon("org.pulseaudio.pavucontrol", CYAN, """
<path d="M12 25H21L33 15V49L21 39H12Z"/>
<path d="M40 24Q49 32 40 40
         M46 17Q61 32 46 47"/>
""")

app_icon("qps", GREEN, """
<rect x="11" y="13" width="42" height="38" rx="3"/>
<path d="M16 34H23L28 23L35 42L41 29H48"/>
""")

app_icon("preferences-system", PURPLE, """
<circle cx="32" cy="32" r="14"/>
<circle cx="32" cy="32" r="6"/>
<path d="M32 12V18M32 46V52
         M12 32H18M46 32H52
         M18 18L22 22M42 42L46 46
         M18 46L22 42M42 22L46 18"
      stroke-width="4"/>
""")


# System application aliases

for name, target in (
    ("blueman-device", "blueman"),
    ("pavucontrol", "org.pulseaudio.pavucontrol"),
    ("kvantummanager", "kvantum"),
    ("labwc-tweaks", "labwc_tweaks"),
    ("lxqt-config", "preferences-system"),
):
    source = OUTPUT / "apps" / f"{target}.svg"
    destination = OUTPUT / "apps" / f"{name}.svg"
    destination.write_text(source.read_text())
    generated.append(destination)


# Applications — Desktop settings

app_icon("preferences-desktop-theme", PINK, """
<rect x="12" y="13" width="40" height="38" rx="3"/>
<path d="M12 22H52M32 22V51
         M18 29H26M18 35H26
         M38 29H46M38 35H46M38 41H46"/>
""")

app_icon("brightnesssettings", AMBER, """
<circle cx="32" cy="32" r="12"/>
<path d="M32 9V15M32 49V55
         M9 32H15M49 32H55
         M16 16L20 20M44 44L48 48
         M16 48L20 44M44 20L48 16"/>
""")

app_icon("preferences-desktop-filetype-association", PURPLE, """
<path d="M13 10H28L35 17V40H13Z
         M28 10V17H35"/>
<path d="M30 34L40 24
         Q47 20 51 26
         Q55 31 50 36
         L40 46
         Q34 51 29 45
         M37 37L30 44"/>
""")

app_icon("preferences-desktop-peripherals", CYAN, """
<rect x="9" y="14" width="46" height="27" rx="3"/>
<path d="M16 21H17M24 21H25
         M32 21H33M40 21H41M48 21H49
         M16 28H17M24 28H25
         M32 28H33M40 28H41M48 28H49
         M21 35H43"/>
<rect x="25" y="45" width="14" height="10" rx="5"/>
""")

app_icon("preferences-desktop-locale", GREEN, """
<circle cx="32" cy="32" r="20"/>
<ellipse cx="32" cy="32" rx="9" ry="20"/>
<path d="M12 32H52M16 21H48M16 43H48"/>
""")

app_icon("preferences-desktop-display", CYAN, """
<rect x="10" y="13" width="44" height="31" rx="3"/>
<path d="M32 44V52M22 52H42"/>
""")

app_icon("printer", MUTED, """
<path d="M20 25V12H44V25
         M17 44H12V25H52V44H47"/>
<rect x="18" y="35" width="28" height="18" rx="1"/>
<path d="M24 41H40M24 47H40M44 30H46"/>
""")


# Phone and mobile devices

outline_icon("devices", "phone", """
<rect x="14" y="4" width="20" height="40" rx="4"/>
<path d="M20 9H28M21 39H27"/>
""", FG)


# Device compatibility aliases

for name in ("smartphone", "phone-apple-iphone"):
    source = OUTPUT / "devices/phone.svg"
    destination = OUTPUT / "devices" / f"{name}.svg"
    destination.write_text(source.read_text())
    generated.append(destination)


# Applications — Gaming

app_icon("steam", CYAN, f"""
<circle cx="43" cy="22" r="12"/>
<circle cx="43" cy="22" r="7.5"
        stroke-width="2"/>
<path d="M32 19L20 35
         M48 33L30 46
         M10 32L23 38
         M8 40L20 46"/>
<circle cx="25" cy="42" r="8"
        fill="{SURFACE}"/>
<path d="M20 40L28 44"/>
""")

# Steam compatibility aliases

for name in ("com.valvesoftware.Steam", "steam-native"):
    source = OUTPUT / "apps/steam.svg"
    destination = OUTPUT / "apps" / f"{name}.svg"
    destination.write_text(source.read_text())
    generated.append(destination)


# Applications — Generic

app_icon("web-browser", CYAN, """
<circle cx="32" cy="32" r="20"/>
<ellipse cx="32" cy="32" rx="9" ry="20"/>
<path d="M12 32H52
         M16 22H48M16 42H48"/>
""")

app_icon("internet-mail", CYAN, """
<rect x="12" y="18" width="40" height="28" rx="3"/>
<path d="M12 21L32 36L52 21"/>
""")

app_icon("utilities-terminal", GREEN, """
<path d="M15 18L29 32L15 46
         M35 46H49"/>
""")

app_icon("accessories-text-editor", AMBER, f"""
<rect x="14" y="11" width="28" height="42" rx="3"/>
<path d="M21 21H35M21 30H35M21 39H28"/>
<path d="M33 44L48 23L54 28
         L39 49L30 53Z"
      fill="{SURFACE}"/>
""")

app_icon("internet-chat", PINK, """
<path d="M12 15H52V43H32L19 53V43H12Z
         M21 25H43M21 34H37"/>
""")

app_icon("applications-games", PURPLE, """
<path d="M18 19H46
         Q53 19 56 42
         Q57 53 47 47
         L39 39H25L17 47
         Q7 53 8 42
         Q11 19 18 19Z
         M15 31H29M22 24V38"/>
<circle cx="41" cy="28" r="2"/>
<circle cx="48" cy="35" r="2"/>
""")

app_icon("security-high", GREEN, """
<path d="M32 9L51 18V34
         Q51 46 32 55
         Q13 46 13 34V18Z
         M22 32L29 39L43 24"/>
""")

app_icon("application-default-icon", MUTED, """
<rect x="14" y="14" width="15" height="15" rx="3"/>
<rect x="35" y="14" width="15" height="15" rx="3"/>
<rect x="14" y="35" width="15" height="15" rx="3"/>
<rect x="35" y="35" width="15" height="15" rx="3"/>
""")


# Toolbar and symbolic action icons

def action_icon(name, glyph):
    artwork = f"""
  <g fill="none"
     stroke="{FG}"
     stroke-width="1.8"
     stroke-linecap="round"
     stroke-linejoin="round">
    {glyph}
  </g>"""

    write_icon("actions", name, 24, artwork)
    write_icon("actions", name + "-symbolic", 24, artwork)


actions = {
    # Navigation
    "go-previous":
        '<path d="M11 5L4 12L11 19M4 12H20"/>',

    "go-next":
        '<path d="M13 5L20 12L13 19M4 12H20"/>',

    "go-up":
        '<path d="M5 11L12 4L19 11M12 4V20"/>',

    "go-down":
        '<path d="M5 13L12 20L19 13M12 4V20"/>',

    "view-refresh":
        '<path d="M20 10A8 8 0 1 0 19 17M20 4V10H14"/>',

    "go-home":
        '<path d="M3 11L12 3L21 11M6 9V21H18V9M10 21V14H14V21"/>',

    "edit-find":
        '<circle cx="10" cy="10" r="6"/><path d="M14.5 14.5L21 21"/>',

    "window-close":
        '<path d="M5 5L19 19M19 5L5 19"/>',

    # File management
    "document-open":
        '<path d="M3 7V4H10L13 7H21V20H3Z"/>',

    "folder-new":
        '<path d="M3 7V4H10L13 7H21V20H3ZM12 10V17M8.5 13.5H15.5"/>',

    "document-new":
        '<path d="M5 3H14L19 8V21H5ZM14 3V8H19M12 11V18M8.5 14.5H15.5"/>',

    "document-properties":
        '<path d="M5 3H14L19 8V21H5ZM14 3V8H19M9 12H15M9 16H15"/>',

    "edit-delete":
        '<path d="M4 6H20M7 6L8 21H16L17 6M9 6V3H15V6M10 10V17M14 10V17"/>',

    "document-save":
        '<path d="M4 3H17L21 7V21H4ZM8 3V10H16V3M8 21V14H17V21"/>',

    "document-save-as":
        '<path d="M4 3H16L20 7V21H4ZM8 3V10H15V3M8 21V15H15M17 13V19M14 16H20"/>',

    "document-send":
        '<path d="M3 4L21 12L3 20L7 12ZM7 12H21"/>',

    # Editing
    "edit-cut":
        '<circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M8 8L21 20M8 16L21 4"/>',

    "edit-copy":
        '<rect x="8" y="8" width="13" height="13" rx="2"/><path d="M16 5V3H3V16H5"/>',

    "edit-paste":
        '<rect x="5" y="5" width="14" height="16" rx="2"/><rect x="9" y="3" width="6" height="5" rx="1"/>',

    "edit-undo":
        '<path d="M9 4L3 10L9 16M3 10H15A6 6 0 0 1 15 22"/>',

    "edit-redo":
        '<path d="M15 4L21 10L15 16M21 10H9A6 6 0 0 0 9 22"/>',

    "dialog-ok":
        '<path d="M4 12L9 17L20 6"/>',

    "list-add":
        '<path d="M12 4V20M4 12H20"/>',

    "list-remove":
        '<path d="M4 12H20"/>',

    # View controls
    "view-grid":
        '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/>',

    "view-list":
        '<path d="M8 5H21M8 12H21M8 19H21M3 5H4M3 12H4M3 19H4"/>',

    "view-list-details":
        '<path d="M3 4H21V20H3ZM3 9H21M3 14H21M9 4V20"/>',

    "view-preview":
        '<rect x="3" y="3" width="18" height="18" rx="2"/><circle cx="9" cy="9" r="2"/><path d="M4 19L10 12L14 16L17 11L21 15"/>',

    "zoom-in":
        '<circle cx="10" cy="10" r="6"/><path d="M14.5 14.5L21 21M10 7V13M7 10H13"/>',

    "zoom-out":
        '<circle cx="10" cy="10" r="6"/><path d="M14.5 14.5L21 21M7 10H13"/>',

    "view-fullscreen":
        '<path d="M3 9V3H9M15 3H21V9M21 15V21H15M9 21H3V15"/>',

    "view-restore":
        '<path d="M3 3L9 9M9 3V9H3M21 3L15 9M15 3V9H21M3 21L9 15M3 15H9V21M21 21L15 15M21 15H15V21"/>',
}

for name, glyph in actions.items():
    action_icon(name, glyph)


# Additional file manager actions

extra_actions = {
    "document-open-recent":
        '<path d="M3 7V4H10L13 7H21V20H3Z"/><circle cx="13" cy="13" r="4.5"/><path d="M13 10V13L15 15"/>',

    "edit-clear":
        '<path d="M3 14L13 4L21 12L12 21H9ZM8 9L17 18M12 21H21"/>',

    "edit-rename":
        '<path d="M3 5H21V19H3ZM12 5V19M9 5H15M9 19H15"/>',

    "edit-select-all":
        '<rect x="3" y="3" width="18" height="18" rx="2" stroke-dasharray="3 3"/><path d="M7 12L10 15L17 8"/>',

    "go-jump":
        '<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="3"/>',

    "view-sort-ascending":
        '<path d="M6 20V4M2 8L6 4L10 8M13 6H17M13 12H19M13 18H22"/>',

    "view-sort-descending":
        '<path d="M6 4V20M2 16L6 20L10 16M13 6H22M13 12H19M13 18H17"/>',
}

for name, glyph in extra_actions.items():
    action_icon(name, glyph)


# File manager compatibility aliases

for name, target in (
    ("view-list-icons", "view-grid"),
    ("view-list-text", "view-list"),
):
    for suffix in ("", "-symbolic"):
        source = OUTPUT / "actions" / f"{target}{suffix}.svg"
        destination = OUTPUT / "actions" / f"{name}{suffix}.svg"
        destination.write_text(source.read_text())
        generated.append(destination)


# Remote folder compatibility

source = OUTPUT / "places/folder-network.svg"
destination = OUTPUT / "places/folder-remote.svg"
destination.write_text(source.read_text())
generated.append(destination)


# MIME type icons — Documents and source code

def mime_icon(name, color, glyph):
    artwork = f"""
  <g stroke-linecap="round" stroke-linejoin="round">
    <path d="M7 3H29L41 15V45H7Z"
          fill="{SURFACE}"
          stroke="{color}"
          stroke-width="1.8"/>
    <path d="M29 3V15H41"
          fill="none"
          stroke="{color}"
          stroke-width="1.8"/>
    <g fill="none"
       stroke="{color}"
       stroke-width="1.8">
      {glyph}
    </g>
  </g>"""

    write_icon("mimetypes", name, 48, artwork)


mime_icon("text-plain", MUTED, """
<path d="M13 21H35M13 27H35M13 33H35M13 39H28"/>
""")

mime_icon("text-markdown", CYAN, """
<path d="M12 34V22L18 28L24 22V34
         M32 22V34M27 29L32 34L37 29"/>
""")

mime_icon("text-x-python", GREEN, """
<path d="M14 37V21H21Q29 21 29 27
         Q29 32 21 32H14
         M30 21L35 29L40 21
         M35 29V37"/>
""")

mime_icon("application-javascript", AMBER, """
<path d="M22 21V33Q22 39 16 37
         L12 34
         M36 23Q27 18 27 26
         Q27 29 32 29
         Q40 29 36 35
         Q32 40 26 35"/>
""")

mime_icon("application-typescript", CYAN, """
<path d="M11 21H25M18 21V37
         M36 23Q27 18 27 26
         Q27 29 32 29
         Q40 29 36 35
         Q32 40 26 35"/>
""")

mime_icon("application-json", PURPLE, """
<path d="M19 20Q14 20 14 25V27L10 29
         L14 31V33Q14 38 19 38
         M29 20Q34 20 34 25V27L38 29
         L34 31V33Q34 38 29 38"/>
""")

mime_icon("text-html", RED, """
<path d="M18 22L11 29L18 36
         M30 22L37 29L30 36
         M27 20L21 38"/>
""")

mime_icon("text-css", CYAN, """
<path d="M15 22H36L32 37L24 40
         L16 37L15 32
         M17 27H31L29 33H20"/>
""")

mime_icon("application-yaml", PURPLE, """
<path d="M12 21L19 29L26 21M19 29V38
         M28 38L33 21L38 38M30 32H36"/>
""")

mime_icon("application-x-shellscript", GREEN, """
<path d="M13 22L21 29L13 36M25 36H36"/>
""")

mime_icon("application-pdf", RED, """
<path d="M14 37Q26 19 26 22
         Q22 33 36 33
         Q40 29 31 30
         Q15 32 14 37Z"/>
""")

mime_icon("application-x-rpm", AMBER, """
<path d="M12 23L24 18L36 23V35
         L24 41L12 35Z
         M12 23L24 29L36 23
         M24 29V41M18 21L30 26"/>
""")

mime_icon("application-zip", PURPLE, """
<path d="M21 18V31H27V18
         M21 22H27M21 27H27
         M21 31V38H27V31"/>
""")

mime_icon("image-svg+xml", PINK, """
<path d="M13 36Q13 19 35 22
         M13 36L35 22"/>
<circle cx="13" cy="36" r="2.5"/>
<circle cx="35" cy="22" r="2.5"/>
<circle cx="24" cy="29" r="2.5"/>
""")


# MIME type compatibility aliases

mime_aliases = {
    "text-x-generic": "text-plain",
    "text-x-markdown": "text-markdown",
    "application-x-python": "text-x-python",
    "application-x-javascript": "application-javascript",
    "text-javascript": "application-javascript",
    "text-typescript": "application-typescript",
    "text-x-typescript": "application-typescript",
    "text-x-json": "application-json",
    "text-x-yaml": "application-yaml",
    "text-yaml": "application-yaml",
    "text-x-shellscript": "application-x-shellscript",
    "application-x-source-rpm": "application-x-rpm",
    "application-x-tar": "application-zip",
    "application-gzip": "application-zip",
    "application-x-compressed-tar": "application-zip",
    "application-x-xz": "application-zip",
    "application-x-xz-compressed-tar": "application-zip",
    "application-x-7z-compressed": "application-zip",
    "application-vnd.rar": "application-zip",
    "application-x-rar": "application-zip",
    "application-x-archive": "application-zip",
    "application-zstd": "application-zip",
    "application-x-zstd-compressed-tar": "application-zip",
}

for name, target in mime_aliases.items():
    source = OUTPUT / "mimetypes" / f"{target}.svg"
    destination = OUTPUT / "mimetypes" / f"{name}.svg"
    destination.write_text(source.read_text())
    generated.append(destination)


# MIME types — Office documents

mime_icon("application-msword", CYAN, """
<path d="M13 21H35M13 27H35
         M13 33H35M13 39H28"/>
""")

mime_icon("application-vnd.ms-excel", GREEN, """
<rect x="13" y="20" width="22" height="19"/>
<path d="M13 26H35M13 32H35
         M20 20V39M28 20V39"/>
""")

mime_icon("application-vnd.ms-powerpoint", AMBER, """
<rect x="12" y="20" width="24" height="16"/>
<path d="M24 36V41M18 41H30
         M16 32L22 25L27 29L32 23"/>
""")

mime_icon("application-vnd.oasis.opendocument-graphics", PINK, """
<circle cx="19" cy="26" r="6"/>
<rect x="24" y="29" width="12" height="12" rx="1"/>
""")

mime_icon("application-vnd.oasis.opendocument-database", PURPLE, """
<ellipse cx="24" cy="22" rx="11" ry="4"/>
<path d="M13 22V37
         A11 4 0 0 0 35 37V22
         M13 29A11 4 0 0 0 35 29"/>
""")

mime_icon("application-vnd.oasis.opendocument-formula", PURPLE, """
<path d="M33 20H15L25 30L15 40H33"/>
""")


# MIME types — Multimedia

mime_icon("image-x-generic", PINK, """
<rect x="12" y="19" width="24" height="21" rx="2"/>
<circle cx="19" cy="25" r="2.5"/>
<path d="M13 38L21 30L26 35L31 28L36 33"/>
""")

mime_icon("audio-x-generic", PURPLE, """
<path d="M21 35V21L33 18V31
         M21 26L33 23"/>
<ellipse cx="17" cy="35" rx="4" ry="3"/>
<ellipse cx="29" cy="31" rx="4" ry="3"/>
""")

mime_icon("video-x-generic", RED, """
<rect x="12" y="20" width="24" height="20" rx="2"/>
<path d="M21 25L30 30L21 35Z"/>
""")

mime_icon("application-x-krita", AMBER, """
<path d="M13 22L24 17L35 22L24 27Z
         M13 29L24 34L35 29
         M13 36L24 41L35 36"/>
""")

mime_icon("font-x-generic", CYAN, """
<path d="M12 40L21 19L30 40
         M15 33H27
         M31 39L35 30L39 39
         M33 35H37"/>
""")


# Office and multimedia compatibility aliases

format_groups = {
    "application-msword": [
        "application-vnd.ms-word",
        "application-vnd.openxmlformats-officedocument.wordprocessingml.document",
        "application-vnd.openxmlformats-officedocument.wordprocessingml.template",
        "application-vnd.ms-word.document.macroenabled.12",
        "application-vnd.oasis.opendocument.text",
        "application-vnd.oasis.opendocument.text-template",
        "application-vnd.oasis.opendocument.text-master",
        "application-rtf",
        "text-rtf",
        "libreoffice-oasis-text",
    ],

    "application-vnd.ms-excel": [
        "application-msexcel",
        "application-vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        "application-vnd.openxmlformats-officedocument.spreadsheetml.template",
        "application-vnd.ms-excel.sheet.macroenabled.12",
        "application-vnd.ms-excel.sheet.binary.macroenabled.12",
        "application-vnd.oasis.opendocument.spreadsheet",
        "application-vnd.oasis.opendocument.spreadsheet-template",
        "text-csv",
        "text-tab-separated-values",
        "libreoffice-oasis-spreadsheet",
    ],

    "application-vnd.ms-powerpoint": [
        "application-mspowerpoint",
        "application-vnd.openxmlformats-officedocument.presentationml.presentation",
        "application-vnd.openxmlformats-officedocument.presentationml.slideshow",
        "application-vnd.openxmlformats-officedocument.presentationml.template",
        "application-vnd.ms-powerpoint.presentation.macroenabled.12",
        "application-vnd.oasis.opendocument.presentation",
        "application-vnd.oasis.opendocument.presentation-template",
        "libreoffice-oasis-presentation",
    ],

    "application-vnd.oasis.opendocument-graphics": [
        "application-vnd.oasis.opendocument.graphics",
        "application-vnd.oasis.opendocument.graphics-template",
    ],

    "application-vnd.oasis.opendocument-database": [
        "application-vnd.oasis.opendocument.database",
        "application-vnd.ms-access",
        "application-x-msaccess",
        "application-x-ms-access",
        "application-vnd.sqlite3",
        "application-x-sqlite3",
        "application-x-sqlite2",
        "application-sql",
        "text-x-sql",
    ],

    "application-vnd.oasis.opendocument-formula": [
        "application-vnd.oasis.opendocument.formula",
        "application-vnd.oasis.opendocument.formula-template",
    ],

    "image-x-generic": [
        "image-jpeg",
        "image-png",
        "image-gif",
        "image-webp",
        "image-avif",
        "image-bmp",
        "image-x-ms-bmp",
        "image-tiff",
        "image-heic",
        "image-heif",
        "image-x-icon",
        "image-vnd.microsoft.icon",
        "image-x-canon-cr2",
        "image-x-canon-cr3",
        "image-x-nikon-nef",
        "image-x-sony-arw",
        "image-x-adobe-dng",
        "image-x-fuji-raf",
        "image-x-panasonic-rw2",
    ],

    "audio-x-generic": [
        "audio-mpeg",
        "audio-flac",
        "audio-x-flac",
        "audio-wav",
        "audio-x-wav",
        "audio-vnd.wave",
        "audio-ogg",
        "audio-opus",
        "audio-aac",
        "audio-mp4",
        "audio-x-m4a",
        "audio-x-ms-wma",
        "audio-x-aiff",
        "audio-webm",
    ],

    "video-x-generic": [
        "video-mp4",
        "video-x-matroska",
        "video-x-msvideo",
        "video-quicktime",
        "video-webm",
        "video-mpeg",
        "video-x-ms-wmv",
        "video-x-m4v",
        "video-x-flv",
        "video-mp2t",
        "video-ogg",
    ],

    "application-x-krita": [
        "application-x-kra",
        "image-vnd.adobe.photoshop",
        "image-x-psd",
        "image-x-xcf",
        "image-openraster",
    ],

    "font-x-generic": [
        "font-otf",
        "font-ttf",
        "font-woff",
        "font-woff2",
        "font-collection",
        "application-x-font-otf",
        "application-x-font-ttf",
        "application-x-font-type1",
        "application-font-woff",
        "application-x-font-woff",
        "application-x-font-woff2",
    ],
}

for target, names in format_groups.items():
    source = OUTPUT / "mimetypes" / f"{target}.svg"

    for name in names:
        destination = OUTPUT / "mimetypes" / f"{name}.svg"

        if destination.exists() and destination in generated:
            raise RuntimeError(f"Duplicate icon: {name}")

        destination.write_text(source.read_text())
        generated.append(destination)


# MIME types — Audiobooks and e-books

mime_icon("audio-x-m4b", PURPLE, """
<path d="M13 30V27
         A11 11 0 0 1 35 27V30"/>
<rect x="11" y="27" width="6" height="10" rx="2"/>
<rect x="31" y="27" width="6" height="10" rx="2"/>
<path d="M19 29L24 32L29 29V39
         L24 42L19 39Z
         M24 32V42"/>
""")

mime_icon("application-epub+zip", CYAN, """
<path d="M12 22Q18 19 24 24
         Q30 19 36 22V38
         Q30 35 24 40
         Q18 35 12 38Z
         M24 24V40"/>
""")


# Dedicated audiobook folder

folder("folder-audiobooks", PURPLE, """
<path d="M14 29V25
         A10 10 0 0 1 34 25V29"/>
<rect x="12" y="26" width="6" height="10" rx="2"/>
<rect x="30" y="26" width="6" height="10" rx="2"/>
<path d="M19 28L24 31L29 28V37
         L24 40L19 37Z
         M24 31V40"/>
""")


# MIME types — Configuration and development

mime_icon("text-x-config", MUTED, """
<path d="M13 22H35M13 30H35M13 38H35"/>
<path d="M19 19V25
         M29 27V33
         M23 35V41"
      stroke-width="3"/>
""")

mime_icon("text-x-source", AMBER, """
<path d="M18 22L11 29L18 36
         M30 22L37 29L30 36
         M27 20L21 38"/>
""")


# MIME types — Disk images and security

mime_icon("application-x-cd-image", CYAN, """
<circle cx="24" cy="30" r="11"/>
<circle cx="24" cy="30" r="3"/>
<path d="M16 22L20 26
         M28 34L32 38"/>
""")

mime_icon("application-certificate", GREEN, """
<path d="M24 18L35 23V31
         Q35 37 24 42
         Q13 37 13 31V23Z
         M18 29L22 33L30 25"/>
""")


# MIME types — Subtitles and unknown files

mime_icon("application-x-subrip", RED, """
<rect x="11" y="20" width="26" height="20" rx="2"/>
<path d="M15 29H22M26 29H33
         M15 35H26M30 35H33"/>
""")

mime_icon("application-octet-stream", MUTED, """
<path d="M18 24
         A6 6 0 1 1 27 29
         Q24 31 24 34"/>
<circle cx="24" cy="39" r="1"/>
""")


# Additional MIME compatibility aliases

additional_formats = {
    "audio-x-m4b": [
        "audio-m4b",
        "audio-audiobook",
        "audio-vnd.audible.aax",
        "audio-x-pn-audibleaudio",
    ],

    "application-epub+zip": [
        "application-x-mobipocket-ebook",
        "application-vnd.amazon.ebook",
        "application-vnd.amazon.mobi8-ebook",
        "application-x-fictionbook+xml",
        "application-x-fictionbook",
        "application-x-mobi8-ebook",
    ],

    "text-x-config": [
        "application-toml",
        "text-x-toml",
        "text-x-ini",
        "text-x-log",
        "application-x-desktop",
        "text-x-systemd-unit",
        "text-x-makefile",
        "text-x-cmake",
    ],

    "text-x-source": [
        "text-x-c",
        "text-x-c++",
        "text-x-csrc",
        "text-x-chdr",
        "text-x-c++src",
        "text-x-c++hdr",
        "text-x-rust",
        "text-rust",
        "text-x-go",
        "text-x-java",
        "text-x-ruby",
        "application-x-ruby",
        "application-x-perl",
        "application-x-php",
        "text-x-lua",
        "application-xml",
        "text-xml",
        "application-rss+xml",
        "text-x-opml+xml",
        "text-x-patch",
        "text-x-diff",
    ],

    "application-x-cd-image": [
        "application-x-iso9660-image",
        "application-x-iso",
        "application-x-raw-disk-image",
        "application-x-qemu-disk",
        "application-x-vhd-disk",
        "application-x-vmdk-disk",
        "application-x-vdi-disk",
    ],

    "application-certificate": [
        "application-x-x509-ca-cert",
        "application-x-x509-user-cert",
        "application-pkix-cert",
        "application-x-pem-file",
        "application-x-pem-key",
        "application-pgp-keys",
        "application-pgp-encrypted",
        "application-pgp-signature",
        "application-x-pkcs12",
        "application-pkcs12",
    ],

    "application-x-subrip": [
        "application-x-srt",
        "text-vtt",
        "text-x-ssa",
        "text-x-ass",
        "text-x-subviewer",
    ],

    "application-octet-stream": [
        "application-x-generic",
        "unknown",
    ],

    "application-x-rpm": [
        "application-x-deb",
        "application-vnd.debian.binary-package",
        "application-vnd.appimage",
        "application-x-iso9660-appimage",
        "application-vnd.flatpak",
    ],

    "application-zip": [
        "application-x-bzip",
        "application-x-bzip2",
        "application-x-bzip-compressed-tar",
        "application-x-lzma",
        "application-x-lzip",
        "application-x-cpio",
        "application-x-gzip",
    ],
}

for target, names in additional_formats.items():
    source = OUTPUT / "mimetypes" / f"{target}.svg"

    for name in names:
        destination = OUTPUT / "mimetypes" / f"{name}.svg"

        if destination in generated:
            raise RuntimeError(f"Duplicate icon: {name}")

        destination.write_text(source.read_text())
        generated.append(destination)


# Fedora MIME compatibility aliases

fedora_mime_aliases = {
    "application-vnd.efi.iso":
        "application-x-cd-image",

    "application-vnd.oasis.opendocument.base":
        "application-vnd.oasis.opendocument-database",

    "application-vnd.sun.xml.base":
        "application-vnd.oasis.opendocument-database",
}

for name, target in fedora_mime_aliases.items():
    source = OUTPUT / "mimetypes" / f"{target}.svg"
    destination = OUTPUT / "mimetypes" / f"{name}.svg"

    if destination in generated:
        raise RuntimeError(f"Duplicate icon: {name}")

    destination.write_text(source.read_text())
    generated.append(destination)


# Device icons

device_icons = {
    "drive-harddisk": (CYAN, """
        <rect x="5" y="7" width="38" height="34" rx="5"/>
        <circle cx="24" cy="21" r="10"/>
        <circle cx="24" cy="21" r="2.5"/>
        <path d="M7 34H41M11 37H15M19 37H23"/>
    """),

    "drive-removable-media-usb": (AMBER, """
        <rect x="13" y="15" width="22" height="29" rx="4"/>
        <path d="M17 15V4H31V15
                 M21 8V11M27 8V11M20 36H28"/>
    """),

    "media-flash-sd-mmc": (PURPLE, """
        <path d="M13 3H35V44H9V12Z
                 M17 4V16M23 4V16M29 4V16
                 M15 35H29"/>
    """),

    "media-optical": (CYAN, """
        <circle cx="24" cy="24" r="19"/>
        <circle cx="24" cy="24" r="5"/>
        <path d="M10 10L19 19M29 29L38 38"/>
    """),

    "drive-optical": (CYAN, """
        <rect x="4" y="12" width="40" height="25" rx="4"/>
        <path d="M9 19H39M9 30H30M35 30H39"/>
    """),

    "drive-harddisk-solidstate": (CYAN, """
        <rect x="5" y="7" width="38" height="34" rx="5"/>
        <rect x="11" y="13" width="26" height="19" rx="2"/>
        <path d="M15 17H21V27H15Z
                 M27 17H33V27H27Z
                 M12 37H15M19 37H22M26 37H29"/>
    """),

    "input-keyboard": (FG, """
        <rect x="3" y="10" width="42" height="28" rx="4"/>
        <path d="M9 17H11M16 17H18M23 17H25
                 M30 17H32M37 17H39
                 M9 23H11M16 23H18M23 23H25
                 M30 23H32M37 23H39
                 M9 29H11M16 29H18M23 29H25
                 M30 29H32M37 29H39
                 M15 34H33"/>
    """),

    "input-mouse": (FG, """
        <rect x="12" y="3" width="24" height="42" rx="12"/>
        <path d="M12 19H36M24 3V19M24 8V13"/>
    """),

    "input-gaming": (PURPLE, """
        <path d="M15 12H33Q39 12 41 21L45 34
                 Q46 42 38 39L30 30H18L10 39
                 Q2 42 3 34L7 21Q9 12 15 12Z
                 M15 18V28M10 23H20"/>
        <circle cx="33" cy="20" r="2"/>
        <circle cx="38" cy="26" r="2"/>
    """),

    "audio-headphones": (PURPLE, """
        <path d="M7 27V21A17 17 0 0 1 41 21V27"/>
        <rect x="5" y="24" width="9" height="17" rx="3"/>
        <rect x="34" y="24" width="9" height="17" rx="3"/>
    """),

    "audio-headset": (PURPLE, """
        <path d="M7 27V21A17 17 0 0 1 41 21V27"/>
        <rect x="5" y="24" width="9" height="14" rx="3"/>
        <rect x="34" y="24" width="9" height="14" rx="3"/>
        <path d="M38 38V42H25"/>
        <rect x="20" y="39" width="7" height="6" rx="2"/>
    """),

    "audio-speakers": (CYAN, """
        <rect x="10" y="3" width="28" height="42" rx="4"/>
        <circle cx="24" cy="14" r="5"/>
        <circle cx="24" cy="32" r="9"/>
        <circle cx="24" cy="32" r="3"/>
    """),

    "audio-input-microphone": (CYAN, """
        <rect x="17" y="3" width="14" height="28" rx="7"/>
        <path d="M10 22V25A14 14 0 0 0 38 25V22
                 M24 39V45M16 45H32"/>
    """),

    "camera-photo": (AMBER, """
        <path d="M4 15H14L18 8H30L34 15H44V39H4Z"/>
        <circle cx="24" cy="26" r="9"/>
        <circle cx="38" cy="20" r="1"/>
    """),

    "camera-web": (AMBER, """
        <circle cx="24" cy="20" r="16"/>
        <circle cx="24" cy="20" r="8"/>
        <path d="M24 36V43M14 43H34"/>
    """),

    "scanner": (PURPLE, """
        <path d="M5 23L13 6H36L43 23V39H5Z
                 M5 23H43M13 13H35L38 20H10Z
                 M11 32H17M22 32H28"/>
    """),

    "printer": (MUTED, """
        <rect x="4" y="14" width="40" height="23" rx="3"/>
        <path d="M12 14V3H36V14
                 M12 28H36V45H12Z
                 M17 34H31M17 39H31
                 M34 21H38"/>
    """),

    "video-display": (CYAN, """
        <rect x="3" y="5" width="42" height="29" rx="3"/>
        <path d="M24 34V43M14 43H34"/>
    """),

    "battery": (GREEN, """
        <rect x="4" y="12" width="36" height="24" rx="3"/>
        <path d="M40 19H44V29H40
                 M10 18H18V30H10Z
                 M22 18H34V30H22Z"/>
    """),

    "network-wireless": (CYAN, """
        <path d="M3 15Q24 -2 45 15
                 M10 23Q24 11 38 23
                 M17 31Q24 25 31 31"/>
        <circle cx="24" cy="39" r="2"/>
    """),

    "network-wired": (CYAN, """
        <rect x="15" y="3" width="18" height="15" rx="2"/>
        <rect x="3" y="32" width="18" height="13" rx="2"/>
        <rect x="27" y="32" width="18" height="13" rx="2"/>
        <path d="M24 18V25M12 32V25H36V32"/>
    """),
}

for name, (color, glyph) in device_icons.items():
    outline_icon("devices", name, glyph, color)


# Device compatibility aliases

device_aliases = {
    "drive-harddisk-system": "drive-harddisk",
    "drive-harddisk-usb": "drive-removable-media-usb",
    "drive-removable-media": "drive-removable-media-usb",
    "media-flash": "media-flash-sd-mmc",
    "media-flash-usb": "drive-removable-media-usb",
    "media-optical-cd": "media-optical",
    "media-optical-dvd": "media-optical",
    "media-optical-bd": "media-optical",
    "input-keyboard-usb": "input-keyboard",
    "input-mouse-usb": "input-mouse",
    "input-touchpad": "input-mouse",
    "audio-card": "audio-speakers",
    "multimedia-player": "audio-headphones",
    "camera-video": "camera-web",
    "printer-network": "printer",
    "network-wireless-router": "network-wireless",
    "network-ethernet": "network-wired",
}

for name, target in device_aliases.items():
    source = OUTPUT / "devices" / f"{target}.svg"
    destination = OUTPUT / "devices" / f"{name}.svg"

    if destination in generated:
        raise RuntimeError(f"Duplicate icon: {name}")

    destination.write_text(source.read_text())
    generated.append(destination)


# System status icons

def status_icon(name, glyph, color=FG):
    artwork = f"""
  <g fill="none"
     stroke="{color}"
     stroke-width="1.8"
     stroke-linecap="round"
     stroke-linejoin="round">
    {glyph}
  </g>"""

    write_icon("status", name, 24, artwork)
    write_icon("status", name + "-symbolic", 24, artwork)


# Battery levels and charging states

battery_outline = (
    '<rect x="2" y="6" width="18" height="12" rx="2"/>'
    '<path d="M22 10V14"/>'
)

for level in range(0, 101, 10):
    color = RED if level <= 10 else AMBER if level <= 20 else FG

    charge = ""
    if level:
        charge = (
            f'<rect x="5" y="9" width="{12 * level / 100:g}" '
            'height="6" rx="0.7" fill="currentColor" stroke="none"/>'
        )
        charge = charge.replace("currentColor", color)

    status_icon(
        f"battery-level-{level}",
        battery_outline + charge,
        color,
    )

    status_icon(
        f"battery-level-{level}-charging",
        battery_outline +
        '<path d="M12 8L8 13H12L10 16L15 11H11Z"/>',
        GREEN,
    )


# Wireless signal strengths

wifi_arcs = [
    '<circle cx="12" cy="19" r="1"/>',
    '<path d="M9 15Q12 12 15 15"/>',
    '<path d="M6 11Q12 5 18 11"/>',
    '<path d="M2 7Q12 -1 22 7"/>',
]

for name, strength in (
    ("none", 1),
    ("weak", 2),
    ("ok", 3),
    ("good", 4),
    ("excellent", 4),
):
    status_icon(
        "network-wireless-signal-" + name,
        "".join(wifi_arcs[:strength]),
        MUTED if strength == 1 else FG,
    )


# Network, audio and general status artwork

status_icons = {
    "network-wireless-offline": (MUTED,
        '<path d="M2 7Q12 -1 22 7M6 11Q12 5 18 11'
        'M9 15Q12 12 15 15M3 3L21 21"/>'),

    "network-wired": (FG,
        '<rect x="7" y="2" width="10" height="8" rx="1"/>'
        '<path d="M12 10V15M4 19V15H20V19"/>'
        '<rect x="1" y="19" width="6" height="3" rx="1"/>'
        '<rect x="17" y="19" width="6" height="3" rx="1"/>'),

    "network-vpn": (GREEN,
        '<rect x="5" y="10" width="14" height="12" rx="2"/>'
        '<path d="M8 10V6A4 4 0 0 1 16 6V10M12 15V18"/>'),

    "bluetooth-active": (CYAN,
        '<path d="M12 2V22L19 16L5 6'
        'M12 2L19 8L5 18"/>'),

    "bluetooth-disabled": (MUTED,
        '<path d="M12 2V22L19 16L5 6'
        'M12 2L19 8L5 18M3 3L21 21"/>'),

    "audio-volume-muted": (MUTED,
        '<path d="M3 9H7L13 4V20L7 15H3Z'
        'M17 9L22 15M22 9L17 15"/>'),

    "audio-input-microphone": (FG,
        '<rect x="9" y="2" width="6" height="13" rx="3"/>'
        '<path d="M5 10V12A7 7 0 0 0 19 12V10'
        'M12 19V22M8 22H16"/>'),

    "microphone-sensitivity-muted": (MUTED,
        '<rect x="9" y="2" width="6" height="13" rx="3"/>'
        '<path d="M5 10V12A7 7 0 0 0 19 12V10'
        'M12 19V22M8 22H16M2 2L22 22"/>'),

    "notification": (FG,
        '<path d="M5 17H19L17 13V8A5 5 0 0 0 7 8V13Z'
        'M10 21H14"/>'),

    "notifications-disabled": (MUTED,
        '<path d="M5 17H19L17 13V8A5 5 0 0 0 7 8V13Z'
        'M10 21H14M2 2L22 22"/>'),

    "dialog-information": (CYAN,
        '<circle cx="12" cy="12" r="10"/>'
        '<path d="M12 11V18"/>'
        '<circle cx="12" cy="6" r="0.7"/>'),

    "dialog-warning": (AMBER,
        '<path d="M12 2L23 21H1Z'
        'M12 8V14"/>'
        '<circle cx="12" cy="17.5" r="0.7"/>'),

    "dialog-error": (RED,
        '<circle cx="12" cy="12" r="10"/>'
        '<path d="M7 7L17 17M17 7L7 17"/>'),

    "dialog-question": (PURPLE,
        '<circle cx="12" cy="12" r="10"/>'
        '<path d="M8 8A4 4 0 1 1 14 12Q12 13 12 16"/>'
        '<circle cx="12" cy="19" r="0.7"/>'),

    "security-medium": (AMBER,
        '<path d="M12 2L21 6V12Q21 18 12 22'
        'Q3 18 3 12V6ZM12 7V13"/>'
        '<circle cx="12" cy="17" r="0.7"/>'),

    "security-low": (RED,
        '<path d="M12 2L21 6V12Q21 18 12 22'
        'Q3 18 3 12V6ZM8 9L16 17M16 9L8 17"/>'),

    "changes-prevent": (FG,
        '<rect x="5" y="10" width="14" height="12" rx="2"/>'
        '<path d="M8 10V6A4 4 0 0 1 16 6V10M12 15V18"/>'),

    "changes-allow": (FG,
        '<rect x="5" y="10" width="14" height="12" rx="2"/>'
        '<path d="M8 10V6A4 4 0 0 1 16 6M12 15V18"/>'),
}

for name, (color, glyph) in status_icons.items():
    status_icon(name, glyph, color)


# Volume levels

speaker = '<path d="M3 9H7L13 4V20L7 15H3Z"/>'

volume_waves = [
    '<path d="M16 9Q20 12 16 15"/>',
    '<path d="M18 5Q25 12 18 19"/>',
]

for name, waves in (
    ("low", 0),
    ("medium", 1),
    ("high", 2),
):
    status_icon(
        "audio-volume-" + name,
        speaker + "".join(volume_waves[:waves]),
    )


# Session and power actions

session_actions = {
    "system-shutdown":
        '<path d="M12 2V12M6 5A9 9 0 1 0 18 5"/>',

    "system-reboot":
        '<path d="M20 10A8 8 0 1 0 19 17M20 4V10H14"/>',

    "system-suspend":
        '<path d="M19 16A9 9 0 0 1 8 3'
        'A9 9 0 1 0 19 16Z"/>',

    "system-log-out":
        '<path d="M11 3H3V21H11M14 7L21 12'
        'L14 17M8 12H21"/>',

    "system-lock-screen":
        '<rect x="5" y="10" width="14" height="12" rx="2"/>'
        '<path d="M8 10V6A4 4 0 0 1 16 6V10M12 15V18"/>',

    "media-eject":
        '<path d="M4 15L12 4L20 15ZM4 20H20"/>',
}

for name, glyph in session_actions.items():
    action_icon(name, glyph)


# Status compatibility aliases

status_aliases = {
    "battery-empty": "battery-level-0",
    "battery-caution": "battery-level-10",
    "battery-low": "battery-level-20",
    "battery-good": "battery-level-60",
    "battery-full": "battery-level-100",
    "battery-full-charged": "battery-level-100",
    "battery-empty-charging": "battery-level-0-charging",
    "battery-low-charging": "battery-level-20-charging",
    "battery-good-charging": "battery-level-60-charging",
    "battery-full-charging": "battery-level-100-charging",
    "network-wireless-connected": "network-wireless-signal-excellent",
    "network-wireless-disabled": "network-wireless-offline",
    "network-wireless-disconnected": "network-wireless-offline",
    "network-offline": "network-wireless-offline",
    "network-wired-disconnected": "network-wireless-offline",
    "bluetooth": "bluetooth-active",
    "audio-volume-off": "audio-volume-muted",
    "microphone-sensitivity-high": "audio-input-microphone",
    "microphone-sensitivity-medium": "audio-input-microphone",
    "microphone-sensitivity-low": "audio-input-microphone",
    "notification-new": "notification",
    "notification-disabled": "notifications-disabled",
}

for name, target in status_aliases.items():
    for suffix in ("", "-symbolic"):
        source = OUTPUT / "status" / f"{target}{suffix}.svg"
        destination = OUTPUT / "status" / f"{name}{suffix}.svg"

        if destination in generated:
            raise RuntimeError(f"Duplicate icon: {name}{suffix}")

        destination.write_text(source.read_text())
        generated.append(destination)


# Backup folder

folder("folder-backups", PURPLE, """
<path d="M13 28A11 11 0 1 1 23 39
         M13 19V28H22
         M24 21V29L30 32"/>
""")


# iPhone connection launcher icons

app_icon("iphone-connect", GREEN, """
<rect x="14" y="14" width="20" height="36" rx="4"/>
<path d="M21 19H27M21 45H27
         M52 27H38M44 21L38 27L44 33"/>
""")

app_icon("iphone-disconnect", RED, """
<rect x="14" y="14" width="20" height="36" rx="4"/>
<path d="M21 19H27M21 45H27
         M38 27H52M46 21L52 27L46 33"/>
""")


print(f"Generated {len(generated)} Noctiluna icons.")

for path in sorted(generated):
    print(path.relative_to(ROOT))
