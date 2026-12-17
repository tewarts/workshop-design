# Workshop information service: calling contract v1

Every information source (Mercedes WIS today, other makers later) is served by its own small
program that answers the same HTTP requests. A scan tool, a UI or another program talks only to
this contract and never to the source's own database. The first implementation is `wis-service`
(repo `tewarts/wis-service`).

Status: v1, written 2026-12-09 from the working WIS service; additions of 2026-12-15 (any vehicle
in a store of every model, `vehicle=` on every request, search scope) are marked *v1.1*. Anything
marked *WIS alias* is accepted by the WIS service only.

## Basics

- The service runs on the same machine, at `http://127.0.0.1:<port>/`. WIS uses port **8730**.
  The WIS desktop window (`wis-desktop`) answers the same requests inside itself with no port;
  it serves them on 127.0.0.1 only when started with `--serve [PORT]`. A Rust program can also
  call them in-process through the `wis_service` library (`App::respond`).
- Only `GET`, except `POST /mcp` for AI assistants (`agent-interface.md`). Paths ending in `.html`
  return a page in the Workshop manual look (design kit in this repo); `.txt` returns the page as
  plain text. Every other path returns JSON (UTF-8). `GET /openapi.json` describes all of this.
- Errors: JSON `{"error": "..."}` with status 404 (not found), 405 (not GET) or 500.
- Identifiers are strings chosen by the source. Clients must not take them apart, except where
  this document says how.
- A store serves one vehicle and its parts (engine, gearbox), or every model of a source (WIS:
  `wis-extract --all`). *v1.1:* every request takes `vehicle=` (model id or VIN; aliases `car=`,
  `model=`) and answers for that vehicle; without it, the store's default vehicle is used (in a
  browser, the one chosen in the app). Never one global state: two callers can ask about two
  vehicles at once.

## Words

| Word | Meaning | In WIS |
|---|---|---|
| vehicle | a model, or one of its parts (`kind`: `vehicle`, `engine`, `gearbox`) | model 203.076, engine 113.988, gearbox 722.636 |
| section | where a document sits in the source's table of contents; two levels, `main` and `main.sub` | function group 14, subgroup 14.30 |
| kind | what sort of document it is | info type `ar` (repair), `gf` (function), `pe` (wiring) ... |
| document | one page of information, with an `id` | document number `AR14.30-P-7251A` |
| picture | a drawing, photo or diagram a document shows | picture number `p1430024606` |

## Requests

| Request | Answer |
|---|---|
| `GET /about` | `{source: {name, release, language}, scope, vehicle: {id, name, engine, gearbox, documents}, counts: {...}}` |
| `GET /vehicles?q=203076` | `[{id, kind, name}]`; `q` matches the id (dots ignored), the name, or a VIN. *v1.1*, store of every model: `q` is any identifying text (VIN or part of one, model or unit code, names, chassis designation, fuel, year; see `agent-interface.md`), each hit with `engine`, `division`, `family`, `years` and `matched` (what matched, and whether from the source or our aliases); at most 200 |
| `GET /vehicles/{id}` | `{id, kind, name, parts: [{id, kind, ...}]}`; `203076`, `203.076` and a VIN all work |
| `GET /sections` | `[{id: "14", name, documents, children: [{id: "14.30", name, documents}]}]`, only sections with documents for the vehicle |
| `GET /kinds` | `[{id: "ar", name, documents}]` |
| `GET /documents?vehicle=&section=&kind=` | `[{id, title, kind, section}]`. All filters optional. Without `vehicle`, only documents listed for the store's vehicle; add `linked=1` to include documents its pages link to |
| `GET /documents/{id}` | `{id, title, kind, kind_name, section, hazard_level, version, applies_to: [vehicle ids], has_text, pictures: [{id, class, url}], links: [document ids], page}` |
| `GET /documents/{id}.html` | the page; `?all=1` shows it without filtering to the vehicle; `?car=` opens it for that vehicle and makes it the browser's vehicle. Anchors `#step-N`, `#remove-N`, `#install-N`, `#figN` open it at a step or figure |
| `GET /documents/{id}.txt` | the page as structured text for agents, wording unchanged, starting `Page: <url>` (`text/markdown`) |
| `GET /pictures/{id}` | the picture file (PNG, JPEG, SVG); an extension after the id is ignored |
| `GET /search?q=` | `[{id, title, kind, section, snippet, for_car}]`, at most `limit` (default and most 100), title matches first; every word must appear. The vehicle's documents first (`for_car: true`), then others. `all=1`: one ranking by relevance alone over every document, no vehicle favoured (the search page does the same when browsing all models) |
| `GET /search.html?q=` | the search page |
| `GET /sections/{id}.html`, `GET /` | contents pages |
| `GET /openapi.json` | OpenAPI 3.1 description of these requests |
| `POST /mcp` | the agent interface (Model Context Protocol); see `agent-interface.md` |

*WIS aliases:* `model=` for `vehicle=`, `group=` for `section=`, `info=` for `kind=`; `info=` also
takes WIS's numeric info type code.

*WIS additions (2026-12-17),* not part of the contract other sources must follow:

- `vehicle=` / `car=` also take a FIN: on a store of every model the vehicle is then that one
  vehicle, and its documents are also checked against the FIN's plant letter, chassis number and
  maker code, as WIS does. A US-style VIN is turned into the model through WIS's VIN-to-FIN table.
  `GET /about` adds `vehicle.fin` (or null) and `vehicle.listed_by_wis`.
- `GET /vehicles/{id}` adds `wis_notices: [{text, warning}]` (WIS's notices for the model) and,
  for a FIN WIS lists, `option_codes: [{code, name}]`.
- `GET /documents/{id}` adds `wis_record: {last_edited, change_note, only_with_codes: [{code,
  name}], not_with_codes, related: [{number, title}]}`.
- `GET /service` gives the vehicle's service data: `{series, engine, engine_oil: [...],
  service_interval: [...], first_service: [...], approved_oil_sheets: [...]}`;
  `GET /service.html` is its page.
- `GET /tools.html` lists the tool codes with an entry in the archived GOTIS catalogue;
  `?code=` shows one code's products (German, as archived, labelled not from WIS).

`/openapi.json` does not list these yet.

`applies_to` empty means the source does not list the document for this vehicle: it is in the
store only because a listed page links to it. Its page says "Not listed for your car".

## Pages

Pages follow `design-language.md` in this repo: car-first (filtered to the vehicle, with "Show
all models" behind a toggle), the source's own wording kept, nothing invented. Links between
pages are `/documents/{id}.html`; pictures are `/pictures/{id}.{ext}`; styles are `/style.css`
and fonts `/fonts/{file}`, all served by the same service, so a page works offline.

## Versioning

Adding fields or requests is allowed within v1; clients ignore fields they don't know. Renaming
or removing anything makes v2, and the service then answers both for a while.
