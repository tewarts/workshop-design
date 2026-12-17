# Workshop information service: agent interface v1.1

How an AI assistant (a chatbot, a coding agent, any program driven by a language model) finds a
vehicle, searches and browses its documents, reads them, and pulls up the real page for the
person. Every information source offers this same interface, beside the HTTP calling contract
(`service-contract.md`), so an assistant set up once works with every make.

Status: v1.1, 2026-12-15, from the working WIS service (`tewarts/wis-service`) on a store that
holds every model in WIS. v1.1 adds `find_vehicle` (any identifying text), the `vehicle`
argument, paging and `all_models` on search and lists; everything in v1 still works.

## Three ways in

| Way | For | Where |
|---|---|---|
| **MCP** (Model Context Protocol) | chat assistants and agents that call tools | `POST /mcp` on the service, or the service started with `--mcp` on stdio |
| **OpenAPI** | agents and tools that call plain HTTP | `GET /openapi.json` describes every request in `service-contract.md` |
| **Plain text pages** | anything that reads text | `GET /documents/{id}.txt?vehicle=`: the page as structured text |

MCP is the main one. The service speaks both eras of the protocol: the stateless 2026-07-28
revision (version in each request's `_meta`, `server/discover`) and the earlier `initialize`
handshake (2025-11-25, 2025-06-18, 2025-03-26, 2024-11-05), so current and older assistants both
work. An unknown version gets error `-32022` with the list of supported ones.

## Stateless: the vehicle goes in every call

A store may hold one vehicle or every model a maker has. Nothing is remembered between calls:
every tool that depends on the vehicle takes `vehicle`: the id from `find_vehicle`, a VIN, or any
text that names one vehicle clearly ("C 55 AMG T"); text that fits several gets an error listing
them. A source may read a full VIN as more than the model (WIS: a FIN also checks documents
against its chassis number; a US VIN goes through WIS's VIN-to-FIN table), the same way its own
pages do; page links then carry the whole vehicle key. Left out, the store's default vehicle is used, which `get_vehicle` names. So HTTP
and stdio behave the same, several assistants can share one service, and a call can be retried.

## The tools

Every source offers these eight tools, with these names and arguments. A source may add tools; it
must not rename or drop these. All are read-only.

| Tool | Arguments | Returns |
|---|---|---|
| `find_vehicle` | `query` (any identifying text, see below), `include_other_kinds` (default false: cars first on equal matches), `limit` (20) | `{vehicles: [{id, name, engine, other_engines, gearbox, division, vehicle_type, family, years, matched}], total, more, best, by_series, unmatched, note}` |
| `get_vehicle` | `vehicle` | `{source, scope, vehicle: {id, name, engine, gearbox, units}, documents, kinds: [{id, name, documents}], page, extras}` |
| `search` | `query`, `vehicle`, `all_models` (false), `limit` (10, max 50), `offset` | `{vehicle, scope, hits: [{id, title, kind, section, snippet, url}], more, next_offset}`; every word must appear, title matches first |
| `list_sections` | `vehicle`, `section`, `expand`, `all_models` | main sections with counts; with `section: "15"` its sub-sections; `expand` gives the whole tree |
| `list_documents` | `vehicle`, `section` (`15` or `15.10`), `kind`, `title` (words), `all_models`, `limit` (50, max 200), `offset` | `{vehicle, total, offset, documents: [{id, title, kind, section, url}], next_offset}` |
| `read_document` | `number`, `vehicle`, `all_models` (false), `offset` | the page as text: `Page: <url>`, a `Vehicle:` line saying how the page fits it, then the page; long pages in parts of about 24,000 characters |
| `open_page` | `number`, `vehicle`, `step`, `phase` (`remove` / `install`), `figure`, `open_in_browser` | the page link for the vehicle, at the step or figure, as text and a `resource_link`; with `open_in_browser`, also opens it in the browser on the computer running the service |
| `get_picture` | `number` (or the figure link) | photos and drawings as an image; diagrams (SVG, DXF) and pictures over 1.5 MB as a link |

### Finding the vehicle

`find_vehicle` takes whatever the person has, alone or mixed:

| Query | Read as | Example (WIS 04/20) |
|---|---|---|
| full VIN | maker code + model number (places 4 to 9), steering and plant checked against what the source lists | `WDB2030761F123456` gives 203.076 C 55 AMG, "steering/plant 1F as WIS lists it" |
| partial VIN | maker code + (part of) the model number | `WDB203076`, `WDD212077` |
| model number | any form; three digits is a series | `203.076`, `203076`, `203` (65 models) |
| engine, gearbox or unit code | the units the source lists for each model | `113.988` (4 models), `722.636` (17) |
| names | model, type and family names as the source writes them | `C 55 AMG`, `C-Class`, `Actros`, `Unimog`, `ML350` |
| chassis designation | letter + series (our rule) | `W203`, `S211` |
| fuel, body words | our alias list mapped onto the source's codes and words | `diesel`, `estate`, `sedan` |
| year | within the dates the source's validity rows give for the model (a soft check) | `C55 2005` |

Every hit says which part of the query matched which field and where that came from (`source`:
the source's own data, or our alias list). Hits are ranked by how many parts matched, then how
well, then (unless `include_other_kinds`) passenger cars first. Broad queries ("Sprinter", 234
models) also get `by_series`: the series and family names the hits fall in, so the agent can ask
one question and narrow down. `best` is set when one vehicle is clearly meant (a VIN, a model
number, or a single match). A US-style VIN without the model number gets a `note` saying what to
ask for instead. Parts nothing matched come back in `unmatched`. Answers take a few ms (VIN, name)
to about 20 ms (engine or gearbox code) on a store of every model.

Aliases we write ourselves (everyday names the source doesn't use, the meaning of its fuel codes)
live in their own file, apart from the source's text, and are labelled as ours in every result
(WIS: `crates/wis-service/src/vehicle-aliases.tsv`). The source's own names come first.

`search` with a document number as the query returns that document. `search` without
`all_models` looks only at the vehicle's documents; when nothing matches there but other models'
documents do, the answer says so. With `all_models`, each hit says how it fits the vehicle
(`fit`).

### Sizes

Answers are kept small enough for a model's context: lists and search page with `limit` and
`offset` and say where the next page starts; the contents come one level at a time unless
`expand` is set; long documents come in parts, each ending with the offset to ask for next.
Results are compact JSON (as text, and as `structuredContent`), or plain text for pages.

### Errors

A tool that fails returns a normal result with `isError: true` and a sentence the model can act
on, never a stack trace:

- unknown vehicle: "No vehicle 999.999 in this store. Use find_vehicle to look it up ...";
- unknown document: the nearest existing numbers with their titles, and "Use search ...";
- unknown kind: the kinds the vehicle has, with their names;
- a step or figure the page doesn't have: the places it can open at ("remove step 1; install step
  1; figure 1").

Unknown tool names are protocol errors (`-32602`) that list the tools.

## Rules for what agents get

1. **The source's wording, unchanged.** `read_document` is the same content the person sees:
   steps, notes, warnings, torques and tables in the maker's words, with its document numbers.
   No summarising in the service.
2. **Always citable.** Every hit, list entry and page carries the document number and its page
   URL. The server's instructions tell the assistant to quote, cite the number and give the link.
3. **Filtered to the vehicle, unless asked.** As on the page: documents and content for other
   models are left out; `all_models: true` shows them, and each such page says it is not listed
   for the vehicle.
4. **Pull up, don't paraphrase, when the person needs to see it.** Figures, wiring diagrams and
   long procedures are for `open_page`; the assistant gives the link or opens it.
5. **Information only.** No tool changes anything, on the vehicle or in the source.
6. **Fast.** A tool call answers in well under a second on a store of every model (searching all
   models for a very common word may take about half a second). Seconds are a bug.

## Page links and anchors

Links the interface hands out are `/documents/{id}.html?car={vehicle}`, so the page opens for that
vehicle; opening one also makes it the browser's chosen vehicle, so links on the page stay with
it. Links inside `read_document` text carry the same `?car=`.

| Anchor | Points at |
|---|---|
| `#step-N` | step N on a page with one list of steps: the number the source gives the step where it numbers them, else its position |
| `#remove-N`, `#install-N` | step N of the Remove list (numbered like `#step-N`) or the Install list (by position) on "Remove, install" pages |
| `#figN` | figure N |

Opening a page at an anchor opens any collapsed section holding it, scrolls to it and highlights
it. `open_page` only hands out anchors the page has.

## Text format

`/documents/{id}.txt` and `read_document` give Markdown-like text:

- `Page: <url>` first (and, from `read_document`, `Vehicle: <name> <id> (engine ...): <fit>`),
  then the number and date, then `# Title`.
- The page's validity lines as `Engine | 113 in MODEL 203 ...` rows.
- `## Heading` for sections, numbered lists for steps, `- ` for bullets.
- Notes start `Note:`, warnings `DANGER:`, special tools `Special tool:`.
- Tables as rows of `cell | cell`.
- Figures as `[Figure N: label](url)`; links to other documents as `text (url)`.
- Wiring diagrams as `[wiring diagram: open the page to see it]`; component names and links on
  drawings are not in the text.
- Pictogram icons are left out (the words beside them say the same); the caution mark reads
  `Important:`.
- Label and value rows (`<dl>`) as `Label: value`, one per line.
- WIS: the page ends with `## From WIS's records` when WIS has a record for it: `Last edited:`,
  `Change note:`, `Only with code:`, `Not with code:`, then the related documents as a list.

## How to call this tool (WIS)

**Desktop assistant on the same computer (stdio).** Add the service as an MCP server that runs:

```
wis-service --store <path to store> --mcp
```

For Claude Desktop that is an entry in `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "workshop-manual": {
      "command": "C:\\path\\to\\wis-service.exe",
      "args": ["--store", "C:\\Users\\<you>\\wis-data\\store-all", "--mcp", "--no-open"]
    }
  }
}
```

While it runs this way, the program also serves the pages on `127.0.0.1:8730` (only on this
computer), so the links it hands out open. If another copy is already serving on that port, the
links point to that one. It works alongside the desktop window (`wis-desktop`), which opens no
port of its own.

**Assistant that connects over HTTP.** Point it at `http://127.0.0.1:<port>/mcp` while
`wis-service` runs, or while the desktop window runs with `--serve [PORT]` (Streamable HTTP; one
JSON-RPC message or batch per POST, answered as JSON; notifications get 202). Requests from web
pages on other sites are refused (only local `Origin`s are accepted).

**A typical session.**

1. `find_vehicle {query: "WDB2030761F123456"}` gives `best: "203.076"`, C 55 AMG, matched by VIN.
   ("C55 2005" gives the sedan and the estate, 203.076 and 203.276, to ask about.)
2. `search {query: "camshaft Hall sensor", vehicle: "203.076"}` gives AR15.10-P-2000A first.
3. `read_document {number: "AR15.10-P-2000A", vehicle: "203.076"}`: the steps, the O-ring note
   and the 8 Nm torque, in WIS's words, with the page link.
4. `open_page {number: "AR15.10-P-2000A", vehicle: "203.076", step: 1, phase: "install"}` gives
   `.../documents/AR15.10-P-2000A.html?car=203.076#install-1` to hand to the person.

Browsing instead of searching: `list_sections` (main sections), `list_sections {section: "15"}`,
then `list_documents {section: "15.10", kind: "AR"}`.

**A Rust program, with no server at all.** Depend on the `wis-service` crate as a library
(`wis_service`): `App::open(store, base)`, then `App::respond` for any page or JSON address, or the
lookups directly (`find_models`, `search`, `doc`, `operations`, `diagram`), or `mcp::handle` for one
JSON-RPC message. One `App` per thread. A scan tool such as SD2 could use it this way; none does yet.

**Phone or web chat.** The service listens only on the computer it runs on. Reaching it from a
phone or a web chatbot needs a secure tunnel or hosting, which is a separate decision (access
control, and keeping the maker's content off public hosts). Not done.

## Source-specific extras

A source can offer more than documents. Such tools are added beside the eight, named for what they
give, take `vehicle` like the others, and keep the source's wording and numbers unchanged,
citable and filtered to the vehicle.

WIS offers four:

| Tool | Arguments | Gives |
|---|---|---|
| `service_data` | `vehicle` | WIS's ASSYST service data: `engine_oil` (capacity per engine of the series, `this_engine` marks the vehicle's), `service_interval`, `first_service`, `approved_oil_sheets` (with WIS document numbers and page links), and `wis_notices` |
| `labour_times` | `query` (operation number such as `42-1505`, or words such as `brake fluid`), `group` (ASRA group, `42`), `vehicle`, `limit` (50, max 500) | ASRA operations for the vehicle: group, number, WIS text, kind, time in WIS work units and in hours (1 WU = 5 minutes, from the WIS ASRA help; the regional flat-rate formulas are not applied) |
| `damage_codes` | `query` (fault location number or words), or `location` (book-number from a list), `limit` (50, max 300) | fault locations `{location, book, book_title, number, name}`; for one location its `fault_types`, `repair_types` and `warranty_types`, names as WIS gives them |
| `tool_catalogue` | `code` (as WIS writes it, `E_15/54_02.0`; left out: the codes with entries) | products from archived copies of GOTIS, Daimler's old equipment catalogue: name, suppliers, type / article / price rows, headed parts, date saved. Not from WIS, German as saved; every answer says so (`source`, `notice`) and gives no archive links |

They are always listed; on a store without the data they say so. `get_vehicle`'s `extras` lists
those the store has data for: `[{tool, gives}]`.

WIS adds to the core tools:

- `get_vehicle`: `wis_notices: [{text, warning}]` (WIS's notices for the model, to quote), for a
  FIN `vehicle.fin` and `vehicle.option_codes: [{code, name}]` (the option codes WIS lists for
  that one vehicle; empty when it lists none), and `resolved` saying how a FIN or US VIN was read.
- `find_vehicle`: a US VIN is turned into WIS's FIN prefix first (`vin_to_fin: [{vin,
  fin_prefix, model, source, note}]`); it asks for the model number only when WIS's table has no
  row for it. With a FIN in the query, `note_fin` says to pass the FIN itself as `vehicle`.
- `search`: `wis_helps: {synonyms, keyword_index: [{keyword, section, section_name}]}`, other
  words WIS's synonym list uses and the sections its keyword index files the query under
  (passenger cars); with no hits they follow the "no hits" text as sentences.
- `read_document`: the record at the end, as above.

Option codes are shown, never used to narrow a vehicle's documents. DXF component names and
links on drawings are not text and stay on the page. Details in the WIS repo,
`docs/design/wis-extras.md`.

## Building another tool on the same structure

For a new source (another maker, or another kind of information):

1. **Find vehicles by what people have.** Index the source's own identifying data (VIN maker
   codes, model numbers, unit codes, names, family names, dates) and keep any aliases of your own
   in a separate, labelled file; say in every hit what matched and from where.
2. **Keep the words.** vehicle, section, kind, document, picture, as in `service-contract.md`;
   the source's own terms go in as aliases and in the tool descriptions, never as tool names.
3. **Keep the eight tools, their names, arguments and answer shapes.** Change only the server
   name, title and instructions text (which name the source and, for a store of many vehicles,
   say to call `find_vehicle` first). The WIS service's `mcp.rs` works on the contract's words;
   it calls the service's own functions for finding vehicles, the vehicle's document set, search,
   contents and pages.
4. **Give the pages the anchors above** and serve `/documents/{id}.txt` with the text format above
   (the WIS service's `text.rs` turns any page in the design kit's markup into it).
5. **Make the vehicle filter cheap.** Work a vehicle's document set out once and keep it;
   search, lists and contents then filter on it. Rank search within the vehicle's documents, not
   all documents then filter (on a store of every model the best 100 overall often hold none for
   the vehicle).
6. **Check on the biggest store**, with a real MCP session over HTTP and over stdio: initialize,
   tools/list, every tool, and the errors above; every call under a second; every document
   reads as text with no HTML left; `open_page` lands on a step and a figure.
