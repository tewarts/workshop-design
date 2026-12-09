# Workshop manual design kit

The shared look for Chad's workshop tools: the SD2 diagnostic app (Rust + Slint) and the WIS data service
(Rust + HTML). One set of rules, colours, fonts and symbols, so the tools stay consistent.

This folder is self-contained. It lives in `wis-service/design/` for now and is meant to move to its own private
repo, `workshop-design`, which both projects then include as a git submodule at `design/`.

## What is here
| Path | What it is |
|---|---|
| `design-language.md` | The rules: shared parts first, then SD2-only and WIS-only parts. |
| `tokens.toml` | The one source for colours, wire colours, fonts, sizes and spacing. |
| `tools/gen_tokens.py` | Turns `tokens.toml` into the files in `build/` and `reference.html`. Standard-library Python 3.11+. |
| `build/workshop-tokens.css` | Generated. CSS custom properties (`--wm-*`) and `@font-face` rules. |
| `build/theme-tokens.slint` | Generated. Slint globals `Palette`, `Fonts`, `Sizes`, `WireColours`; same names SD2 already uses. |
| `fonts/` | IBM Plex Sans, Sans Condensed and Mono, with `OFL.txt` (SIL Open Font License 1.1). |
| `icons/` | Danger, info, tool, confirmed, unconfirmed and lock symbols as SVG. |
| `reference.html` | Generated. Every shared piece on one page; open it in a browser. |

## Changing the look
1. Edit `tokens.toml` (and `design-language.md` if a rule changes). Bump `version` in `tokens.toml`.
2. Run `python -I design/tools/gen_tokens.py`.
3. Check `reference.html`, commit, and update the submodule pointer in each tool.

Never edit `build/` or `reference.html` by hand. Tool-specific components (SD2's `Btn`, `Chip`, `Notice` in Slint;
WIS page CSS) stay in each tool, but take every colour, font and size from the generated tokens.

## Including it in a tool
```
git submodule add https://github.com/tewarts/workshop-design.git design
git submodule update --init      # after a fresh clone
```
