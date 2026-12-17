# Workshop manual design language, v1.1.2 (shared)

One look for all of Chad's workshop tools: the SD2 diagnostic app and the WIS data service, and any tool that follows.
This is v1 from SD2 (`docs/design-language-v1.md`, 2026-12-08, the "Workshop manual" look Chad picked), with the
tool-specific parts split out and the WIS parts added. The colours, fonts and sizes here come from `tokens.toml`;
if this page and that file ever disagree, the file wins and this page is fixed.

## The idea
Every screen reads like a clear page from a factory workshop manual: a light paper background, black ink, firm rules
between sections, and figures with numbered captions. It is readable in a bright workshop and prints cleanly.
Colour is used only when it means something.

## Shared rules (every tool)

### Colours: each has one job
| Token | Hex | Used for |
|---|---|---|
| `paper` | #F6F7F5 | Page or screen background |
| `white` | #FFFFFF | Header bar, tables, figures, graphs, dialogs |
| `ink` | #1A1F24 | Text, rules, the "confirmed" mark, primary buttons |
| `grey` | #56606A | Units, captions, secondary text (4.5:1 on paper) |
| `hairline` / `hairline-light` | #C9CFD4 / #D5DADE | Thin section and row lines, outlines |
| `row-note` | #E6E9EB | Neutral tint for a row or banner that needs a look. Never red. |
| `red` | #B0102B | **Only danger.** In SD2: actions that change the car, and current or stored faults. In WIS: danger notices. Never decoration. |

Any colour that carries meaning is always paired with a second cue (a word, a symbol, a solid versus dashed line),
so it still works for colour-blind users and on a black-and-white printout.

### Type
- **IBM Plex Sans Condensed**: headings, column heads, buttons, big live numbers.
- **IBM Plex Sans**: body text and names of values.
- **IBM Plex Mono**: only machine identifiers: raw bytes, fault codes, document numbers, part numbers.
- Numbers use fixed-width digits.
- Sentence case everywhere. ALL CAPS source text (SD2 strings, WIS headers) is converted on import.
- Sizes: page title 24, section heading 18-20, live value 20, body 15-16, captions 13-14.
- SD2 display sizes: car name and large table values 22, screen title 28, fault count 56 (tokens `car-name`, `screen-title`, `fault-count`).

### Layout
- **Header bar** (white, ink rule under it): what you are working on at the left (car, ECU), page tabs in the middle,
  the mode badge at the right ("Read only" in SD2, "Information only" in WIS).
- **Status strip** under the header: the context in small grey text (connection, or engine and gearbox, release).
- Figures have a numbered caption and a legend under them.
- Minimum click or tap target 44 px (gloves, touchscreen laptops).
- Firm 2 px ink rule under page titles and table headers; 1 px hairlines between rows.

