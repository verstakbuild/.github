# verstak: identity and app-icon research (December 2026)

Scope: platform icon standards, developer-tool identity trends 2024–2026, a competitor/neighbour audit, Behance/Dribbble
concept directions, and four recommended directions for verstak plus a critique of the current dovetail draft.

Method: web search and direct fetches of official docs and brand pages, done 2026-12-14. Searches used only generic terms
and competitor names. Behance and Dribbble pages were mostly read through search-result snippets, so shot-level claims
are thinner than doc-level claims. Every claim has a source in the list at the end. A claim marked **(obs.)** is my own
reading of a public asset or site, not a quote from a document. A claim marked **(unverified)** could not be confirmed
against a primary source.

Constraints taken from the project brief (`brief.md` in this folder):
- No Gradle logo, elephant or Gradle colour scheme, and no Android green or robot.
- Calm, evidence-first tone: no "10x" hype.
- A lowercase wordmark plus a compact mark that works at 16px and in one colour.
- No web fonts from a CDN. Self-hosting fonts under the open-font licence (OFL) is fine.
- The brand accent doubles as the "native" engine colour.

---

## 1. Platform icon standards

### 1.1 Apple: iOS/iPadOS/macOS 26, Liquid Glass, Icon Composer

**Canvas.** iOS, iPadOS and macOS icons are designed on a square **1024×1024 px** layout. The system applies the
rounded-rectangle mask, so you supply square, unmasked layers. watchOS uses 1088×1088 with a circular mask, and tvOS uses
800×480. Supported colour spaces are sRGB, Gray Gamma 2.2 and Display P3. [HIG app icons]

**Layers.**
- An icon is a background layer plus one or more foreground layers. The system adds Liquid Glass: specular highlights,
  refraction and translucency. [HIG app icons]
- Prefer vector (SVG/PDF) layers, and outline any text.
- Use crisp edges: no feathered or soft foreground edges.
- Varying the opacity of foreground layers adds depth.
- Background: Icon Composer offers solid colours and gradients, so you rarely need to import a background. If you do, it
  must be full-bleed and opaque. [HIG app icons]
- **Groups** share Liquid Glass settings: specular, refraction, translucency. [HIG app icons],
  [Xcode: Icon Composer], [WWDC26 Q&A 8012]

**Appearances.** There are six: default, dark, clear light, clear dark, tinted light and tinted dark. The system generates
any variant you don't provide. Keep the core features the same across appearances. Use the light icon as the basis for
the dark one. [HIG app icons], [WWDC25-361]
- Dark tint colours the foreground; light tint colours the glass itself. [WWDC25-220]
- The 2026 Q&A recommends a **single grayscale annotation** to drive both clear modes and all tinted modes. It also says
  clear-mode glass is fixed and does not follow the system transparency slider. [WWDC26 Q&A 8012]

**Design rules that matter for a logo-derived icon.** [HIG app icons]
- Simple, few shapes. Prefer **filled, overlapping shapes** over outlines.
- No text unless it is essential to the brand; a single-letter mnemonic is fine.
- Prefer illustration to photos.
- Avoid **extremely thin lines and sharp corners**, which break down at small sizes.
- **Let the system handle blur, specular, drop shadows between layers, bevels and glows.** Custom baked-in effects are
  static and fight the dynamic system effects.
- A flat bitmap still works: the system tries to segment it into two layers. It applies glass only to "large, simple
  shapes", not to text or thin lines.

**Shape.** macOS 26 ("Tahoe") forces every third-party icon into the squircle. Icons with any other outline land on a
grey backplate. [9to5Mac squircle], [Rogue Amoeba "Free the icons"]
- Reviewers found clear and tinted icons hard to tell apart. [Rogue Amoeba "Free the icons"]
- Silhouette therefore can't carry identity on macOS: the **inner figure and its colour** have to. [Daring Fireball]

### 1.2 Android: adaptive and themed icons, Material 3 Expressive

**Adaptive icon.** [Android adaptive icons]
- Every layer is **108×108 dp**. The OEM mask can clip anything outside the central **66×66 dp safe zone**.
- Declare the foreground, background and `<monochrome>` layers in `mipmap-anydpi-v26/ic_launcher.xml`.

**Themed (monochrome) layer.** Supported since Android 13 (API 33). [Android adaptive icons]
- It can reuse the foreground drawable or be its own drawable.
- **From Android 16 QPR2 the system auto-themes apps that ship no monochrome layer.** Ship your own, or the system
  decides what your mark looks like. [Android adaptive icons], [9to5Google QPR2 themed], [9to5Google auto-themed]

**Material 3 Expressive.** Shipped on Pixels with Android 16 QPR1 in September 2025. It adds a library of 35 shapes and
more emphatic, rounder shape language. Icon customisation was renamed "Default / Minimal / Create" in the QPR2 betas.
[Android Authority M3E], [9to5Google M3E]. A mark that survives any of the 35 shapes as a mask should be compact and
centred.

**Android Studio's own icon** (2023 redesign) is a useful reference. [Android Studio logo blog]
- The blueprint detail was removed because it failed at small sizes.
- The compass "A" was strengthened.
- Canary and Stable are told apart by outline vs solid, not colour alone.
- It uses a squircle on macOS and a 13-point "bottle cap" shape elsewhere.

### 1.3 Windows 11

[MS app icon design], [MS app icon construction], [Fluent 2 iconography]
- One simple, single-element metaphor and **no typography**.
- Align shapes to the icon grid; e.g. a 2px corner radius at 48×48.
- Minimum asset set: **16, 24, 32, 48 and 256 px**. Windows scales down from the next size up and never scales up.
- In Windows 11, the title bar and tray use 16px and the taskbar and Start use 24px at 100% scale.
- High-contrast assets are no longer required. If you ship them, avoid gradients.
- Fluent simplifies detail below 48px and recommends hand-hinted sizes over scaling.

### 1.4 Favicon, SVG and PWA

