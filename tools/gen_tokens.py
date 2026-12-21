"""Generate the CSS and Slint token files from design/tokens.toml.

Usage (from anywhere):  python -I design/tools/gen_tokens.py
Writes design/build/workshop-tokens.css and design/build/theme-tokens.slint.
Standard library only (tomllib), so it runs on any machine with Python 3.11+.
"""
import pathlib
import tomllib

ROOT = pathlib.Path(__file__).resolve().parent.parent
HEADER = 'Generated from design/tokens.toml by design/tools/gen_tokens.py. Do not edit by hand.'

# Names SD2's theme.slint already uses, kept so SD2 can switch to this file without renames.
SLINT_ALIASES = {'change-red': 'red'}


def css(t):
    f = t['font-files']
    out = [f'/* {HEADER} Version {t["version"]}. */']
    # Real bold and italic faces, so browsers don't draw slanted or thickened copies of the
    # regular face. Slint tools (below) load only the upright faces they use.
    faces = [('sans', 'sans-regular', 400, 'normal'), ('sans', 'sans-semibold', 600, 'normal'),
             ('sans', 'sans-italic', 400, 'italic'),
             ('condensed', 'condensed-regular', 400, 'normal'), ('condensed', 'condensed-semibold', 600, 'normal'),
             ('mono', 'mono-regular', 400, 'normal'), ('mono', 'mono-semibold', 600, 'normal'),
             ('mono', 'mono-italic', 400, 'italic')]
    for fam, key, weight, style in faces:
        out.append(f"@font-face{{font-family:'{t['font'][fam]}';src:url(../fonts/{f[key]});"
                   f"font-weight:{weight};" + (f"font-style:{style};" if style != 'normal' else '') + "font-display:swap}")
    out.append(':root{')
    for k, v in t['colour'].items():
        out.append(f'  --wm-{k}:{v};')
    for k, v in t['font'].items():
        out.append(f"  --wm-font-{k}:'{v}',system-ui,sans-serif;" if k != 'mono'
                   else f"  --wm-font-{k}:'{v}',ui-monospace,monospace;")
    for k, v in t['size'].items():
        out.append(f'  --wm-{k}:{v}px;')
    for k, v in t['space'].items():
        out.append(f'  --wm-space-{k}:{v}px;')
    for k, v in t['wire'].items():
        out.append(f'  --wm-wire-{k.lower()}:{v["hex"]};')
    out.append('}')
    return '\n'.join(out) + '\n'


def slint(t):
    f = t['font-files']
    out = [f'// {HEADER} Version {t["version"]}.', '']
    for key in ('sans-regular', 'sans-semibold', 'condensed-regular', 'condensed-semibold', 'mono-regular'):
        out.append(f'import "../fonts/{f[key]}";')
    out += ['', 'export global Palette {']
    for k, v in t['colour'].items():
        out.append(f'    out property <color> {k}: {v};')
    for alias, src in SLINT_ALIASES.items():
        out.append(f'    out property <color> {alias}: {t["colour"][src]};  // alias of {src}')
    out += ['}', '', 'export global Fonts {']
    for k, v in t['font'].items():
        out.append(f'    out property <string> {k}: "{v}";')
    out += ['}', '', 'export global Sizes {']
    for k, v in t['size'].items():
        out.append(f'    out property <length> {k}: {v}px;')
    for k, v in t['space'].items():
        out.append(f'    out property <length> space-{k}: {v}px;')
    out += ['}', '', 'export global WireColours {']
    for k, v in t['wire'].items():
        out.append(f'    out property <color> {k.lower()}: {v["hex"]};  // {v["name"]}')
    out.append('}')
    return '\n'.join(out) + '\n'


