# Workshop manual design language, v1.1.4 (shared)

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
| `ink-tint` | #1A1F24 at 12 % | Behind a spot on a picture while it is hovered, focused or showing its card. |
| `red` | #B0102B | **Only danger.** In SD2: actions that change the car, and current or stored faults. In WIS: danger notices. Never decoration. |

Any colour that carries meaning is always paired with a second cue (a word, a symbol, a solid versus dashed line),
so it still works for colour-blind users and on a black-and-white printout.

### Type
- **IBM Plex Sans Condensed**: headings, column heads, buttons, big live numbers.
- **IBM Plex Sans**: body text and names of values.
- **IBM Plex Mono**: only machine identifiers: raw bytes, fault codes, document numbers, part numbers.
- Real faces for every weight and slant the pages use (Sans regular, semibold and italic; Condensed regular and semibold;
  Mono regular, semibold and italic), so browsers never draw a thickened or slanted copy of the regular face.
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
- **Keyboard focus** on anything that can take it: a 2 px `ink` ring, 2 px out (`focus-ring`, `focus-gap`).

### Shared components
HTML tools take these from `components.css` as it is (after `build/workshop-tokens.css`); `reference.html` shows
them. Slint tools draw the same looks with the same tokens.


| Component | Look |
|---|---|
| Primary button | Solid ink, white condensed text, 44 px high, 3-4 px corners. Hover `ink-hover`. |
| Secondary button | `white`, 1 px `ink` outline, `ink` text or symbol, `radius` corners, `target-min` high. Hover fill `paper`. Keyboard focus: a 2 px `ink` ring, 2 px out. When it can't be used: `hairline` outline and symbol, and it can't be pressed. |
| Symbol button (WIS window's Back and Forward) | A secondary button `target-min` square, with a 20 px ink arrow and no text. It carries a name for screen readers, and its tooltip gives the keys ("Back (Alt+Left)"). Not printed. |
| Red outlined button | Red outline and text, lock symbol. Only for something dangerous. Never the main button. |
| Notice (`notice`, `notice problem`) | `white`, 1 px `ink` outline, `ink` bar at the start: `notice-bar` (4 px) for information, `notice-bar-strong` (10 px) for a problem. Padding `space-m` `space-l`, body text; the lead words ("WIS notice for this model.") first, in bold. |
| Danger notice | Red outline and a 6 px red top band, red "Danger" heading with the danger symbol. |
| Toggle ("Show all models", "Other engines", "Related documents (N)") | Grey condensed label (`caption`) with a disclosure arrow that turns when open, `target-min` high, `ink` on hover; hides detail that is rarely needed. |
| Reference row | One line: symbol, title as a link, kind in grey, document number in mono at the right. |
| Number list (`ul.numbered`) | `white`, firm `ink` rule above, `hairline-light` between rows, each row `target-min` high: the number in grey mono (`caption`) at the start, then the title or name. When the row is a link, number and title are one link, title in bold. |
| Record rows (`dl`) | Label and value side by side: label in grey condensed (`caption`), value in body text, `hairline-light` rule above each row. Identifiers in the value (option codes) in mono `ink`. |
| Spot on a picture (`pic-spot`) | Invisible box over a picture. Hover, keyboard focus or an open card: a 2 px `ink` outline (`focus-ring`) and the `ink-tint` behind it. Pointer cursor when it is a link, help cursor otherwise. |
| Spot card (`spot-card`) | The small card a spot shows: `white`, 1 px `ink` outline, `radius` corners, `caption` text; the code in mono, then the source's text exactly as written. Not printed. |
| Banner (`banner`; WIS `fit no`) | `row-note` tint, 1 px `hairline` outline, `banner-bar` (6 px) `grey` bar at the start, padding `space-m` `space-l`; the lead words first in bold. For a page that does not fit the car. Never red. |
| Message line (`msg`) | One line about the list below it: `row-note` tint, no outline or bar, body text, the action as a bold `ink` link at the end. |
| Count in a header button | After the button's label: regular weight, `grey`, fixed-width digits ("Option codes 3"). No count when it is 0. |
| Code box (`input.code-box`) | A text box for codes: `target-min` high, `paper` inside a 1 px `hairline` outline, `radius` corners, body-size mono. Suggestions are the browser's own list (`datalist`) of the codes the source uses. Its label above in grey condensed, a grey caption under it for notes. |
| Tick list (`ul.codes`) | One tick box per row, rows `target-min` high with `hairline-light` between them and a firm `ink` rule above: the tick box (`ink` when ticked), the code in mono, the source's name, a grey count at the end. Two columns on a wide page, one below 900 px. A filter box (`input.codes-filter`, `white`, `target-min` high) above it; the whole list sits in a toggle. |
| Zoom bar (`zoom-bar`) | Above a drawing too big or dense to read at page width (wiring diagrams; not ordinary figures). Zoom out and zoom in as symbol buttons (`target-min` square, "−" and "+"), then "Fit width" (the whole width in view) and "100%" (the drawing's own size) as secondary buttons, and the current size in grey (`caption`, fixed-width digits). Buttons are `white` with a 1 px `ink` outline, hover `paper`, the usual focus ring; one at its limit takes the `hairline` look and does nothing. Ctrl and the mouse wheel, two fingers on a touch screen, and + and − with a spot focused zoom too. The drawing sits in a `zoom-box` that scrolls both ways; spots, cards and wire highlights work at every size. When it sticks to the top of the window over its drawing, `paper` behind it. Not printed. |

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
  The car sits in the header with a "Change car" button. Everything is filtered to that car. "Choose a car" holds
  only that box (a full VIN chooses that vehicle), the matches, and one grey line: browse all models, or Tools for
  the VIN decoder.
- **Header bar** (left to right): the car, "Change car", the tabs (Contents, Tools, Recent), the search box (it takes
  the room left over, up to 560 px), and the "Information only" badge. The tab you are on has a 3 px `ink` line
  under it. On a narrow screen the tabs and badge hide and a Contents button opens the contents tree as a drawer,
  headed by the same three tabs. Bookmarks sit at the top of Recent.
- **Contents** shows only the manual's function groups, then one grey caption line pointing to Tools ("Labour
  times, Service data, Damage codes and 9 more are under Tools.", made from the tools list).
- **Tools page** (`/utilities.html`): every workshop tool beside the manual, in three short lists under condensed
  `section-heading` headings: "For this car" (needs the chosen car), "Look up a code" (starts from a code or a
  number), "From WIS" (WIS lists that are not documents). Each row is the `groups` list in one column: the module
  code in mono, the page's name, one grey line of what it is for. A row shows only when the store has its data.
  - **The rule: each new feature gets one row on the Tools page; nothing new in the header, drawer, Contents or
    Choose a car.** The rows come from one list in code (`TOOLS` in `crates/wis-service/src/tools_hub.rs`).
    Links in context are welcome (a tool code on a document opens the catalogue), as extra ways in, never the only
    one. A new group, or any change to the header, Contents or Choose a car, is a layout change: show the owner a
    sample screen first.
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
  - Each wire label is a spot on the picture (see **Hover helpers**): named by its printed code ("0.75 RD/WH"), and
    focusing it shows the same card, placed under the label.
  - The caption says how many labels were matched to a wire, and for how many wires the ends were inferred.
    Older drawings (converted from DXF) have no wire labels, so they are shown uncoloured with no count.
- **Figures**: shown with their legend underneath. No zoom or pan.
  - **Callout labels.** Where the label positions in a picture are known, hovering the figure shows faint outlines on
    its labels ("5", "5/1", "M33"). Hover, tap or tab to one and it lights in yellow with a small card above it:
    `white`, 1 px `ink` outline, the label in mono and the legend row's text exactly as WIS wrote it. The matching
    legend row lights up too, and so does a step's callout mark when only one figure on the page has that label.
    It works the other way round as well. Each label is a spot on the picture (see **Hover helpers**), named by the
    label and the legend row's text ("5/1 Air hose"); focus lights it and its legend row like hover, with the 2 px
    `ink` focus ring around the yellow.
  - The positions are read from the pictures once, at extraction (`wis-extract --callouts`), by a narrow reader that
    only looks for the labels that figure's own legend lists. Anything doubtful is left out. A label it did not find
    simply has no hover, and a figure with none is shown as before.
- **Car by FIN.** A car chosen by its FIN shows it in the header after the model number
  ("C 55 AMG · 203.076 · WDB…"); the tooltip says its documents are checked against its chassis number.
- **WIS notices for the model** sit at the top of the contents and service-data pages: a notice, "WIS notice for
  this model." in bold, then WIS's text with its line breaks. WIS's notes are the information notice (`notice`,
  4 px bar); its warnings (high voltage and the like) the problem notice (`notice warn`, 10 px bar). WIS does not
  say which warnings are about danger to people, so none is promoted to a danger notice.
- **From WIS's records** closes every document page that has any: an `h2`, then record rows (Last edited, Change
  note, Only with code, Not with code, EinPAS group; option codes in mono `ink` with WIS's name after them, joined
  by ";"), then "Related documents (N)" as a toggle, open when there are 8 or fewer, over a number list (each row
  the number in mono and the title as one link). Class `wis-record`.