**SVG favicon with dark mode.** Put a `<style>@media (prefers-color-scheme: dark){…}</style>` block inside the SVG.
[web.dev adaptive favicon]
- Link order: `.ico` first as the fallback, then the SVG.
- The media query is only a hint, so the icon must read on near-white and near-black tabs whichever variant is shown.
- Safari may ignore the query. [WebKit bug 309949]

**apple-touch-icon.** One 180×180 PNG is enough; it can't be an SVG. Safari adds a white backing if contrast is low.
[Dev.to favicon guide], [CSS-Tricks favicon]

**Maskable PWA icons.** Keep critical content inside a centred circle with a **radius of 40% of the icon width** (about
80% diameter); the outer 10% may be cropped. Declare `"purpose": "maskable"`, or `"any maskable"`. Test with Chrome
DevTools' "minimum safe area" view or maskable.app. [web.dev maskable], [W3C thread]

### 1.5 GitHub

- **Social preview:** PNG, JPG or GIF under 1 MB. Minimum 640×320; **1280×640** recommended; transparent PNG allowed.
  [GitHub social preview docs]
- **Org avatar:** GitHub publishes no pixel spec (unverified). In practice, upload a square image of at least 500×500 and
  design for a circular crop, since GitHub shows avatars as rounded squares and circles. Treat it like a maskable icon:
  content within about 80% of the diameter.

### 1.6 JetBrains Marketplace / Android Studio plugin

[JetBrains plugin logo]
- **SVG only**, ideally under 2–3 kB. No embedded bitmaps.
- Design at **40×40**. It shows at 40 in the plugin list and 80 on the details page and Marketplace.
- Keep ≥2px transparent padding, so the artwork fits 36×36. Reference shapes: 32×32 square, 36px circle, 36×26 or 26×36
  rectangle.
- `META-INF/pluginIcon.svg` is the default. Add `pluginIcon_dark.svg` if the mark doesn't read on dark themes.
- Colours: your own brand colours, or the IntelliJ "Action Colors" palette.

---

## 2. Developer-tool identity trends, 2024–2026

| Trend | What's happening | Concrete examples | Relevance to verstak |
|---|---|---|---|
| **Flat geometric marks vs. 3D/glass** | OS vendors now *add* the 3D (Liquid Glass, M3E shape masks). Brand files are going flat and layer-ready, and baked-in 3D became a liability: system effects can't act on it, and it fails in mono and tinted modes. 2026 trend reports still show volumetric "Roll Over" forms, but as flat construction with shading done by the system. | Apple HIG asks for no baked bevels or shadows [HIG]. Deno 2.0 dropped the detailed "dino in the rain" for a flat white head on black because the old one "did not scale well and was too restless" [heise Deno 2]. Kotlin went to a gradient flag in 2021, and users complained it fails in black and white [Kotlin blog 2021], [Kotlin forum]. LogoLounge 2026: "Roll Over", "Colorforms" [LogoLounge 2026] | Draw flat. Let Icon Composer and M3E add the depth |
| **Monogram / letterform marks** | Tool families built from custom letterforms, so each product's icon comes from the same alphabet | **Astral**: custom letterforms; uv/ruff/ty badges are built from them; never smaller than 25px [Astral brandpad]. **Nx**: an N+x ligature that is never split [Nx brand]. Kotlin "K" [Kotlin assets]. Android Studio's "A" compass [AS blog] | A letterform suits a tool with many sub-surfaces (CLI, dashboard, cache console, MCP) |
| **Motion logos** | Shift from one "logo reveal" to **motion identity systems**: a family of short, muted, reduced-motion-safe loops. LogoLounge 2026's headline theme is motion and process ("Phasers", "Slant Break", "Faders") | [LogoLounge 2026], [The Dieline on LogoLounge], [Renderforest 2026 animation trends]. Raycast's motion work centres on kinetic UI, not the logo [Contra Raycast motion] | A build tool *has* a native motion: progress, tasks lighting up. Motion should come from product states, not decoration |
| **Variable and custom typefaces** | Brand-owned or open families with mono companions: Geist + Geist Mono (OFL, 9 weights; Serif and Pixel added later), JetBrains Sans and Mono, Martian Grotesk + Mono (weight and width axes), GitHub's Mona/Hubot Sans | [Geist repo], [Vercel font], [Martian Mono specimen], [Kotlin blog 2021: JetBrains Sans] | Pair a display grotesk with a mono that has Cyrillic for the "верстак" origin story. Self-host, since the brief forbids a CDN |
| **Terminal-native identity** | The brand shows up in the CLI: status glyphs, ANSI-safe colour, ASCII marks. Now so common it reads as wallpaper: "dark background, violet or green gradient, blinking cursor". The critique says to derive the mark from the product's core mechanism instead | [HackerNoon 2026: dev tools need one bold idea], [logotyp.us SaaS trends], [Warp: World of Warp] | Make the mark *printable in a terminal* (Unicode blocks), but don't use cursor or prompt clichés |
| **Dark-first palettes** | Dark mode is the default canvas: Cursor's warm off-white on near-black, Raycast's dark-only logo rules. The risk is sameness, especially violet and green gradients | [HackerNoon 2026], [Raycast press kit], [Wix logo trends on dark-mode pop] | Pick a warm-neutral dark (graphite or oiled steel), not blue-black, and one non-violet accent |
| **Legibility at 16px** | A **responsive logo system** (full, primary, compact, icon, favicon). Drop gradients, thin outlines and shadows at small sizes. Hand-tune 16 and 24 rather than scaling | [Relevant Audience responsive logo], [Viget responsive logos], [Dev.to: what works at 16×16], [Fluent: hand-hinted sizes], [Develocity brand: icon best at ≥32px, simplified for favicons] | Design the **16px version first** and treat 1024 as an enlargement |

Wider 2026 context: reports push warmth, story, a hand-made or "human" signal and adaptability, away from 2010s
minimalism. [Creative Bloq 2026], [Kittl 2026], [Vistaprint/99designs 2026], [Inkbot 2026].
Neo-grotesk fatigue (Inter, SF, Roboto everywhere) is named as an identity problem, though infrastructure tools still
benefit from neutral faces. [Font Alternatives: neo-grotesk fatigue].

---

## 3. Competitor and neighbour audit

