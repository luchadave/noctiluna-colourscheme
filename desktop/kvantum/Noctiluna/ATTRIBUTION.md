# Noctiluna — Kvantum

Derived from KvFlatRed by Tsu Jan.

Upstream project:
https://github.com/tsujan/Kvantum

Adapted to the Noctiluna colour palette by luchadave.

The Fedora source package identifies these assets as
GPL-3.0-or-later. See COPYING.

The original KvFlatRed widget geometry is retained.
Colour and configuration changes are generated using
scripts/generate-kvantum.py.

## Source version

Kvantum 1.1.6
Fedora package: kvantum-data-1.1.6-2.fc45

Upstream source:
https://github.com/tsujan/Kvantum

## Modifications

Modified on 30 November 2026.

- Noctiluna colour palette
- Widget background and selection colours
- Progress bars and slider accents
- Selected tab styling
- Solid palette-based tooltips
- Disabled popup blurring and window translucency
- Adjusted text colours and shadow depth

The modified Kvantum theme files are distributed under
GPL-3.0-or-later.

## Reproducible source

The original KvFlatRed SVG and configuration files are
included unmodified in:

desktop/kvantum/upstream/KvFlatRed/

These files are distributed with the GPL licence text.

The Noctiluna theme can be regenerated using:

    python3 scripts/generate-kvantum.py

The generator uses the bundled upstream files and the
canonical Noctiluna colour palette.

Byte-for-byte reproducibility was verified on 30 November 2026.
