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
| Secondary button | White with ink outline. |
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
- **Car first.** The user picks a car (VIN, or model, engine and gearbox) or "Browse all models". The car sits in the
  header with a "Change" button. Everything is filtered to that car.
- **Applies to** is one line, "✓ Applies to your car", with the full validity behind "Show all models".
  A page reached that does not fit the car shows a grey `row-note` banner "Not listed for your car" and is shown in full.
- **Torque and test tables** show only the car's engine column, headed "Your engine 113.988"; other engines go behind
  an "Other engines" toggle. Repeated blocks of the same table are merged.
- **References** (notes, special tools) are a compact "Before you start" list of reference rows; notes only for other
  models collapse under "N notes for other models". Danger notices stay full callouts.
- **Wiring diagrams**: wires drawn in their real colours from the printed labels (`[wire]` tokens). The drawing keeps the
  short code ("0.75 RD/WH"); hover or tap gives it in words ("0.75 mm², red with white stripe") plus, where known, what the
  wire carries (power, ground, bus) and where it goes. Anything inferred says "inferred". A colour legend sits above the
  diagram. White wires get a grey edge so they show on white.
- **Figures**: shown with their legend underneath. Planned for later (not in the first build): hover a callout in the figure to reveal its legend label, found by text recognition at extraction time and marked best effort. No zoom or pan.

## Still open
- App names and logos.
- Dark mode: not planned (Chad chose the light look); it can be derived from the tokens later.
- Printed layouts follow the page style directly.