Visual descriptions are **(obs.)** unless a brand page is cited.

| Tool | Mark form | Colours | Type | Memorable because | Weaknesses |
|---|---|---|---|---|---|
| **Gradle** (now "Gradle by Develocity") | The **"Gradlephant"** elephant, a flat silhouette that replaced the old gear in 2019 | Dark petrol teal plus white (obs.) | Grotesk wordmark (obs.) | A mascot with 7 years of equity. The company renamed itself **Develocity** on 2026-06-30, and the tool kept the elephant | Mascot territory. Cool teal on dark is generic. Brief forbids any echo. [Gradle newsletter 2026-07], [Gradle discuss 2019], [Develocity brand] |
| **Develocity** | New corporate mark plus a "streamlined silhouette" icon, best at ≥32px | Not published in fetchable text | Not stated | Coexists with the elephant rather than replacing it | Enterprise and abstract. Freshly rebranded, so they are a moving target. [Develocity brand] |
| **Bazel** | Green "b" basil leaf until 2017, then **isometric green building blocks** | Green | Sans (obs.) | Blocks mean build | Owns "blocks/cubes" and green, the most crowded build metaphor. [Wikipedia Bazel] |
| **Buck2** | Swirling horn/flame form, gradient fill | Rust-red **#AF4F39** to orange **#F69635** | Docusaurus default (obs.) | Warm gradient; sits near Rust | Unreadable at small sizes; the gradient fails in mono. [buck2.build logo.svg] |
| **Pants** | Angular, slanted strokes | Single flat light blue **#55ACEE** | Docusaurus default (obs.) | Flat, one colour | Reads like a generic social-app blue; weak concept. [pantsbuild logo.svg] |
| **Mill** | Small white nav mark; the identity is the claim "Fastest builds on the JVM" | White on dark nav | Antora docs default (obs.) | Speed claim, not a mark | No visual identity to speak of. [mill-build.org] |
| **Amper** (JetBrains) | amper.org now redirects to **kotlin-toolchain.org** (obs. 2026-12-14). JetBrains gradient-tile family style (obs.) | JetBrains gradients | JetBrains Sans | Rides the Kotlin/JetBrains system | No standalone mark; in flux. Closest neighbour in *purpose* |
| **Nx** | **N+x ligature**, never split; Nx Cloud is a colour tile | Ink on light, white on dark | Not stated | Pure letterform; scales well | Cold, interchangeable with many "N" marks. [Nx brand] |
| **Turborepo** | Gradient ring (obs.) | Pink-red **#FF1E56** into blue gradient | Geist (Vercel family) (obs.) | Dynamic ring means speed/loop | Gradient-dependent; mono version is just a circle. [dashboardicons Turborepo] |
| **Bun** | A **bun character** with face | Cream **#FBF0DF**, pink **#F472B6**, ink **#14151A**, blush **#FEBBD0** | Not stated | Cute, food, warm cream, totally unlike other dev tools | Mascot; the joke wears thin. Warm cream plus ink is close to a "workbench" warm palette, so avoid cream-plus-pink. [Bun press kit] |
| **Deno** | "DeeDee" dino head: flat white on black since Deno 2 | Black and white | Not stated | Rebranded *toward* flat for scalability | Mascot. [Deno brand], [heise Deno 2] |
| **Astral** (uv, ruff, ty) | **Custom letterform system**; each tool badge built from the alphabet | Radiate **#D7FF64** acid lime, Galaxy **#261230**, Space **#30173D**, Nebula **#CDCBFB**, Flare **#6340AC**, and others | Alliance Platt, Alliance Text, **Rooftop Mono** | The benchmark Rust-dev-tool identity of 2024–26: one alphabet, many tools, unmistakable lime on aubergine | Owns acid lime plus purple; the style is now widely copied. [Astral brandpad] |
| **Rust** | Gear ring with "R" | Black in official use; community orange (obs.) | — | Universal recognition | **Trademark: combining Rust marks into another mark needs written permission**, so no gears with R and no crab. [Rust Foundation logo policy] |
| **Kotlin** | Gradient "K" flag; **Kodee** mascot | Purple-magenta-orange gradient | **JetBrains Sans** with an alternate "i" | Volume through gradient | Gradient complaints; strict no-recolour rules. Purple-orange is taken. [Kotlin blog 2021], [Kotlin brand assets] |
| **Android Studio** | Compass "A" on squircle or 13-point bottle cap | Android green plus blue, navy and orange | Google Sans (obs.) | Tool metaphor (drafting compass) and a Canary/Stable system | Owns "drafting instrument as tool" and the green family. Brief forbids Android green. [Android Studio logo blog] |
| **sccache** | No distinct mark found (README-only Mozilla project) (unverified) | — | — | — | Empty slot: the closest functional neighbour (Rust compile cache) has no visual presence |
| **Earthly** | Earth/planet-style mark (unverified) | — | — | — | **Cloud shut down 2025-07-16; the OSS repo is unmaintained.** Territory vacated. [Earthly shutdown blog], [Computingforgeeks migration] |
| **Dagger** | Brand page forbids edits and recolouring; details are only in a downloadable kit (unverified) | — | — | Container/pipeline identity | Not verifiable here. [Dagger brand] |

Adjacent tools that set the bar for dev-tool icons:
- **Ghostty:** a winking ghost by Michael Flarup, redrawn per platform and Tahoe-aligned in 1.2. [AlternativeTo Ghostty 1.2]
- **Zed:** brand blue **#084CCF**, with a separate icon for each channel. [Zed brand]
- **Warp:** user-switchable dock icons. [Warp app icons]

### 3.1 Territory map

Two axes: **figurative to abstract** (horizontal) and **cool/synthetic to warm/material** (vertical).