def reference(t):
    """design/reference.html: every shared piece on one page, drawn from the generated CSS."""
    sw = ''.join(f'<li><span class="sw" style="background:var(--wm-{k})"></span><b>{k}</b><span class="code">{v}</span></li>'
                 for k, v in t['colour'].items())
    wires = ''.join(f'<li><span class="wire" style="background:{v["hex"]}"></span><b>{k}</b> {v["name"]}</li>'
                    for k, v in t['wire'].items())
    icons = ''.join(f'<li><img src="icons/{n}.svg" alt=""> {n}</li>'
                    for n in ('danger', 'info', 'tool', 'confirmed', 'unconfirmed', 'lock'))
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Workshop manual design kit</title>
<link rel="stylesheet" href="build/workshop-tokens.css">
<link rel="stylesheet" href="components.css">
<style>
body{{margin:0;background:var(--wm-paper);color:var(--wm-ink);font:400 var(--wm-body)/1.5 var(--wm-font-sans);font-variant-numeric:tabular-nums}}
.bar{{background:var(--wm-white);border-bottom:1px solid var(--wm-ink);display:flex;align-items:center;gap:24px;padding:0 24px;height:56px}}
.bar b{{font:600 16px var(--wm-font-condensed)}}
.badge{{margin-left:auto;font:600 12.5px var(--wm-font-condensed);border:1.25px solid var(--wm-ink);border-radius:var(--wm-radius);padding:3px 8px}}
main{{max-width:920px;margin:0 auto;padding:28px 24px 64px}}
h1{{font:600 var(--wm-page-title) var(--wm-font-condensed);margin:0 0 6px;padding-bottom:6px;border-bottom:var(--wm-rule-firm) solid var(--wm-ink)}}
h2{{font:600 var(--wm-section-heading) var(--wm-font-condensed);margin:32px 0 10px;padding-top:10px;border-top:1px solid var(--wm-ink)}}
p.caption,.code{{color:var(--wm-grey);font-size:var(--wm-caption)}}
.code{{font-family:var(--wm-font-mono)}}
ul.grid{{list-style:none;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:8px 20px}}
ul.grid li{{display:flex;align-items:center;gap:10px}}
.sw{{width:40px;height:28px;border:1px solid var(--wm-hairline)}}
.wire{{width:40px;height:6px;border-radius:2px;outline:1px solid var(--wm-grey)}}
.btn{{display:inline-flex;align-items:center;min-height:var(--wm-target-min);padding:0 18px;font:600 var(--wm-button) var(--wm-font-condensed);border:2px solid var(--wm-ink);border-radius:var(--wm-radius);background:var(--wm-white);color:var(--wm-ink);margin-right:10px}}
.btn.primary{{background:var(--wm-ink);color:var(--wm-white)}}
.btn.red{{border-color:var(--wm-red);color:var(--wm-red);gap:10px}}
.danger{{background:var(--wm-white);border:1.5px solid var(--wm-red);border-top:6px solid var(--wm-red);padding:12px 16px;margin:10px 0}}
.danger b{{color:var(--wm-red);font:600 15px var(--wm-font-condensed);display:flex;gap:10px;align-items:center}}
ul.ref{{list-style:none;padding:0;border-top:1px solid var(--wm-ink);background:var(--wm-white)}}
ul.ref li{{display:grid;grid-template-columns:22px 1fr auto 170px;gap:10px;align-items:center;min-height:var(--wm-target-min);padding:4px 10px;border-bottom:1px solid var(--wm-hairline-light)}}
ul.ref a{{color:var(--wm-ink);font-weight:600;text-decoration:none}}
.type p{{margin:4px 0}}
.pic{{position:relative;width:320px;height:120px;background:var(--wm-white);border:1px solid var(--wm-hairline)}}
.pic span.pic-spot{{position:absolute;border-radius:2px}}
.pic .spot-card{{position:absolute;display:block}}
</style></head><body>
<div class="bar"><b>Workshop manual design kit</b><span class="code">tokens v{t["version"]}</span><span class="badge">Information only</span></div>
<main><h1>Workshop manual design kit</h1>
<p class="caption">Shared by SD2 and the WIS data service. Generated from tokens.toml; the rules are in design-language.md.</p>
<h2>Colours</h2><ul class="grid">{sw}</ul>
<h2>Type</h2><div class="type">
<p style="font:600 24px var(--wm-font-condensed)">Page title, Plex Sans Condensed 24</p>
<p style="font:600 19px var(--wm-font-condensed)">Section heading, Plex Sans Condensed 19</p>
<p>Body text, Plex Sans 15.5. Numbers use fixed-width digits: 1234567890.</p>
<p class="caption">Caption, Plex Sans 13.5, grey</p>
<p><span class="code" style="color:var(--wm-ink)">AR54.10-P-1129-01A  04 30 FE 04 FF 35</span> Plex Mono, identifiers only</p></div>
<h2>Buttons</h2><p><span class="btn primary">Use this car</span><span class="btn">Browse all models</span>
<span class="btn red"><img src="icons/lock.svg" alt="" height="20">Actions that change the car</span></p>
<h2>Notices</h2>
<div class="notice"><b>Information.</b> Information notice: ink outline, 4 px bar. WIS notes and the "Not from WIS." notice.</div>
<div class="notice problem"><b>Problem.</b> Problem notice: 10 px bar. WIS warnings (<span class="code">notice warn</span>).</div>
<div class="danger"><b><img src="icons/danger.svg" alt=""> Danger</b>Risk of explosion. Red only ever means danger.</div>
<div class="banner"><b>Not listed for your car.</b> Neutral banner for a page that does not fit the picked car.</div>
<h2>Reference rows</h2><ul class="ref">
<li><img src="icons/info.svg" alt=""><a href="#">Notes on battery</a><span class="caption">Topical note</span><span class="code">AH54.10-P-0001-01A</span></li>
<li><img src="icons/tool.svg" alt=""><a href="#">Battery tester <span class="code">000 588 02 19 00</span></a><span class="caption">Special tool</span><span class="code">WS54.00-N-3006B</span></li></ul>
<h2>Record section (WIS)</h2>
<section class="wis-record"><dl><dt>Last edited</dt><dd>2019-06-19</dd><dt>Change note</dt><dd>Figure changed</dd>
<dt>Only with code</dt><dd><span class="code">494</span> USA version; <span class="code">P31</span></dd></dl>
<details class="related" open><summary>Related documents (2)</summary><ul class="numbered">
<li><a href="#"><span class="code">AR54.10-P-1129-01A</span> Removing and installing battery</a></li>
<li><a href="#"><span class="code">AH54.10-P-0001-01A</span> Notes on battery</a></li></ul></details></section>
<h2>Search helps (WIS)</h2>
<p class="helps"><b>WIS also calls this:</b> <a href="#">MAF</a>, <a href="#">air mass meter</a></p>
<p class="helps"><b>In WIS's keyword index:</b> <a href="#">Air mass sensor <span class="code">07.04</span></a></p>
<h2>Option codes (WIS)</h2>
<div class="bar" style="height:auto;padding:8px 0;background:none;border:0"><span class="btn" style="min-height:0;padding:4px 10px;font-size:13px">Option codes<span class="count">3</span></span></div>
<div class="msg">12 documents hidden for other equipment (option codes <span class="code">494</span>, <span class="code">P31</span>). <a href="#">Show them</a></div>
<div class="banner"><b>Hidden for your equipment.</b> Neutral banner for a page the entered codes rule out.</div>
<label class="caption" for="cb">Codes, separated by spaces or commas</label><input class="code-box" id="cb" value="494 P31 809">
<p class="caption">Suggestions come from the codes the source uses for the car.</p>
<details class="fold" open><summary>Codes used in this car's documents (3)</summary><input type="search" class="codes-filter" placeholder="Filter codes" aria-label="Filter codes">
<ul class="codes"><li><label><input type="checkbox" checked> <span class="code">494</span> <span class="nm">USA version</span> <span class="n">12</span></label></li>
<li><label><input type="checkbox"> <span class="code">P31</span> <span class="nm">Sample package</span> <span class="n">3</span></label></li>
<li><label><input type="checkbox"> <span class="code">809</span> <span class="nm">Model year</span> <span class="n">1</span></label></li></ul></details>
<details class="fold"><summary>4 hidden for other equipment</summary></details>
<h2>Spots on a picture</h2>
<p class="caption">Hover or focus: 2 px ink outline and the ink tint. Tab reaches the picture once; arrow keys go from spot to spot; Enter or Space opens the card, Escape closes it.</p>
<div class="pic"><span class="pic-spot" style="left:30px;top:20px;width:44px;height:22px"></span><span class="pic-spot open" style="left:170px;top:70px;width:44px;height:22px"></span>
<div class="spot-card" style="left:150px;top:30px"><b>N10/1</b> Front SAM control unit</div></div>
<h2>Symbols</h2><ul class="grid">{icons}</ul>
<h2>Wire colours</h2><ul class="grid">{wires}</ul>
</main></body></html>
'''


def main():
    t = tomllib.loads((ROOT / 'tokens.toml').read_text(encoding='utf-8'))
    build = ROOT / 'build'
    build.mkdir(exist_ok=True)
    (build / 'workshop-tokens.css').write_text(css(t), encoding='utf-8', newline='\n')
    (build / 'theme-tokens.slint').write_text(slint(t), encoding='utf-8', newline='\n')
    (ROOT / 'reference.html').write_text(reference(t), encoding='utf-8', newline='\n')
    print('wrote build/workshop-tokens.css, build/theme-tokens.slint and reference.html, tokens version', t['version'])


if __name__ == '__main__':
    main()