### Shared components
| Component | Look |
|---|---|
| Primary button | Solid ink, white condensed text, 44 px high, 3-4 px corners. Hover `ink-hover`. |
| Secondary button | `white`, 1 px `ink` outline, `ink` text or symbol, `radius` corners, `target-min` high. Hover fill `paper`. Keyboard focus: a 2 px `ink` ring, 2 px out. When it can't be used: `hairline` outline and symbol, and it can't be pressed. |
| Symbol button (WIS window's Back and Forward) | A secondary button `target-min` square, with a 20 px ink arrow and no text. It carries a name for screen readers, and its tooltip gives the keys ("Back (Alt+Left)"). Not printed. |
| Red outlined button | Red outline and text, lock symbol. Only for something dangerous. Never the main button. |
| Notice | White, ink outline, ink bar at the start (4 px information, 10 px problem). |
| Danger notice | Red outline and a 6 px red top band, red "Danger" heading with the danger symbol. |
| Toggle ("Show all models", "Other engines") | Grey condensed label with a disclosure arrow; hides detail that is rarely needed. |
| Reference row | One line: symbol, title as a link, kind in grey, document number in mono at the right. |

### Symbols (`design/icons/`)
| Symbol | File | Meaning |
|---|---|---|
| Red square with "!" | `danger.svg` | Danger |
| Ink ring with "i" | `info.svg` | Note or information |
| Grey square with "T" | `tool.svg` | Special tool |
| Solid ink dot | `confirmed.svg` | Confirmed (SD2: against the SD2 screen) |
| Dashed hollow ring | `unconfirmed.svg` | Unconfirmed or unknown |
| Closed lock | `lock.svg` | Changes the car (SD2 only) |

## SD2 diagnostic app (tool-specific)
These are the SD2 v1 rules (`docs/design-language-v1.md`) with the same meaning. The shared sections above hold the
colours, type and general layout; the points below are the ones only SD2 has.
- **Header:** the "Read only" badge and the "Actions that change the car" button sit at the right of the header, on every
  screen.
- **Status strip:** which banks are connected (address and line), whether this is live or a replay, and the session
  time. Bank addresses: left bank = address 14, right bank = address 11.
- **Banks:** colours `left-bank` #C2560F (burnt orange, solid line) and `right-bank` #1F5FA8 (deep blue, dashed line).
  Left bank always on the left, right bank always on the right, in every table, graph and list. Side-by-side tables:
  Value, Unit, Left bank, Right bank, Difference.
- **Rule 1: confirmed or unconfirmed on every value**, with a legend on the screen. The same mark is used for faults and
  actions whose meaning is unconfirmed.
- **Rule 2: read only by default.** The "Read only" badge is always visible. Anything that changes the car (clearing
  faults, actuator tests, adaptive resets) is a red outlined button with a lock symbol, and never the main button on a
  screen. The header's "Actions that change the car" button is one of these.
- **Rule 3: confirmation before any change to the car.** The dialog has:
  - a red top band reading "This changes the car";
  - the action and the bank, named in full;
  - what it does, and whether it can be undone;
  - preconditions (for example engine off), and live battery voltage;
  - the exact request bytes, and "sent once, never repeated";
  - a note that it is written to the session recording;
  - a tick box the user must tick before the red button turns on. Cancel is the solid, default button.
- **Rule 4: recording and replay** look the same as live data. The status strip says "Replay of recording <date, time>"
  so a replay is never mistaken for a live car.
- **Rule 5: fault states.** Current = filled red square, stored = red outline square, not yet run / unknown = dashed
  ring. The counts of current and stored faults are shown in large numbers at the top of each bank.

## WIS data service (tool-specific)
- **Car first.** The user picks a car or "Browse all models". One box finds a car by anything that names it: a VIN or
  part of one, a model number (203.076, 203), an engine or gearbox code, a name or series name (C 55 AMG, C-Class,
  Sprinter, W203), a fuel or a year. Best matches come first, and each hit says what matched. Words WIS itself does
  not use come from our own alias list, kept apart from WIS text, and a hit found that way says "(our alias)".
  The car sits in the header with a "Change car" button. Everything is filtered to that car.
- **Header bar** (left to right): the car, "Change car", the tabs (Contents, Recent), the search box, and the
  "Information only" badge. The tab you are on has a 3 px `ink` line under it. On a narrow screen the tabs and badge
  hide and a Contents button opens the contents tree as a drawer.
- **Applies to** is one line, "✓ Applies to your car", with the full validity behind "Show all models".
  A page reached that does not fit the car shows a grey banner "Not listed for your car", with a 6 px `grey` bar at
  the start, and is shown in full.
- **Torque and test tables** show only the car's engine column, headed "Your engine 113.988"; other engines go behind
  an "Other engines" toggle. Repeated blocks of the same table are merged.
- **References** (notes, special tools) are a compact "Before you start" list of reference rows; notes only for other
  models collapse under "N notes for other models". Danger notices stay full callouts.
- **Wiring diagrams**: wires drawn in their real colours from the printed labels (`[wire]` tokens). The drawing keeps the
  short code ("0.75 RD/WH"). White wires get a grey edge so they show on white. WIS's "TR" (transparent) has no token
  yet and is drawn like white.
  - **Colour legend** above the diagram, headed "Wire colours": a 28 × 6 px swatch, the code in bold and the colour in
    words, for each colour the diagram uses. A line under it says how to read a label and to hover or tap a wire.
  - **Wire card.** Hover or tap a wire or its label and a card follows the pointer: `ink` background, white text,
    `radius` corners. It gives the colour in words ("0.75 mm², red with white stripe"), then, where found, "Goes to"
    (part code, its name from the diagram's own WIS legend, and pin), "Through connector" (plug connectors the wire
    passes through) and "Carries" (ground point, terminal 30, 15, 31 and so on, a fuse, a data bus). Small headings in
    condensed type, pins and headings in `hairline`. Whenever it says where a wire goes or what it carries, it ends
    "Inferred from the drawing. Check against the diagram." The colour alone needs no such line; it is printed.
  - While a wire is shown, it is drawn thicker, its label turns blue, and the other wires fade. A click keeps the card
    open; a click elsewhere or Escape closes it.
  - The caption says how many labels were matched to a wire, and for how many wires the ends were inferred.
    Older drawings (converted from DXF) have no wire labels, so they are shown uncoloured with no count.
- **Figures**: shown with their legend underneath. No zoom or pan.
  - **Callout labels.** Where the label positions in a picture are known, hovering the figure shows faint outlines on
    its labels ("5", "5/1", "M33"). Hover, tap or tab to one and it lights in yellow with a small card above it:
    `white`, 1 px `ink` outline, the label in mono and the legend row's text exactly as WIS wrote it. The matching
    legend row lights up too, and so does a step's callout mark when only one figure on the page has that label.
    It works the other way round as well.
  - The positions are read from the pictures once, at extraction (`wis-extract --callouts`), by a narrow reader that
    only looks for the labels that figure's own legend lists. Anything doubtful is left out. A label it did not find
    simply has no hover, and a figure with none is shown as before.
- **Car by FIN.** A car chosen by its FIN shows it in the header after the model number
  ("C 55 AMG · 203.076 · WDB…"); the tooltip says its documents are checked against its chassis number.
- **WIS notices for the model** sit at the top of the contents and service-data pages: a notice block, "WIS
  notice for this model." in bold, then WIS's text with its line breaks. WIS's warnings (high voltage and the
  like) carry `notice warn`, its notes plain `notice`.