```
                         WARM / MATERIAL (wood, cream, brass, paper)
                                       │
        Bun (bun, cream+pink)          │
                                       │        ◄── WHITESPACE A: craft tools drawn as
        Kodee (mascot)                 │            engineered pictograms; warm neutrals,
                                       │            one honest accent (no competitor
   FIGURATIVE ─────────────────────────┼──────────── uses tools or joinery) ──────── ABSTRACT
   (mascots, objects)                  │
        Gradle elephant (teal)         │     Buck2 (flame gradient)    Kotlin K (gradient)
        Deno dino (b/w)                │     Turborepo ring (gradient) Nx (N+x, ink)
        Ghostty ghost                  │     Bazel blocks (green)      Astral letters (lime/purple)
        Android Studio compass         │     Pants (flat blue)         Zed (blue)
                                       │
                         COOL / SYNTHETIC (gradients, neon, blue, green, violet)
```

**Crowded:**
1. Mascots: elephant, dinosaur, bun, ghost, Kodee.
2. Blocks and cubes: Bazel and countless Dribbble isometric shots.
3. Gradients: Kotlin, Turborepo, Buck2.
4. Violet or green "dev" palettes (the HackerNoon critique).
5. Lime plus purple (Astral).
6. Orange and rust-red: Rust community, Buck2.
7. Green: Android, Bazel.
8. Teal: Gradle.

**Open whitespace:**
- **A. Tool and joinery pictograms.** No build tool uses hand-tool or joinery imagery, though Android Studio's compass
  shows "a tool as the product's symbol" works. The metaphor is real here: verstak literally means *workbench*.
- **B. Warm neutrals as the base.** Graphite, oiled steel and birch/maple paper, not blue-black, with **one accent from an
  uncrowded hue**. Candidates: a deep ultramarine distinct from Zed's #084CCF, brass/ochre (avoiding Buck2's orange), or
  a warm signal red-vermilion away from Rust's orange.
- **C. A precision and measurement language** (marking gauge, square, kerf). It expresses "byte-equal, verified" better
  than speed lines, and suits the brief's "no hype" tone.
- **D. Cyrillic provenance.** Nobody in the set uses it. Used lightly, it gives a story hook: "верстак" set in the same
  type.
- **E. A terminal-printable mark.** A mark built on a grid that renders with Unicode block or braille glyphs in the CLI
  footer.

---

## 4. Behance and Dribbble concept directions

Behance and Dribbble pages mostly could not be fetched. The examples come from search snippets and mirrors (Contra,
100archive, agency pages).

| # | Direction | Metaphor | Examples | Risks: cliché / competitor overlap / 16px |
|---|---|---|---|---|
| 1 | **Dovetail in a letter** | Perfect fit; craft; parts that lock | Brothwell "B" with a dovetail in negative space [Dribbble 21990831]; Garbett "Make" M monogram as a dovetail [Garbett]; Tetiwat interlocking parts (2025) [Contra Tetiwat] | Cliché: high in *furniture* branding, nil in dev tools. Overlap: none. 16px: a flat frontal dovetail is fine; an oblique 3D joint is not |
| 2 | **Workbench or sawhorse silhouette** | The place where work happens | Furniture-workshop logo [Dribbble 12996987]; Wood Workshop logo [Dribbble 6540975]; "no tools, just table-making in an A" [Contra furniture maker] | Cliché: reads as a furniture store or maker space. Overlap: none. 16px: a table silhouette collapses into "Π" or "T", which is generic but legible |
| 3 | **Bench-dog grid / perforated worktop** | A holding grid: tasks pinned in place; a build graph | Isometric and grid collections [Dribbble samcarden isometric]; LogoLounge "Open Axis" and "Colorforms" [LogoLounge 2026] | Cliché: dot grids are common in tech. Overlap: slight with Bazel "blocks" if cubes appear. 16px: excellent if limited to 3×3 or 2×2 |
| 4 | **Vise or clamp jaws** | Holding steady, control, "works alongside" | Anvil/clamp tool marks [Dribbble anvilfoundry]; tool icon sets [Dribbble woodworking icon set 4172567] | Cliché: jaws look like `[ ]` code brackets, a dev-tool cliché. 16px: good, since it is two bars |
| 5 | **Anvil or forge** | Heavy-duty making, Rust-adjacent "forge" | "A Brand New Anvil" tech mark [Dribbble anvilfoundry]; anvil galleries [99designs anvil] | Cliché: high (forge, smith, metal). Overlap: Rust ecosystem "forge" naming and the Rust/metal association. Mood is heavy, not fast |
| 6 | **Isometric blocks / cubes** | Build, modules, artifacts | "Code Box", "B + Box" [Dribbble samcarden isometric]; "Interlocking 3D blocks" [Dribbble Larkef] | Cliché: very high. **Overlap: Bazel**. 16px: isometric faces muddy below 24px |
| 7 | **Letter V monogram with motion** | Velocity, the initial | Modern Letter V [Dribbble 23125017]; Vevant V-arrow, Endless Motion V (snippets) [Dribbble V search]; Vireon [Contra futuristic V] | Cliché: high. **Overlap: Vercel (triangle), Vue (V), Vite (V-shaped lightning)**. 16px: fine, but undifferentiated |
| 8 | **Speed lines / motion trails** | Fast | Bolt Go [Dribbble Bolt Go]; speed-line guidance [Dribbble fast-logo services] | Cliché: 2000s "racing". 16px: thin parallel lines vanish, a known failure. Tone: conflicts with "no hype" |
| 9 | **Hand plane and shaving** | Removing waste, refinement | Mostly stock marks [design.com hand plane]; Icons8 woodwork sets | Cliché: rustic or artisanal. 16px: the curl detail is lost. Overlap: none |
| 10 | **Try square / precision angle** | Accuracy, "true", verified | Stock "precision carpentry" marks [BrandCrowd measurement tools]; square tool reference [Wikipedia Square (tool)] | Cliché: a plain L reads as a crop icon. 16px: excellent. Overlap: none, but generic |
| 11 | **Mortise and tenon / interlocking** | Two systems joined (verstak + Gradle) | Nash Woodworks joinery monogram [Contra Nash]; Larkef interlocking blocks [Dribbble Larkef] | Cliché: puzzle and "integration" marks. 16px: tenon reads as a plus or T |
| 12 | **Kerf / single cut** | One clean, precise cut; the work of a blade | LogoLounge "Slash Bar" and "Slant Break" [LogoLounge 2026]; Jigsaw Joinery custom type [Behance Jigsaw] | Cliché: trend-chasing slash marks. 16px: strong (one diagonal). Overlap: watch for "/" marks |

