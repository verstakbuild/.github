# verstak brand

The mark is a **v-shaped dovetail tail standing slightly proud of its socket**: the v of verstak, a joint from the
workbench, a gap cut to size, and a tail that slides out again, the way `verstak uninstall` puts everything back.
Tagline: **Slides in. Slides out.** Boards: [`boards/`](boards/) (static HTML and PNG).

## Mark

| File | Use |
|---|---|
| `svg/mark-on-dark.svg` | bone block, marking-yellow tail, on graphite or any dark ground |
| `svg/mark-on-light.svg` | graphite block, ochre tail, on paper or any light ground |
| `svg/mark-mono.svg` | one colour (recolour freely): stamps, print, Android themed icon, tinted contexts |
| `svg/mark-16-on-dark.svg`, `svg/mark-16-on-light.svg` | redrawn on a 16 px grid; use at 16–24 px only |
| `svg/favicon.svg` | 16 px drawing that follows `prefers-color-scheme` |

Rules:
- Two layers, flat colour: no gradients, bevels, shadows or wood texture in the mark. Platforms add their own light.
- Keep the gap between tail and socket open; never fill it or outline the mark.
- Clear space: one tail height on every side. Smallest size 16 px (use the 16 px drawing below 32 px).
- The tail is the only warm colour on a surface. Never recolour the block warm or the tail cool.
- Do not rotate, skew, add a speed line, or put the mark inside another shape except the app-icon tile.

## Wordmark and type

- Wordmark: `verstak`, always lowercase, Archivo 800, width 118 %, tracking −4 %.
- Text: Archivo 400–700. Code, commands, error codes and the Cyrillic `верстак`: IBM Plex Mono 400/500
  (Archivo has no Cyrillic).
- Both are SIL OFL 1.1; the docs site self-hosts them in `docs/site/fonts/` with their licence files.

## Colour

| Token | Hex | Role |
|---|---|---|
| paper | `#F4F0E8` | light ground |
| bone | `#E7E1D4` | block on dark, text on dark |
| graphite | `#24211D` | dark ground, text on light |
| ink | `#0F0E0C` | terminal and code ground |
| marking yellow | `#F2C230` | the tail; "native" work; the accent on dark |
| ochre | `#A57605` | the tail and the accent on light (yellow fails contrast there) |
| ultramarine | `#3346D3` (`#8A97F7` on dark) | links; "worker" work |
| signal red | `#D9402B` (`#E0533F` on dark) | errors, and nothing else |

Engine colours in the CLI and dashboards: native yellow, worker ultramarine, process sage `#8FAF7A`, remote slate
`#7FA3C8`, gradle stone `#A8A196`, error red. Remote is no longer red: red means an error only. Colour always repeats a
word (`native`, `gradle`, `error[VS-…]`); with `NO_COLOR` set the words alone carry the meaning.

## Icons

| File | Use |
|---|---|
| `svg/icon-default.svg`, `icon-dark.svg`, `icon-clear.svg`, `icon-tinted.svg`, `icon-gray.svg` | Apple 1024 px square, unmasked (the system adds the corners); `icon-gray` is the grayscale source for clear and tinted |
| `svg/layer-block.svg`, `svg/layer-tail.svg` | the two layers for Icon Composer, background graphite |
| `svg/android-fg.svg`, `svg/android-mono.svg` | adaptive icon on its 108 dp canvas, mark inside the 66 dp safe zone; themed monochrome |
| `svg/avatar.svg`, `png/avatar-500.png` | GitHub organization avatar (round crop) |
| `svg/pluginIcon.svg`, `svg/pluginIcon_dark.svg` | IDE plugin icon, 40 × 40 |
| `png/app-icon-1024.png`, `apple-touch-icon.png`, `icon-192.png`, `icon-512.png`, `icon-maskable-512.png`, `favicon.ico` | raster exports |

## Boards

| Board | Files |
|---|---|
| Mark and wordmark | `boards/mark-and-wordmark.{html,png}` |
| Icons on every platform | `boards/icons.{html,png}` |
| Colour, type, CLI | `boards/colour-type-cli.{html,png}` |
| GitHub social preview | `boards/social-preview.{html,png}` |

The HTML boards load Archivo and IBM Plex Mono from Google Fonts; open them in a browser.

## Source

`source/mark.py` draws every SVG of the mark from one geometry (block, socket, tail, the 16 px redraw, app-icon tiles,
Android layers, plugin icon, pattern). Run it in an empty folder: `python3 mark.py`. PNG exports come from the SVGs
(`rsvg-convert`, ImageMagick for `favicon.ico`).

## Research

`research.md`: platform icon standards (Apple Liquid Glass, Android adaptive and themed, Windows, favicons, GitHub,
JetBrains), developer-tool identity trends, a competitor and neighbour audit, and the four directions this identity
was chosen from, with sources.

## Pattern

`svg/band.svg` repeats the mark along an edge: a footer, a divider, the edge of a slide. Always a full row.

## Use

The verstak name and mark identify the verstak project. Use them to refer to verstak, unchanged; do not use them for
another product or in a way that suggests endorsement.
