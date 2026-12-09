# Handoff prompt: adopt the shared design kit in SD2

Paste everything below the line into the SD2 project's engineer session.

---

Chad wants his workshop tools to share one look. The WIS data service project (repo `tewarts/wis-service`) has built a
shared design kit from SD2's own "Workshop manual" design language v1. Your job is to adopt it in SD2 so the two tools
can't drift apart. Chad has said not to move or delete SD2's existing design files without his OK, so work on a
branch, keep SD2 building at every step, and show him the result before anything replaces the current files.

**Where the kit is.** It's in the `design/` folder of `tewarts/wis-service`, and is planned to move to its own private
repo, `tewarts/workshop-design`. If that repo exists, use it. If it doesn't, ask Chad whether to create it rather than
copying files by hand. The kit holds:
- `design-language.md`: v1.1 of the rules. SD2's v1 is carried over unchanged in the "SD2 diagnostic app" section; the
  shared parts are generalized, and a WIS section is added.
- `tokens.toml`: the single source for colours, fonts, sizes and spacing.
- `tools/gen_tokens.py`: generates `build/theme-tokens.slint` and `build/workshop-tokens.css` from it.
- `build/theme-tokens.slint`: Slint globals `Palette`, `Fonts`, `Sizes` and `WireColours`. `Palette` has every colour
  name SD2's `ui/theme.slint` uses today (`paper`, `white`, `ink`, `grey`, `hairline`, `hairline-light`, `row-note`,
  `left-bank`, `right-bank`, `change-red`), with the same values, plus `ink-hover`, `red` and `red-hover-tint`. It
  imports the fonts from `../fonts/`.
- `fonts/`: the same five IBM Plex files SD2 embeds, plus `OFL.txt`.
- `icons/`: SVG symbols (danger, info, tool, confirmed, unconfirmed, lock). The confirmed/unconfirmed marks and the lock
  match SD2's `Mark` and `ChangeButton` drawings.
- `reference.html`: every shared piece on one page.

**What to do**
1. **Read and compare.** Read the kit's `design-language.md` and compare it with SD2's `docs/design-language-v1.md`.
   Report any rule that changed in meaning for SD2. There should be none: only wording was generalized, and the
   hex values match.
2. **Include the kit.** Once `workshop-design` exists, add it as a git submodule at `code/design/`, or another place that
   suits the workspace. SD2 is cross-built from Linux to `x86_64-pc-windows-gnu`, so make sure the build checks out the
   submodule there.
3. **Take tokens from the kit.** In `code/crates/sd2-suite/ui/theme.slint`, remove the local `Palette` and `Fonts`
   globals and the five font `import` lines. Instead, import `Palette` and `Fonts` (and `Sizes` if useful) from the kit's
   `build/theme-tokens.slint`, and re-export them so the other `.slint` files keep working unchanged. Keep SD2's own
   components (`Mark`, `FaultMark`, `BankSwatch`, `Btn`, `Chip`, `ChangeButton`, `Notice`, `MarksLegend`, `BankTitle`,
   `Rule`, `ColumnHead`, `SectionHeading`) in SD2, but have them read colours only from `Palette`. Replace any
   hard-coded hex values in them with tokens: `#323A42` becomes `Palette.ink-hover`, and `#FBEFF1` becomes
   `Palette.red-hover-tint`.
4. **Fonts.** Point font embedding (`build.rs` and the Slint imports) at the kit's `fonts/`. Leave SD2's own `fonts/`
   copy in place until Chad agrees to remove it.
5. **Docs.** Don't delete `docs/design-language-v1.md`. Add a line at its top saying the shared master copy is now the
   kit's `design-language.md`, and that SD2 changes to the look go there.
6. **Verify.** Build for Windows and run the app. Take before and after screenshots of the main screens and confirm they
   match pixel for pixel, or explain every difference. Write a short builder report in `docs/reports/` as usual.
7. **Ask Chad** before removing SD2's duplicate `fonts/` folder, or making anything else that deletes or moves existing
   files.

**From now on.** Any change to colours, fonts, sizes or shared symbols goes into the kit's `tokens.toml` or
`design-language.md`, followed by a run of `gen_tokens.py`. Never edit the kit's `build/` files by hand. Tell Chad when
a kit change affects the WIS tool too.