---

## 5. Recommendations

### Shared rules for all four directions

- Design the **16px and 24px versions first**. Treat the 1024 Liquid Glass icon as an enlargement of the same figure.
- Flat vector layers only. Depth comes from Icon Composer groups and the M3E masks, not baked shading.
- Accent hue: avoid teal (Gradle), green (Android/Bazel), lime + purple (Astral), orange gradients (Buck2/Kotlin/Rust).
  The accent doubles as the "native" engine colour in the dashboard, so it needs a light and a dark value that pass 3:1
  against both backgrounds.
- Self-host OFL fonts. Check Cyrillic coverage on each specimen page before committing: JetBrains Mono, IBM Plex, Onest
  and Unbounded have it; for the others, check the specimen.

### Direction 1: "Tail & Pin" (evolve the dovetail, flat and frontal)

- **Core metaphor.** The workbench fits *onto* what you have. The dovetail is shown as a **dovetail slide** (machine-tool
  ways, steel on steel, precise linear motion) rather than a glued joint. That supports "slides in, slides out, removable"
  instead of "locked in forever".
- **Mark construction.**
  - A square split horizontally into two plates.
  - The upper plate carries a single trapezoidal **tail** with a 1:6 flank slope (about 9.5°); the lower plate carries
    the matching socket.
  - A gap of 1/24 of the square stays open: the "seam", which carries the brand.
  - Purely frontal. The two plates are the two layers.
  - Corners rounded at 1/16 so the HIG's sharp-corner warning doesn't bite.
- **Palette.**

  | Role | Hex |
  |---|---|
  | Graphite (dark background) | `#17191E` |
  | Steel (lower plate) | `#9AA3AE` |
  | Maple (tail plate / native accent) | `#E2B04A` (dark-UI accent `#F0C463`, light-UI accent text `#8A6410`) |
  | Paper (light background) | `#F5F1E8` |

  Maple is yellow-ochre, deliberately away from Buck2's #F69635 and Rust orange.
- **Type.** **Hanken Grotesk** (OFL; verify its Cyrillic) for the wordmark, lowercase, medium, tight tracking; fall back
  to **IBM Plex Sans** for Cyrillic. **JetBrains Mono** (OFL, Cyrillic) for CLI and code.
- **Adaptation.**

  | Surface | Treatment |
  |---|---|
  | Liquid Glass | Background is a graphite solid or a subtle graphite gradient. Group 1 = steel plate (glass, low translucency). Group 2 = maple tail (opaque, higher specular). The seam stays open and lets the glass refraction show. |
  | Clear/tinted | One grayscale annotation: tail lighter than socket. |
  | Android | Foreground = both plates inside a 66dp circle. Monochrome = tail solid, socket as an outline stroke of at least 2dp. |
  | 16px | Drop the seam and use a 6×6 tail notch in a 14×14 block, with one colour per plate. |
  | Dark/light | Swap graphite and paper; maple stays. |
  | Favicon | SVG with `prefers-color-scheme` swapping the plate colours. |

- **Why it stands apart.** No build tool uses joinery. It keeps the draft's equity: the dovetail, the amber/steel pairing
  and the two-part fit. The flat frontal construction survives every system variant.

### Direction 2: "Bench Grid" (the dog-hole worktop as build graph)

- **Core metaphor.** A workbench top with **bench-dog holes**: a grid that holds work. Each hole is a task. Filled holes
  are tasks verstak did natively; hollow holes went to Gradle. It doubles as a data-viz language for the dashboard
  ("share without Gradle").
- **Mark construction.**
  - A 3×3 grid of round holes on a slab with rounded corners.
  - One hole is replaced by a square **bench dog** that sits a half-step proud, slightly larger, in the accent colour.
  - In motion, holes fill in build order and the dog "lands" last.
  - The terminal version uses Unicode `⠿` / `■` / `□` for a one-line build footer.
- **Palette.**

  | Role | Hex |
  |---|---|
  | Ink | `#121316` |
  | Sawdust (light background) | `#EFE6D2` |
  | Bench (dark slab) | `#2A2B2F` |
  | Hole stroke (light) | `#C9BFA9` |
  | Native accent "marking red" | `#D9402B` (dark-UI `#F06A52`) |

  It sits away from Rust's orange and Turborepo's pink-red #FF1E56. If red reads too close to "error" in the dashboard,
  use ultramarine `#2E4BD8` instead, which is distinct enough from Zed's #084CCF.
- **Type.** **Martian Grotesk** for the wordmark and **Martian Mono** for code (OFL, weight and width axes, Cyrillic). The
  width axis gives a natural motion trick: the wordmark "tightens" as the build completes.
- **Adaptation.**

  | Surface | Treatment |
  |---|---|
  | Liquid Glass | Background = sawdust (light) or bench (dark). Foreground group 1 = the holes as filled dark discs, which read as recessed. Group 2 = the dog, opaque accent with strong specular. Don't draw holes as concave in the background layer; the HIG warns about hole-like backgrounds on visionOS, so keep holes in the foreground. |
  | Android | 3×3 inside the 66dp zone. Monochrome = discs plus the dog as a heavier square. |
  | 16px | Reduce to 2×2 with one dog: four 5px cells. |
  | Favicon | The live dashboard can swap a progress favicon: dots fill as tasks complete. |
  | Dark/light | Invert slab and holes; the dog keeps its accent. |

- **Why it stands apart.**
  - Not cubes, so no Bazel overlap.
  - Not a letter, so no Nx or Astral overlap.
  - It *is* the product's mechanism (tasks on a bench, some native), which answers the 2026 critique "derive the mark
    from the core mechanic".
  - Terminal-native without cursor clichés.

### Direction 3: "v-Joint" (a monogram built from joinery)

- **Core metaphor.** The letter **v** *is* a dovetail socket: a lowercase v with a flat floor is a trapezoid, the
  negative of a dovetail tail. One shape carries the initial, the joint and the verification tick, which reads like a
  check mark when slanted.