- **From WIS's records** closes every document page that has any: an `h2`, then a definition list (Last edited,
  Change note, Only with code, Not with code; option codes in mono with WIS's name after them), then "Related
  documents (N)" as a toggle, open when there are 8 or fewer, each row the number in mono and the title as one link.
- **Search helps**: up to two lines above the hits, "WIS also calls this:" (other words, each a new search) and
  "In WIS's keyword index:" (keyword and its sub-group number in mono, linking to the sub-group).
- **Service data** page: plain tables (engine oil capacity, service interval, first service) and a list of approved
  oil sheets, each with a grey caption saying where the numbers come from. The car's engine row is marked
  "(this car)". Numbers as WIS writes them.
- **Pictogram icons.** Where the store has WIS's glyphs, WIS's own pictograms (remove, install, check, test
  equipment, welding, vehicle outlines ...) are inline SVG, `currentColor`, sized to the text. They are decoration:
  hidden from screen readers and from text, since the words beside them say the same. Without the glyphs they are
  left out. Country codes are their letters in a small ink oval (condensed, 11 px), the document-type mark is ☞
  and the letters, and the caution mark is WIS's glyph or a circled "!" in ink.
- **Component codes on DXF drawings**: invisible boxes over each code WIS lists. Hover tints the box blue
  (#0B5CAD at 18 %) and the browser's own tooltip gives "code: name". Boxes that lead to another sheet or document
  are links: the same tint a little stronger, a thin #0B5CAD outline, and a pointer.
- **Tool codes** with an entry in the archived catalogue are links in mono; the tooltip says "Archived GOTIS
  catalogue: N products". Codes without one stay plain mono text.
- **Archived catalogue pages** (`/tools.html`) open with a notice headed "Not from WIS." that says what the source
  is, that it is archived and in German as written, and that prices are as they were then. Each product ends with
  a grey caption giving the date the archive saved it. Nothing on them links outside the app.
- **A drawing WIS does not have**: in place of a broken picture, a `missing` block (white, hairline outline,
  6 px grey bar at the start) says why and offers the file; a list WIS stores instead is shown below it in mono.
- **Clickable pictures** (damage-code sheets, ASRA selection drawings): invisible boxes over the drawing. Hover or
  keyboard focus shows a 2 px `ink` outline and a light ink tint. Every box also has its target in a list or
  heading on the same page, so the picture is never the only way.
- **Labour times (ASRA)**: a "Labour times" entry in the contents leads to the ASRA groups and a search box, then a group page with WIS's notes, its
  selection drawings ("Click a part on the drawing to jump to its operations") and a table per sub-group: operation,
  text, WU and hours, numbers right-aligned in mono, firm `ink` rule under the column heads. An operation page puts the
  time in a card ("34 WU = 2.83 hours") with "1 WU = 5 minutes (WIS ASRA help)" under it. WIS wording is unchanged.
- **Desktop window** (`wis-desktop`): the same pages in a window titled "<number> <title> - WIS service". It adds
  Back and Forward symbol buttons at the left of the header bar, and keeps the header bar at the top while the page
  scrolls (the contents tree and a page's section list sit below it). Neither is in the browser version, which has
  its own back button.

## Still open
- App names and logos.
- Dark mode: not planned (Chad chose the light look); it can be derived from the tokens later.
- Printed layouts follow the page style directly.
- Colours the WIS pages use that are not tokens yet: the highlight for a linked step, figure or lit callout (yellow
  #E8C600 ring, the same as wire `YE`, on a #FFF6D6 tint), the blue of a shown wire's label (#0B5CAD), the tint of
  the "Not listed for your car" banner (#E9ECEE, near `row-note`) and of the "Your engine" column (#EEF0EC).
- Two card looks: the wire card is dark (`ink` background), the figure callout card is light (`white` with an `ink`
  outline). Pick one.
- WIS markup built ahead of its styles: the page stylesheet has no rules yet for `notice` / `notice warn` (WIS
  notices, the "Not from WIS." catalogue notice), the "From WIS's records" section, the search-help lines or the
  `plain` tables and lists of the service-data and catalogue pages, so they show in the browser's default look. A
  WIS warning should use the problem notice (10 px bar), or the danger notice if it is about danger to people.
- The DXF component spots break the clickable-picture rule: names show only in the browser tooltip and the links
  only on the drawing, with no list on the page and no keyboard focus. Their blue (#0B5CAD) is not a token.
- Some WIS controls are under `target-min`: the "Change car" button in the header, the kind chips (36 px) and the
  search boxes (36-38 px). The WIS pages' primary button has no `ink-hover` yet.
