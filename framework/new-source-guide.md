# Building a service for another information source

How to add another maker's workshop information (or another kind of source) so it looks and
answers like the WIS service. Written from how `wis-service` is built; follow it as a pattern,
not a library.

## The shape: four parts, two places they run

| Part | Job | Knows about the source? | WIS crate |
|---|---|---|---|
| reader | reads the source's own database or files, read-only | yes | `wis-tbi` |
| extractor | copies one vehicle's documents and pictures into a store | yes | `wis-extract` |
| store | one SQLite file plus a `media/` folder, copied anywhere as a pair | no | `wis-store` |
| page renderer | turns the source's page format into HTML in the design kit's look | yes (its format) | `wis-sids` |
| service | answers the calling contract over HTTP from the store | no, except names | `wis-service` |

The reader and extractor run once, on the machine that has the source installed. The store and
service run anywhere (Windows, Linux, macOS) with none of the maker's software present.

## Rules every source keeps

1. **Read-only toward the source.** Never write, lock or delete anything in the maker's install.
   Refuse anything but reads in code, not only by habit (see `wis-tbi`'s `check_select`).
2. **Our own folders only.** Scratch files go in a work folder outside the maker's install.
3. **Don't disturb the machine.** One query process at a time, batches of a few hundred.
4. **Resumable.** Record each step in the store; a rerun skips what is already there.
5. **The maker's content never goes in git.** Code in the repo, store outside it.
6. **Information only.** No licensing, activation, security access or coding/programming.
7. **Keep the maker's wording.** Restructure and filter, never invent steps, verbs or values.
   When a guess is needed (a symbol's meaning), mark it as inferred in the code.
8. **Store as the source has it, render when asked.** Keep original bodies and pictures; convert
   only what browsers can't show (WIS: fax TIFF to PNG, original kept).

## Steps for a new source

1. **Map the source.** Find how a vehicle finds its documents, how documents are numbered, what
   format pages and pictures are in. Write it down with every guess marked UNCONFIRMED.
2. **Map its words onto the contract's.** vehicle, section (two levels), kind, document id,
   picture id. Keep the source's own terms as query aliases, like WIS's `model=`, `group=`, `info=`.
3. **Write the reader and extractor.** Fill the same store tables (`vehicle`, `vehicle_part`,
   `validity`, `document`, `document_text`, `picture`, `document_picture`, `function_group`,
   `info_type`, `search`, `extract_run`). Fetch the pages the vehicle's pages link to as well,
   stored without validity.
4. **Write the page renderer.** Output only HTML that uses the design kit's classes and tokens.
   Check it against the source's own viewer page by page.
5. **Reuse the service.** If the store tables are the same, the WIS service code serves the new
   store with only names and the page renderer swapped. Keep the contract identical.
6. **Offer the agent interface.** Keep the eight MCP tools, the `vehicle` argument, the page
   anchors and the text format in `agent-interface.md` (its last section is the checklist).
   Reusing the WIS service's `mcp.rs` and `text.rs` gives you all of them.
7. **Check.** Every page loads and reads as text with no HTML left; counts match the source's own viewer for a few sections; ten
   pages compared side by side, with screenshots in the project's reports.

## The look

Take every colour, font and size from `build/workshop-tokens.css` (HTML) or
`build/theme-tokens.slint` (Slint). Tool-specific CSS stays in the tool but uses only tokens.