- **Mark construction.**
  - A heavy lowercase v whose counter is a dovetail socket with a 1:6 slope.
  - A separate tail block seated in it in the accent colour, flush at the top.
  - The wordmark "verstak" is custom-drawn from a variable grotesk, with the **v** using the same socket counter and the
    **k**'s arm cut at the dovetail angle. Cyrillic pairing: "верстак", drawn in the same skeleton for docs and story
    moments (the "в" uses the same plate rhythm).
- **Palette.**

  | Role | Hex |
  |---|---|
  | Ink | `#0F1115` |
  | Bone | `#F3EFE7` |
  | Accent "ultramarine joint" | `#3346D3` (dark-UI `#7D8CFF`) |
  | Support "brass" (status and warnings only) | `#B8892B` |

  Blue away from Zed's #084CCF in both lightness and hue (verify ΔE at final pick).
- **Type.** **Unbounded** (OFL, variable, Cyrillic) as the *base* for the custom wordmark; its wide, rounded construction
  suits the trapezoid counters. **Onest** (OFL, Cyrillic) for UI text. **JetBrains Mono** for code.
- **Adaptation.**

  | Surface | Treatment |
  |---|---|
  | Liquid Glass | Background = bone or ink solid. Group 1 = the v body, glass, medium translucency. Group 2 = the tail, opaque accent, highest specular. The tinted modes still read because the v silhouette carries the identity alone. |
  | Android | v + tail centred in 66dp. Monochrome = v solid, tail as the cut-out counter. |
  | 16px | A bare v with a flat floor (5px floor, 3px strokes); drop the tail. |
  | JetBrains | `pluginIcon.svg` v on transparent, plus `pluginIcon_dark.svg` with the bone v. |
  | Dark/light | Simple inversion. |

- **Why it stands apart.**
  - A letterform system like Astral or Nx, but the letter carries a **physical metaphor** neither has.
  - The v avoids Vite and Vercel because the flat floor and inset tail make it a socket, not a lightning bolt or triangle.
  - Cyrillic is a provenance hook no competitor can claim.

### Direction 4: "Kerf" (one true cut: precision over speed)

- **Core metaphor.** A single saw cut, the **kerf**, through a square block, leaving two halves that are *identical* when
  laid side by side. That is a direct picture of shadow mode: native output and Gradle output, cut from the same block,
  byte-equal. Speed is implied by the cleanliness of one cut, not by speed lines.
- **Mark construction.**
  - A rounded square block.
  - A single straight kerf at 15° from vertical, 1/12 of the width.
  - The right half is offset down by one kerf width, so the cut is visible at any size.
  - Motion: the blade passes in under 300 ms, the half drops and settles. Reduced-motion fallback = a static offset.
  - The same 15° angle runs through the type system (italic-like cuts on terminals of the wordmark), following
    LogoLounge's "Slant Break" restrained to one letter.
- **Palette.**

  | Role | Hex |
  |---|---|
  | Oiled steel (dark) | `#1A1C1F` |
  | Birch (light) | `#F1EBDD` |
  | Kerf accent "pencil yellow" | `#F2C230` (dark-UI same; light-UI text `#7A5C00`) |
  | Secondary "graphite pencil" | `#5C6068` |

  Note: yellow plus black is a power-tool trade dress (one maker uses it as a registered mark). Different class of goods,
  but keep the base steel-grey rather than pure black, and keep yellow to the cut line, not the whole block.
- **Type.** **Archivo** (OFL, weight and width axes; check Cyrillic on the specimen, else **IBM Plex Sans**) for the
  wordmark. **IBM Plex Mono** (OFL, Cyrillic) for code. The width axis allows a "cut" animation where letters part at
  the kerf.
- **Adaptation.**

  | Surface | Treatment |
  |---|---|
  | Liquid Glass | The two halves are two glass groups on a steel background. Refraction through the gap gives the kerf a live, light-catching line with no baked effect. Yellow lives on a thin third layer inside the gap (opaque). |
  | Android | Two halves inside 66dp. Monochrome = two solid halves with the offset gap; the offset keeps it legible even without colour. |
  | 16px | 14px block, a 2px kerf, a 1px offset. Tested shape, single diagonal. |
  | Windows | Hand-hint the 16 and 24 sizes so the kerf lands on whole pixels. |

- **Why it stands apart.**
  - It is the only direction whose symbol *means verification*, which fits the "never worse than Gradle, byte-equal"
    story.
  - No mascot, block, letter or gradient.
  - It avoids speed-line clichés and the brief's banned hype.
  - Strongest at 16px of the four.

### Ranking (judgment, not evidence)

- **Brand fit:** 4 > 1 > 3 > 2.
- **Ownability:** 2 > 3 > 4 > 1.
- **Lowest execution risk:** a hybrid of 4 and 1, the kerf drawn as a dovetail-angled cut. It keeps the draft's joinery
  equity while fixing its small-size and tone problems.

### 5.1 Critique of the current draft

The draft is a 3D oblique dovetail (amber wood tail sliding into a steel socket) on graphite, with a Space Grotesk
wordmark and the tagline "Fits like a dovetail."

**Dated or weak by 2026 standards:**
1. **Baked 3D oblique rendering.**
   - The HIG asks you to let the system supply specular, shadows and bevels, and warns that custom effects are static and
     conflict with Liquid Glass.
   - A pre-rendered oblique object also defeats the system's auto-segmentation, which applies glass only to "large,
     simple shapes".
   - In the clear and tinted appearances, the two materials collapse into one grey value and the joint disappears.
   [HIG app icons], [WWDC26 Q&A 8012]
2. **Oblique projection fails small.**
   - At 16 and 24px the receding faces turn into mush; Fluent and Windows want hand-hinted, flat silhouettes.
   - Android's monochrome layer and the M3E masks need a frontal, centred figure.
   - The oblique figure's long diagonal extent fights the 66dp safe zone. [MS app icon design], [Android adaptive icons]
3. **Wood texture.** Photo-like grain is exactly the kind of detail the HIG warns "doesn't work well … at small sizes or
   split into layers". [HIG app icons]
