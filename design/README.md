# Site style options

Open `style-options.html` in a browser to preview every combination (web fonts need a network connection).
To switch, ask Claude for example: "apply preset D from design/README.md" or "keep everything but use the EB Garamond font".

## Currently applied

Colours: Ivory & terracotta. Font: Fraunces + Source Sans — most personality. Pattern: Dot grid. Strength: 8%.

## Colours

| Name | Background | Text | Muted | Rule | Accent |
|---|---|---|---|---|---|
| Current (white) | `#ffffff` | `#606c71` | `#666666` | `#e5e5e5` | `#1f5f8b` |
| Cream & ink blue | `#faf6ed` | `#2b2a27` | `#6b665c` | `#e4dccb` | `#1d4e7a` |
| Ivory & terracotta | `#fbf7f0` | `#33291f` | `#75685a` | `#e8ddcd` | `#a2462a` |
| Linen & deep green | `#f5f2e9` | `#232b25` | `#5f685f` | `#dcd8c8` | `#2f6047` |
| Porcelain & prussian | `#f4f6f5` | `#1f2a33` | `#59666e` | `#d9dfdf` | `#17537a` |
| Parchment & burgundy | `#f7f0e1` | `#2e2523` | `#6e615a` | `#e2d6bd` | `#7d2a3a` |

## Fonts

| Name | Headings | Body | Preview size |
|---|---|---|---|
| Current (theme default) | Open Sans | Open Sans | 17px |
| EB Garamond — classic, bookish | EB Garamond | EB Garamond | 20px |
| Literata — warm, very readable | Literata | Literata | 17px |
| Newsreader — editorial | Newsreader | Newsreader | 19px |
| Fraunces + Source Sans — most personality | Fraunces | Source Sans 3 | 18px |
| Alegreya + Alegreya Sans — calligraphic | Alegreya | Alegreya Sans | 19px |
| STIX Two — mathematical | STIX Two Text | STIX Two Text | 18px |
| Commissioner — sans with flair | Commissioner | Commissioner | 17px |

## Patterns

None, Squared paper, Seyès (school ruling), Dot grid, Triangle lattice, Hexagons, Truchet arcs, Paper grain. Their SVG code is in `style-options.html` (constant `P`; `INK` stands for the text colour).

## Presets

| Preset | Colours | Font | Pattern | Strength |
|---|---|---|---|---|
| Original theme | Current (white) | Current (theme default) | None | 0% |
| A · Notebook | Cream & ink blue | Literata — warm, very readable | Seyès (school ruling) | 7% |
| B · Old book | Parchment & burgundy | EB Garamond — classic, bookish | Paper grain | 12% |
| C · Studio | Ivory & terracotta | Fraunces + Source Sans — most personality | Dot grid | 12% |
| D · Garden | Linen & deep green | Alegreya + Alegreya Sans — calligraphic | Truchet arcs | 6% |
| E · Theorem | Porcelain & prussian | STIX Two — mathematical | Squared paper | 6% |

## Notes for applying a change

- The live style is the `<style>` block in `_layouts/default.html` (CSS variables, `body::before` for the pattern), plus `theme-color` in its `<head>`.
- Fonts are self-hosted in `assets/fonts/` (Fraunces and Source Sans 3 in use; STIX Two Text kept from before). Another font needs its `.woff2` files (latin and latin-ext) and licence added there, rather than a link to Google Fonts.
- Pattern strength is the CSS opacity, except for Paper grain, where the preview uses strength / 25.
