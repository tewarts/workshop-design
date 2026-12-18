# Workshop design and framework

Shared by Chad's workshop tools: the SD2 diagnostic app (Rust + Slint) and the WIS data service
(Rust + HTML, in a browser or in its own window), and meant for more makers and information
sources later. Each tool includes this private repo (`tewarts/workshop-design`) as a git submodule, `design/` in `wis-service`.

It has two separate parts:

1. **Design kit** (the top level of this repo): the look. Rules, colours, fonts and symbols, so
   every tool looks like one program.
2. **Framework** (`framework/`): the structure. How to call an information service for vehicles,
   documents, pages and pictures, and how to build a service for another source the same way.

## Part 1: design kit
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
| `components.css` | Shared HTML components (focus ring, notice, toggle, number list, record rows, search helps, spots on a picture, spot card), every value a token. HTML tools include it as it is, after `build/workshop-tokens.css`. |
| `HANDOFF-SD2.md` | Prompt for the SD2 engineer to adopt the kit. |

### Changing the look
1. Edit `tokens.toml` (and `design-language.md` if a rule changes). Bump `version` in `tokens.toml`.
2. Run `python -I design/tools/gen_tokens.py`.
3. Check `reference.html`, commit, and update the submodule pointer in each tool.

Never edit `build/` or `reference.html` by hand. Tool-specific components (SD2's `Btn`, `Chip`, `Notice` in Slint;
WIS page CSS) stay in each tool, but take every colour, font and size from the generated tokens. Components the
rules name for more than one page (`components.css`) live here, so every HTML tool draws them the same way.

## Part 2: framework
| Path | What it is |
|---|---|
| `framework/service-contract.md` | The calling contract v1: every request and answer, with WIS's own terms as aliases. |
| `framework/agent-interface.md` | How AI assistants call any source: the MCP tools, page anchors, the text format, how to connect an assistant, source-specific extras, and how to build another tool the same way. |
| `framework/new-source-guide.md` | How to build a service for another maker or source: the parts, the rules, the steps. |

## Including it in a tool
```
git submodule add https://github.com/tewarts/workshop-design.git design
git submodule update --init      # after a fresh clone
```