4. **Graphite plus amber plus a grotesk is the 2026 default dev-tool look.** Dark canvas, single warm accent: it doesn't
   repel, but it doesn't distinguish. Amber also drifts toward Buck2's #F69635 and Rust's orange. [HackerNoon 2026]
5. **Space Grotesk.** A good face, but now named among overused "startup default" fonts. It has an idiosyncratic Space
   Mono heritage but no Cyrillic story for "верстак" (verify). [Framer community "stop using"],
   [Font Alternatives fatigue], [Space Grotesk on Google Fonts]
6. **The tagline undercuts the product.** A glued dovetail is a *permanent* joint: you can't take it apart without
   breaking it. verstak's promise is the opposite: drop it in, remove it with one command, `./gradlew` works as before.
   - "Fits like a dovetail" also leans on "fits like a glove", a cliché pun.
   - It says nothing about verification or speed.
   - Alternatives in the brief's calm tone: "Same bytes. Less waiting." / "Works on the bench you already have." /
     "Cut true." (for Direction 4).
7. **Mixed materials need explaining.** A wood tail in a steel socket isn't real joinery. It is either a machine-tool
   dovetail slide (steel in steel) or woodworking (wood in wood). Pick the slide story deliberately (Direction 1) or drop
   it.

**Worth keeping:**
- **The dovetail shape itself.** Unclaimed in dev tools, rooted in the name, and a flat trapezoid is very legible.
  [Garbett "Make"] shows it works as a monogram.
- **Two parts that fit.** It maps to "works alongside Gradle and Studio" and to shadow comparison.
- **A warm accent against graphite.** Keep it, but shift it to maple/ochre or a non-orange hue, and use it as the
  "native" engine colour.
- **Dark-first,** with a proper light variant designed at the same time.

---

## Sources

### Platform standards
- [HIG app icons] Apple Human Interface Guidelines, App icons (change log to 2026-10-28): https://developer.apple.com/design/human-interface-guidelines/app-icons
- [Xcode: Icon Composer] Creating your app icon using Icon Composer: https://developer.apple.com/documentation/xcode/creating-your-app-icon-using-icon-composer
- [Icon Composer] https://developer.apple.com/icon-composer/
- [WWDC25-361] Create icons with Icon Composer: https://developer.apple.com/videos/play/wwdc2025/361
- [WWDC25-220] Say hello to the new look of app icons: https://developer.apple.com/videos/play/wwdc2025/220
- [WWDC26 Q&A 8012]: https://developer.apple.com/fr/videos/play/wwdc2026/8012/
- [Apple Design Resources]: https://developer.apple.com/design/resources/
- [9to5Mac squircle]: https://9to5mac.com/?p=1013232
- [9to5Mac Tahoe poll]: https://9to5mac.com/2025/11/10/are-the-macos-26-tahoe-icons-terrible-and-objectively-bad-poll/
- [Rogue Amoeba "Free the icons"] (2026-06-26): https://weblog.rogueamoeba.com/2026/06/26/free-the-icons/
- [Daring Fireball]: https://daringfireball.net/linked/2025/11/07/tahoes-terrible-icons
- [Android adaptive icons]: https://developer.android.com/develop/ui/views/launch/icon_design_adaptive
- [Android Authority M3E]: https://www.androidauthority.com/google-material-3-expressive-features-changes-availability-supported-devices-3556392/
- [9to5Google M3E]: https://9to5google.com/2025/05/13/android-16-material-3-expressive-redesign/
- [9to5Google QPR2 themed]: https://9to5google.com/2025/08/20/android-16-qpr2-beta-1-rebrands-themed-icons-adds-custom-option/
- [9to5Google auto-themed]: https://9to5google.com/2025/09/16/android-16-auto-themed-icons-apps-cant-opt-out/
- [Android Studio logo blog] (2023-05): https://android-developers.googleblog.com/2023/05/redesigning-android-studio-logo.html
- [MS app icon design]: https://learn.microsoft.com/windows/apps/design/iconography/app-icon-design
- [MS app icon construction]: https://learn.microsoft.com/en-us/windows/apps/design/iconography/app-icon-construction
- [Fluent 2 iconography]: https://fluent2.microsoft.design/iconography
- [web.dev adaptive favicon]: https://web.dev/articles/building/an-adaptive-favicon
- [WebKit bug 309949]: https://bugs.webkit.org/show_bug.cgi?id=309949
- [Dev.to favicon guide]: https://dev.to/vannsl/the-surprisingly-weird-world-of-favicons-and-how-to-survive-it-5a2l
- [CSS-Tricks favicon]: https://css-tricks.com/?p=333640
- [web.dev maskable]: https://web.dev/articles/maskable-icon
- [W3C thread] maskable safe zone: https://lists.w3.org/Archives/Public/public-webapps-github/2018Sep/0022.html
- [GitHub social preview docs]: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview
- [JetBrains plugin logo]: https://plugins.jetbrains.com/docs/intellij/plugin-icon-file.html
- [JetBrains forum 40×40]: https://intellij-support.jetbrains.com/hc/en-us/community/posts/22814305825042/comments/22848980293394

