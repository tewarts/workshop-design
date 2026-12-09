# Workshop information service: calling contract v1

Every information source (Mercedes WIS today, other makers later) is served by its own small
program that answers the same HTTP requests. A scan tool, a UI or another program talks only to
this contract and never to the source's own database. The first implementation is `wis-service`
(repo `tewarts/wis-service`).

Status: v1, written 2026-12-09 from the working WIS service. Anything marked *WIS alias* is
accepted by the WIS service only.

## Basics

- The service runs on the same machine, at `http://127.0.0.1:<port>/`. WIS uses port **8730**.
- Only `GET`, except `POST /mcp` for AI assistants (`agent-interface.md`). Paths ending in `.html`
  return a page in the Workshop manual look (design kit in this repo); `.txt` returns the page as
  plain text. Every other path returns JSON (UTF-8). `GET /openapi.json` describes all of this.
- Errors: JSON `{"error": "..."}` with status 404 (not found), 405 (not GET) or 500.
- Identifiers are strings chosen by the source. Clients must not take them apart, except where
  this document says how.
- One store serves one vehicle and its parts (engine, gearbox). A later version may hold several.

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
| `GET /about` | `{source: {name, release, language}, vehicle: {id, name, engine, gearbox}, counts: {...}}` |
| `GET /vehicles?q=203076` | `[{id, kind, name}]`; `q` matches the id (dots ignored) or the name |
| `GET /vehicles/{id}` | `{id, kind, name, parts: [{id, kind, name}]}`; `203076` and `203.076` both work |
| `GET /sections` | `[{id: "14", name, documents, children: [{id: "14.30", name, documents}]}]`, only sections with documents for the vehicle |
| `GET /kinds` | `[{id: "ar", name, documents}]` |
| `GET /documents?vehicle=&section=&kind=` | `[{id, title, kind, section}]`. All filters optional. Without `vehicle`, only documents listed for the store's vehicle; add `linked=1` to include documents its pages link to |
| `GET /documents/{id}` | `{id, title, kind, kind_name, section, hazard_level, version, applies_to: [vehicle ids], has_text, pictures: [{id, class, url}], links: [document ids], page}` |
| `GET /documents/{id}.html` | the page; `?all=1` shows it without filtering to the vehicle. Anchors `#step-N`, `#remove-N`, `#install-N`, `#figN` open it at a step or figure |
| `GET /documents/{id}.txt` | the page as structured text for agents, wording unchanged, starting `Page: <url>` (`text/markdown`) |
| `GET /pictures/{id}` | the picture file (PNG, JPEG, SVG); an extension after the id is ignored |
| `GET /search?q=` | `[{id, title, kind, snippet}]`, at most 100, title matches first; every word must appear |
| `GET /search.html?q=` | the search page |
| `GET /sections/{id}.html`, `GET /` | contents pages |
| `GET /openapi.json` | OpenAPI 3.1 description of these requests |
| `POST /mcp` | the agent interface (Model Context Protocol); see `agent-interface.md` |

*WIS aliases:* `model=` for `vehicle=`, `group=` for `section=`, `info=` for `kind=`; `info=` also
takes WIS's numeric info type code.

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
