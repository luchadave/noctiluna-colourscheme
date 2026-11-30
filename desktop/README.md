# Noctiluna Desktop

A dark desktop theme and outline icon collection built around the Noctiluna colour palette.

Developed and tested on Fedora Linux with Labwc.

## Components

- GTK3 and GTK4 widget themes
- Qt5ct and Qt6ct colour palettes
- Kvantum widget theme
- Labwc / Openbox window decorations
- 613 SVG icons, including symbolic variants and compatibility aliases

Each component can be installed independently.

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

## Screenshots

### Desktop overview

![Noctiluna desktop](../screenshots/desktop-overview.png)

### Personalised folder icons

![Noctiluna folder icons in PCManFM-Qt](../screenshots/folder-icons.png)

### Application launcher

![Noctiluna application icons in Fuzzel](../screenshots/fuzzel.png)

### Application icons

![Noctiluna application icon collection](../screenshots/application-icons.png)

### File type icons

![Noctiluna MIME type icon collection](../screenshots/mime-icons.png)

### GTK theme

![Noctiluna GTK application styling](../screenshots/gtk-theme.png)

## Requirements

Depending on the components you intend to use:

- GTK3 and/or GTK4
- Qt5ct and/or Qt6ct
- Kvantum with the appropriate Qt version support
- Papirus-Dark icon theme
- hicolor icon theme

Papirus-Dark provides fallback artwork for icons not included in Noctiluna.

## Manual installation

Run the following commands from the root of the repository.

Back up existing themes and desktop configuration before installing.

### GTK3, GTK4 and Labwc

```bash
mkdir -p ~/.local/share/themes/Noctiluna/{gtk-3.0,gtk-4.0,openbox-3}

for version in gtk-3.0 gtk-4.0; do
    install -m 644 "desktop/$version/gtk.css" \
        "$HOME/.local/share/themes/Noctiluna/$version/gtk.css"

    install -m 644 "desktop/$version/gtk.css" \
        "$HOME/.local/share/themes/Noctiluna/$version/gtk-dark.css"
done

install -m 644 desktop/labwc/openbox-3/themerc \
    ~/.local/share/themes/Noctiluna/openbox-3/themerc
```

### Icon theme

```bash
mkdir -p ~/.local/share/icons/Noctiluna

cp -a desktop/icons/. ~/.local/share/icons/Noctiluna/

gtk-update-icon-cache -f -t ~/.local/share/icons/Noctiluna
```

### Kvantum

```bash
mkdir -p ~/.config/Kvantum/Noctiluna

cp -a desktop/kvantum/Noctiluna/. \
    ~/.config/Kvantum/Noctiluna/
```

Open Kvantum Manager and select Noctiluna.

### Qt5ct and Qt6ct

```bash
mkdir -p ~/.config/qt5ct/colors ~/.config/qt6ct/colors

install -m 644 desktop/qt5ct/noctiluna.conf \
    ~/.config/qt5ct/colors/noctiluna.conf

install -m 644 desktop/qt6ct/noctiluna.conf \
    ~/.config/qt6ct/colors/noctiluna.conf
```

## Activation

Installing the theme files does not automatically change your desktop preferences.

### GTK

Merge the following entries into the existing Settings section of:

- ~/.config/gtk-3.0/settings.ini
- ~/.config/gtk-4.0/settings.ini

```ini
[Settings]
gtk-theme-name=Noctiluna
gtk-icon-theme-name=Noctiluna
gtk-application-prefer-dark-theme=1
```

Preserve existing font and other application preferences.

On desktops where GSettings controls GTK theme selection:

```bash
gsettings set org.gnome.desktop.interface gtk-theme 'Noctiluna'
gsettings set org.gnome.desktop.interface icon-theme 'Noctiluna'
```

Restart GTK applications to apply the changes.

### Qt

Open Qt5ct or Qt6ct as appropriate.

- Select Kvantum as the widget style.
- Enable the custom colour palette and select Noctiluna.
- Select Noctiluna as the icon theme.
- Preserve your preferred fonts and other settings.

Qt5ct and Qt6ct require the appropriate platform theme integration.

Existing desktop environments may provide their own Qt integration. Avoid overriding it unnecessarily.

### Labwc

Merge the following theme preferences into the existing theme section of ~/.config/labwc/rc.xml.

```xml
<theme>
    <name>Noctiluna</name>
    <icon>Noctiluna</icon>
</theme>
```

Preserve other existing theme settings.

Reload Labwc:

```bash
labwc --reconfigure
```

### Fuzzel

Set the following in the existing main section of ~/.config/fuzzel/fuzzel.ini:

```ini
icon-theme=Noctiluna
```

### LXQt

Set the following in the existing appropriate section of ~/.config/lxqt/lxqt.conf:

```ini
icon_theme=Noctiluna
```

### Personalised folders

Noctiluna includes specialised artwork for personal directories.

File managers supporting .directory metadata can use named theme icons.

For example, a Projects directory can contain a .directory file with:

```ini
[Desktop Entry]
Icon=folder-projects
```

Available specialised icons include:

| Directory | Icon name |
|---|---|
| Applications | folder-applications |
| Audiobooks | folder-audiobooks |
| Backups | folder-backups |
| Documents | folder-documents |
| Downloads | folder-download |
| Music | folder-music |
| Pictures | folder-pictures |
| Projects | folder-projects |
| Videos | folder-videos |
| iPhone | folder-phone |
| RPM build directory | folder-packages |

Preserve any existing .directory metadata.

## Compatibility and limitations

Noctiluna has been developed and tested on Fedora Linux with Labwc.

- GTK3 and GTK4 applications generally honour the installed widget themes.
- Libadwaita applications may not follow custom GTK styling.
- Applications with bundled artwork may retain their own icons.
- GTK symbolic icon recolouring can vary between applications.
- File type icons depend on the system MIME database.
- Audiobooks using generic audio formats may display ordinary audio icons.
- Waybar and other panels may use font glyphs rather than theme icons.
- Automatic Qt5 and Qt6 integration depends on the desktop environment.
- Other Linux distributions and desktop environments have not been comprehensively tested.

## Rebuilding the artwork

The generated artwork is included in the repository.

To regenerate the icon collection:

```bash
python3 scripts/generate-icons.py
```

To regenerate the Kvantum theme:

```bash
python3 scripts/generate-kvantum.py
```

The Kvantum generator uses the bundled upstream KvFlatRed source in `desktop/kvantum/upstream/KvFlatRed/`. No system installation of Kvantum is required to regenerate the artwork.

Both generators use the Noctiluna colour definitions in palette/noctiluna.json.

## Uninstallation

Select another widget and icon theme before removing Noctiluna.

For a manual user-level installation, the installed files are located in:

- ~/.local/share/themes/Noctiluna/
- ~/.local/share/icons/Noctiluna/
- ~/.config/Kvantum/Noctiluna/
- ~/.config/qt5ct/colors/noctiluna.conf
- ~/.config/qt6ct/colors/noctiluna.conf

Restore your previous desktop preferences from your configuration backup.

Remove only the Noctiluna files you installed. Do not remove entire GTK, Qt or desktop configuration directories.

## Licence and attribution

Original Noctiluna artwork and theme files are released under the [MIT License](../LICENSE).

The Kvantum theme is derived from KvFlatRed by Tsu Jan and is licensed separately.

See the accompanying [licence](kvantum/Noctiluna/COPYING) and [attribution](kvantum/Noctiluna/ATTRIBUTION.md).

Papirus-Dark and hicolor are separate projects under their respective licences.
