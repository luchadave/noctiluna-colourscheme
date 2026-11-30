# Noctiluna

A dark colour scheme with deep charcoal backgrounds, soft neutral foregrounds, and vibrant pink, purple and cyan accents.

Designed for a consistent appearance across Linux desktops, terminals, editors, browsers and applications.

Noctiluna includes a desktop theme and outline icon collection built around the same colour palette.

## Fedora installation

Noctiluna Desktop is available through Fedora Copr for Fedora 45
and Rawhide.

```bash
sudo dnf copr enable x0darkpadr3/personal-apps
sudo dnf install noctiluna-desktop
```

The metapackage installs both the desktop themes and icon collection.
Individual components can also be installed separately:

| Package | Description |
|---|---|
| `noctiluna-desktop` | Complete desktop collection |
| `noctiluna-theme` | GTK3, GTK4, Qt5ct, Qt6ct, Kvantum and Labwc |
| `noctiluna-icon-theme` | Noctiluna SVG icon collection |

Theme activation remains manual. Installing the RPM packages does not
modify personal desktop settings.

Future updates are delivered through the standard Fedora update process.

[View the Copr repository](https://copr.fedorainfracloud.org/coprs/x0darkpadr3/personal-apps/)

## Desktop preview

![Noctiluna desktop running on Fedora Linux with Labwc](screenshots/desktop-overview.png)

## Colour palette

![Noctiluna extended colour palette](assets/palette.svg)

### Core colours

| Colour | Hex | Purpose |
|---|---|---|
| <span style="color:#0a0a0a">■</span> Nocturne | `#0a0a0a` | Background |
| Obsidian | `#171717` | Surfaces and containers |
| Moonlight | `#f5f5f5` | Foreground and text |
| Orchid | `#f472b6` | Primary accent |
| Plum | `#3b2635` | Selection background |
| White | `#ffffff` | Bright foreground |

The extended palette contains additional pink, rose, purple, cyan, green, lime, yellow, orange and neutral shades.

## Desktop theme

Developed and tested on Fedora Linux with Labwc, Noctiluna brings its colour palette to GTK and Qt applications, window decorations and system icons.

### Components

| Component | Theme directory |
|---|---|
| GTK3 | `desktop/gtk-3.0/` |
| GTK4 | `desktop/gtk-4.0/` |
| Qt5ct | `desktop/qt5ct/` |
| Qt6ct | `desktop/qt6ct/` |
| Kvantum | `desktop/kvantum/Noctiluna/` |
| Labwc / Openbox decorations | `desktop/labwc/openbox-3/` |
| Icon theme | `desktop/icons/` |

### Icon theme

Noctiluna contains 613 SVG files, including original artwork, symbolic variants and compatibility aliases.

| Category | SVG files |
|---|---:|
| Applications | 68 |
| Actions and navigation | 94 |
| Devices and peripherals | 42 |
| File and MIME types | 237 |
| Folders and places | 32 |
| System status | 140 |
| **Total** | **613** |

The collection includes:

- Coloured outline application icons
- Monochrome navigation and toolbar icons
- Personalised folder artwork
- Microsoft Office and LibreOffice document icons
- Source code and configuration file icons
- Multimedia, audiobook and e-book icons
- Storage, peripheral and connectivity icons
- Battery, volume and system status icons

Papirus-Dark and hicolor provide fallback artwork for icons not included in Noctiluna.

### Installation

See the [desktop installation guide](desktop/README.md) for installation and configuration instructions.

### Compatibility

Noctiluna has been tested on Fedora Linux with Labwc, PCManFM-Qt, Fuzzel, GTK3, GTK4, Qt5ct, Qt6ct and Kvantum.

Applications using bundled artwork, custom drawing engines or libadwaita may not fully follow the desktop theme.

Other desktop environments and Linux distributions have not been comprehensively tested.

## Terminal themes

Noctiluna provides a consistent 16-colour ANSI palette across three terminals.

| Terminal | Theme file |
|---|---|
| Ghostty | `terminals/ghostty/noctiluna.conf` |
| LXTerminal | `terminals/lxterminal/noctiluna.conf` |
| XFCE4 Terminal | `terminals/xfce4-terminal/Noctiluna.theme` |

### Ghostty

Use the settings in `terminals/ghostty/noctiluna.conf` in your Ghostty configuration.

### LXTerminal

Merge the colour entries from `terminals/lxterminal/noctiluna.conf` into the `[general]` section of `~/.config/lxterminal/lxterminal.conf`. Preserve your existing font, shortcuts and other preferences.

LXTerminal does not expose all the cursor and selection colour controls available in some other terminals.

### XFCE4 Terminal

Copy `terminals/xfce4-terminal/Noctiluna.theme` into:

`~/.local/share/xfce4/terminal/colorschemes/`

Create the directory if necessary. Open XFCE4 Terminal Preferences, select Colors, and choose Noctiluna from the presets.

## Editors and desktop applications

| Application | Theme file |
|---|---|
| Sublime Text | `editors/sublime-text/Noctiluna.sublime-color-scheme` |
| Qt5ct | `desktop/qt5ct/noctiluna.conf` |
| Qt6ct | `desktop/qt6ct/noctiluna.conf` |
| Ghostwriter | `desktop/ghostwriter/Noctiluna-Ghostwriter.json` |
| Fluux Messenger | `desktop/fluux/Noctiluna.json` |
| Lightning Matrix | `desktop/lightning/Noctiluna.json` |

### Fluux Messenger

In Fluux Messenger, open Settings → Appearance → Import theme and select `desktop/fluux/Noctiluna.json`.

### Lightning Matrix

The theme is provided as `desktop/lightning/Noctiluna.json`.

## Browser themes

| Browser | Theme files |
|---|---|
| Vivaldi | `browsers/vivaldi/` |
| Firefox / LibreWolf | `browsers/firefox/` |

### Vivaldi

Import the packaged `Noctiluna-Vivaldi.zip` through Vivaldi's theme settings.

### Firefox / LibreWolf

The Firefox theme is provided as a WebExtension. It can be loaded temporarily through `about:debugging`. Permanent installation requires a signed extension.

## Project structure

```text
noctiluna-colourscheme/
├── assets/          Palette artwork
├── browsers/        Browser themes
├── desktop/         Desktop and application themes
│   ├── gtk-3.0/
│   ├── gtk-4.0/
│   ├── icons/
│   ├── kvantum/
│   ├── labwc/
│   ├── qt5ct/
│   └── qt6ct/
├── editors/         Editor themes
├── icons/           Additional icon assets
├── palette/         Master colour definitions
├── screenshots/     Theme previews
├── scripts/         Artwork generation
└── terminals/       Terminal themes
```

## Reproducible artwork

The desktop icon collection and Kvantum theme are generated using Python scripts and the Noctiluna colour palette.

```bash
python3 scripts/generate-icons.py
python3 scripts/generate-kvantum.py
```

The Kvantum generator uses the bundled upstream KvFlatRed source in `desktop/kvantum/upstream/KvFlatRed/`. No system installation of Kvantum is required to regenerate the artwork.

## Design philosophy

- Deep, near-black backgrounds
- Soft, readable foreground colours
- Pink and purple as defining accents
- Complementary cyan, green and warm highlights
- Consistent ANSI colours across supported terminals

## Licence

Original Noctiluna artwork and theme files are released under the MIT License. See [LICENSE](LICENSE).

The Noctiluna Kvantum theme is derived from KvFlatRed by Tsu Jan and is licensed separately.

See the accompanying [licence](desktop/kvantum/Noctiluna/COPYING) and [attribution](desktop/kvantum/Noctiluna/ATTRIBUTION.md).

Papirus-Dark and other fallback icon themes remain separate projects under their respective licences.
