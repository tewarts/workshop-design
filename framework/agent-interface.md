# Workshop information service: agent interface v1

How an AI assistant (a chatbot, a coding agent, any program driven by a language model) finds,
reads and pulls up workshop pages. Every information source offers this same interface, beside
the HTTP calling contract (`service-contract.md`), so an assistant set up once works with every
make.

Status: v1, written 2026-12-09 from the working WIS service (`tewarts/wis-service`).

## Three ways in

| Way | For | Where |
|---|---|---|
| **MCP** (Model Context Protocol) | chat assistants and agents that call tools | `POST /mcp` on the service, or the service started with `--mcp` on stdio |
| **OpenAPI** | agents and tools that call plain HTTP | `GET /openapi.json` describes every request in `service-contract.md` |
| **Plain text pages** | anything that reads text | `GET /documents/{id}.txt`: the page as structured text |

MCP is the main one. The service speaks both eras of the protocol: the stateless 2026-07-28
revision (version and capabilities in each request's `_meta`, `server/discover`) and the earlier
`initialize` handshake (2025-11-25, 2025-06-18, 2025-03-26, 2024-11-05), so current and older
assistants both work.

## The tools

Every source offers these seven tools, with these names and arguments. A source may add tools;
it must not rename or drop these. All are read-only.

| Tool | Arguments | Returns |
|---|---|---|
| `get_vehicle` | none | the vehicle, its engine and gearbox, document counts, and the list of document kinds |
| `search` | `query`, `limit` (default 20) | hits: `{id, title, kind, snippet, url}`; every word must appear, title matches first |
| `list_sections` | none | the contents: sections and sub-sections with document counts |
| `list_documents` | `section`, `kind`, `limit` (default 100) | `{total, documents: [{id, title, kind, section}]}` for the vehicle |
| `read_document` | `number`, `all_models` (default false) | the page as text, starting `Page: <url>` |
| `open_page` | `number`, `step`, `phase` (`remove` / `install`), `figure`, `open_in_browser` | the page link, at the step or figure if given, as text and a `resource_link`; with `open_in_browser`, also opens it in the browser on the computer running the service |
| `get_picture` | `number` | photos and drawings as an image; large diagrams (SVG) as a link |

A tool that fails (unknown document, missing argument) returns a normal result with
`isError: true` and a sentence the model can act on ("No document XX. Use search to find the
right number."). Unknown tool names are protocol errors.

## Rules for what agents get

1. **The source's wording, unchanged.** `read_document` is the same content the person sees:
   steps, notes, warnings, torques and tables in the maker's words. No summarising in the service.
2. **Always citable.** Every answer carries the document number and its page URL. The server's
   instructions tell the assistant to quote, cite the number and give the link.
3. **Filtered to the car, unless asked.** As on the page: content for other models is left out;
   `all_models: true` shows it. A document not listed for the car says so.
4. **Pull up, don't paraphrase, when the person needs to see it.** Figures, wiring diagrams and
   long procedures are for `open_page`; the assistant gives the link or opens it.
5. **Information only.** No tool changes anything, on the car or in the source.

## Page anchors

`open_page` and links use these anchors, which every source's pages must have:

| Anchor | Points at |
|---|---|
| `#step-N` | step N on a page with one list of steps: the number the source gives the step where it numbers them, else its position |
| `#remove-N`, `#install-N` | step N of the Remove list (numbered like `#step-N`) or the Install list (by position) on "Remove, install" pages |
| `#figN` | figure N |

Opening a page at an anchor opens any collapsed section holding it, scrolls to it and highlights it.

## Text format

`/documents/{id}.txt` and `read_document` give Markdown-like text:

- `Page: <url>` first, then the number and date, then `# Title`.
- `## Heading` for sections, numbered lists for steps, `- ` for bullets.
- Notes start `Note:`, warnings `DANGER:`, special tools `Special tool:`.
- Tables as rows of `cell | cell`.
- Figures as `[Figure N: label](url)`; links to other documents as `text (url)`.
- Wiring diagrams as `[wiring diagram: open the page to see it]`.

## Connecting an assistant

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
      "args": ["--store", "C:\\Users\\<you>\\wis-data\\store", "--mcp"]
    }
  }
}
```

The service also serves the pages while it runs, so the links it hands out open. If another copy
is already serving on the port, it uses that one.

**Assistant that connects over HTTP.** Point it at `http://127.0.0.1:<port>/mcp` while the service
runs. Requests from web pages on other sites are refused (only local `Origin`s are accepted).

**Phone or web chat.** The service listens only on the computer it runs on. Reaching it from a
phone or a web chatbot needs a secure tunnel or hosting, which is a separate decision (access
control, and keeping the maker's content off public hosts).

## For a new source

Reuse the WIS service's `mcp.rs` and `text.rs`: they work on the contract's words, not WIS's.
Give the source's pages the anchors above, keep the seven tools and their arguments, and change
only the server name, title and instructions text. Then check: every document reads as text with
no HTML left in it, and `open_page` lands on a step and a figure.