- **Search helps**: up to three lines (`p.helps`) between the search box and the hits, `caption` size, grey: the
  lead words in bold grey condensed ("WIS also calls this:", "In WIS's keyword index:", "EinPAS groups for this
  word:"), then the entries as `ink` links with a `hairline` underline that turns `ink` on hover. Other words are
  each a new search; a keyword links to its sub-group, with the sub-group number in mono after it.
- **Option codes** (the car's equipment, WIS's SA codes): in the status strip after engine and gearbox, "Option codes",
  the count of codes entered in bold, and a small semibold `ink` "edit" link (also a row on the Tools page). Its page is a card: a code box ("Codes, separated by spaces or commas", suggestions
  from the codes WIS ties to the car's documents), a grey caption with the codes WIS's records list for the car's FIN
  where it has them, Save and Clear buttons, then a toggle "Codes WIS uses in this car's documents (N)" over a filter
  box and a tick list (code, WIS's name, how many of the car's documents name it). With codes entered, documents WIS
  lists only for other equipment are hidden:
  - the contents page says so in a message line, "N documents hidden for other equipment (option codes ...)", with
    "Show them" at the end;
  - group and search pages end with a toggle "N hidden for other equipment" (the same toggle as the documents not
    listed for the car) over the usual document rows;
  - such a page opened anyway shows the banner "Hidden for your equipment." with the codes that rule it out, and is
    shown in full.
- **Service data** page: plain tables (engine oil capacity, service interval, first service) and a list of approved
  oil sheets, each with a grey caption saying where the numbers come from. The car's engine row is marked
  "(this car)". Numbers as WIS writes them.
- **Pictogram icons.** Where the store has WIS's glyphs, WIS's own pictograms (remove, install, check, test
  equipment, welding, vehicle outlines ...) are inline SVG, `currentColor`, sized to the text. They are decoration:
  hidden from screen readers and from text, since the words beside them say the same. Without the glyphs they are
  left out. Country codes are their letters in a small ink oval (condensed, 11 px), the document-type mark is ☞
  and the letters, and the caution mark is WIS's glyph or a circled "!" in ink.
- **Component codes on DXF drawings**: a spot on the picture over each code WIS lists (see **Hover helpers**), its
  card giving the code in mono and WIS's name for it, its name for screen readers "code: name". Boxes that lead to
  another sheet or document are links (pointer cursor); their card says where they lead ("Continues in <number>:
  <title>", "<code>: see <number> <title>"), and Enter opens the target. Under the drawing, two toggles hold the
  same in lists, so the drawing is never the only way: "Components on this drawing (N)" (code in mono, WIS's name)
  and "Leads to (N)" (number list of the documents the boxes open), each open when it has 8 or fewer rows.
- **Tool codes** with an entry in the archived catalogue are links in mono; the tooltip says "Archived GOTIS
  catalogue: N products". Codes without one stay plain mono text.
- **Archived catalogue pages** (`/tools.html`) open with a notice headed "Not from WIS." that says what the source
  is, that it is archived and in German as written, and that prices are as they were then. Each product ends with
  a grey caption giving the date the archive saved it. Nothing on them links outside the app.
- **A drawing WIS does not have**: in place of a broken picture, a `missing` block (white, hairline outline,
  6 px grey bar at the start) says why and offers the file; a list WIS stores instead is shown below it in mono.
- **Clickable pictures** (damage-code sheets, ASRA selection drawings): invisible boxes over the drawing. Hover or
  keyboard focus shows a 2 px `ink` outline and the `ink-tint` (a `pic-spot`). Every box also has its target in a list or
  heading on the same page, so the picture is never the only way.
- **Hover helpers** (component codes on DXF drawings, wire labels, figure callout labels) follow the same rule with
  the keyboard:
  - Each spot has a name for screen readers made from the source's own text (the code and WIS's name for it, the
    printed wire code, the callout label and its legend text). A picture holding spots is a group, not an image.
  - Tab reaches a picture's spots once, at the last one used (the first, in reading order, at the start); the arrow
    keys move to the next or previous spot, Home and End to the first and last; Tab moves on past the picture.
    Reading order follows how the picture scrolls: left to right in 24 px columns, top to bottom within a column,
    for wiring diagrams (they scroll sideways); top to bottom in 16 px rows, left to right within a row, for figures.
  - Focus shows the 2 px `ink` focus ring and the same card as hover, placed under the spot (above it when there is
    no room). Enter or Space keeps it open, as a click does; on a link Enter opens the link. Escape closes the card
    and leaves the focus where it is. Moving the focus off the picture closes it.
  - Without the page script every spot is its own Tab stop.
- **Labour times (ASRA)**: a "Labour times" row on the Tools page leads to the ASRA groups and a search box, then a group page with WIS's notes, its
  selection drawings ("Click a part on the drawing to jump to its operations") and a table per sub-group: operation,
  text, WU and hours, numbers right-aligned in mono, firm `ink` rule under the column heads. An operation page puts the
  time in a card ("34 WU = 2.83 hours") with "1 WU = 5 minutes (WIS ASRA help)" under it. WIS wording is unchanged.
- **Desktop window** (`wis-desktop`): the same pages in a window titled "<number> <title> - WIS service". It adds
  Back and Forward symbol buttons at the left of the header bar, and keeps the header bar at the top while the page
  scrolls (the contents tree and a page's section list sit below it). Neither is in the browser version, which has
  its own back button.
  - **Store menu** at the right end of the header bar, after "Information only": a secondary button with a small
    cylinder symbol, the open store's folder name ("store-all") and a down arrow; its tooltip gives the full path.
    Below 900 px wide only the symbol and the arrow show. Not printed. Pressing it (or Enter, Space or Down arrow)
    opens a `white` menu under it with an `ink` outline: a grey "Stores" label, the open store in semibold with a
    check mark, then the other stores used lately, latest first (folder name, the full path under it in grey; the
    folder above is added where two names match), a line, and "Open store..." with "Ctrl+O" at the right. Up and
    Down move, Home and End jump, Escape closes it and returns to the button; a click elsewhere or Tab closes it.

## Still open
- App names and logos. The desktop window has an icon, drawn in code (`crates/wis-desktop/src/icon.rs`): a manual page
  (`ink` outline and header band, `grey` text lines on `paper`) with an `ink` open-ended wrench across its lower right
  corner, no Mercedes marks. Not yet a kit asset; the other tools and a logo are still open.
- Dark mode: not planned (Chad chose the light look); it can be derived from the tokens later.
- Printed layouts follow the page style directly.
- Colours the WIS pages use that are not tokens yet: the highlight for a linked step, figure or lit callout (yellow
  #E8C600 ring, the same as wire `YE`, on a #FFF6D6 tint), the blue of a shown wire's label (#0B5CAD)
  and the tint of the "Your engine" column (#EEF0EC).
- Two card looks: the wire card is dark (`ink` background), the figure callout card is light (`white` with an `ink`
  outline; the `spot-card`, also used for component codes on DXF drawings). Pick one.
- WIS markup built ahead of its styles: the page stylesheet has no rules yet for the `plain` tables and lists of the
  service-data and catalogue pages, so they show in the browser's default look.
- Some WIS controls are under `target-min`: the "Change car" button in the header, the kind chips (36 px) and the
  search boxes (36-38 px). The WIS pages' primary button has no `ink-hover` yet.