### Trends
- [LogoLounge 2026]: https://www.logolounge.com/trend/2026-logo-trend-report
- [The Dieline on LogoLounge]: https://thedieline.com/logoloung-releases-its-2026-trend-report-and-everything-is-on-the-move/
- [HackerNoon 2026] "Dev tools don't need a prettier logo" (2026-11-10, agency-authored): https://hackernoon.com/dev-tools-dont-need-a-prettier-logo-they-need-one-bold-branding-idea
- [logotyp.us SaaS trends]: https://logotyp.us/reports/software-saas-logos/
- [Creative Bloq 2026]: https://www.creativebloq.com/design/logos-icons/these-logo-design-trends-will-define-2026
- [Kittl 2026]: https://www.kittl.com/blogs/logo-design-trends-2026-dsi/
- [Vistaprint/99designs 2026]: https://www.vistaprint.com/hub/logo-design-trends
- [Inkbot 2026]: https://inkbotdesign.com/logo-design-trends/
- [Renderforest 2026 animation trends]: https://www.renderforest.com/blog/logo-animation-trends
- [Contra Raycast motion]: https://contra.com/p/llNMeeMX-kinetic-product-motion-for-raycast-making-a-ui-feel-alive
- [Raycast press kit]: https://www.raycast.com/press
- [Warp: World of Warp]: https://www.warp.dev/blog/world-of-warp
- [Warp app icons]: https://docs.warp.dev/terminal/appearance/app-icons
- [Wix logo trends]: https://www.wix.com/blog/2020/11/logo-design-trends
- [Relevant Audience responsive logo]: https://www.relevantaudience.com/web-design/responsive-logo/
- [Viget responsive logos]: https://www.viget.com/articles/responsive-logos-part-1-tips-for-adapting-logos-for-small-screens
- [Dev.to: what works at 16×16]: https://dev.to/alphashark/what-makes-a-logo-work-at-16x16-pixels-c4i
- [Geist repo]: https://github.com/vercel/geist-font
- [Vercel font]: https://vercel.com/font
- [Martian Mono specimen]: https://fonts.google.com/specimen/Martian%2BMono/about
- [Space Grotesk on Google Fonts]: https://fonts.google.com/specimen/Space+Grotesk/about
- [Framer community "stop using"]: https://www.framer.com/community/posts/Ftx4D51VAXPQDGUvj6bvwy/
- [Font Alternatives fatigue]: https://fontalternatives.com/blog/neo-grotesk-fatigue-2026/
- [Best new Google Fonts 2026]: https://madegooddesigns.com/best-new-google-fonts-2026/

### Competitors and neighbours
- [Gradle newsletter 2026-07] (rename to Develocity): https://newsletter.gradle.org/2026/07
- [Develocity brand]: https://develocity.ai/brand
- [Gradle discuss 2019] new logo: https://discuss.gradle.org/t/new-gradle-logo/7729
- [Wikipedia Bazel]: https://en.wikipedia.org/wiki/Bazel_(software)
- [Bazel site]: https://bazel.build/
- [buck2.build logo.svg]: https://buck2.build/img/logo.svg
- [pantsbuild logo.svg]: https://www.pantsbuild.org/img/logo.svg
- [mill-build.org]: https://mill-build.org/mill/index.html
- [Amper → kotlin-toolchain.org] (redirect observed): https://amper.org/
- [Nx brand]: https://nx.dev/brands
- [dashboardicons Turborepo]: https://dashboardicons.com/icons/external/turborepo
- [Bun press kit]: https://bun.sh/press-kit
- [Deno brand]: https://deno.com/brand
- [heise Deno 2]: https://heise.de/-9976265
- [Astral brandpad]: https://brandpad.io/astral
- [Rust Foundation logo policy]: https://rustfoundation.org/policies/logo-policy-and-media-guide/
- [Kotlin blog 2021]: https://blog.jetbrains.com/kotlin/2021/07/adding-volume-to-the-kotlin-identity
- [Kotlin forum]: https://discuss.kotlinlang.org/t/kotlin-logo/1385
- [Kotlin brand assets]: https://kotlinlang.org/docs/kotlin-brand-assets.html
- [Earthly shutdown blog]: https://earthly.dev/blog/shutting-down-earthfiles-cloud/
- [Computingforgeeks migration]: https://computingforgeeks.com/migrate-earthly-to-dagger-ci-cd/
- [Dagger brand]: https://dagger.io/brand
- [Zed brand]: https://zed.dev/brand
- [AlternativeTo Ghostty 1.2]: https://alternativeto.net/news/2025/9/ghostty-1-2-adds-command-palette-new-app-icons-quick-terminal-size-and-ssh-improvements

### Concept directions (Behance, Dribbble and others)
- [Dribbble 21990831] Brothwell dovetail B: https://dribbble.com/shots/21990831-Brothwell-Bespoke-Fitted-Furniture-Logo-design
- [Garbett] Make dovetail monogram: https://garbett.com.au/work/make-logo/
- [Contra Tetiwat] (2025-02): https://contra.com/p/RbgPF6Or-brand-identity-tetiwat-woodwork
- [Contra Nash]: https://contra.com/community/u21UIUCh-nash-woodworks-brand-identity-and
- [Contra furniture maker]: https://contra.com/p/moLmB3sB-brand-identity-bespoke-furniture-maker
- [Behance Jigsaw]: https://behance.net/gallery/102654021/Jigsaw-Projects-and-Joinery
- [Dribbble 12996987] furniture workshop: https://dribbble.com/shots/12996987-Logo-for-a-furniture-making-workshop
- [Dribbble 6540975] Wood Workshop: https://dribbble.com/shots/6540975-Wood-Workshop-Logo
- [Dribbble woodworking icon set 4172567]: https://dribbble.com/shots/4172567-Woodworking-Icon-Set
- [Dribbble anvilfoundry]: https://dribbble.com/anvilfoundry?page=2
- [99designs anvil]: https://99designs.com/inspiration/logos/anvil
- [Dribbble samcarden isometric]: https://dribbble.com/samcarden/collections/6884746-Isometric-logos
- [Dribbble Larkef]: https://dribbble.com/Larkef?page=2
- [Dribbble 23125017] Modern Letter V: https://dribbble.com/shots/23125017-Modern-Letter-V-logo
- [Dribbble V search] V collection: https://dribbble.com/plich/collections/6870269-V
- [Contra futuristic V]: https://contra.com/p/orXPlP2Q-modern-futuristic-technology-brand-identity
- [Dribbble Bolt Go]: https://dr.vczdbt26574.workers.dev/shots/25787277-Bolt-Go (mirror)
- [Dribbble fast-logo services]: https://dribbble.com/services/search/fast-logo
- [design.com hand plane]: https://www.design.com/maker/logo/hand-plane-carpentry-workshop-939088/details
- [BrandCrowd measurement tools]: https://www.brandcrowd.com/maker/logo/carpentry-measurement-tools-204148/details
- [Wikipedia Square (tool)]: https://en.wikipedia.org/wiki/Square_(tool)
