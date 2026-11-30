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


print(f"Generated {len(generated)} Noctiluna icons.")

for path in sorted(generated):
    print(path.relative_to(ROOT))
