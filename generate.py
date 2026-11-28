#!/usr/bin/env python3
"""Shared Space hub generator (Pico.css theme).
Reads project.md manifests -> hub index.html + per-project detail pages.
Uses the vendored Pico.css kit (assets/pico.min.css); a thin custom layer drives
the card grid, status pills, segmented filter bar and What's-next checklist.
Never hand-edit generated HTML.
"""
import os, re, glob, html

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "index.html")
PICO_HREF = "/assets/pico.min.css"

STATUSES = ["active", "ongoing", "parked", "done"]
STATUS_LABEL = {"active": "Active", "ongoing": "Ongoing", "parked": "Parked", "done": "Done"}
# Accent tones that hold up in both light and dark themes.
STATUS_COLOR = {
    "active":  "#2fa573",
    "ongoing": "#3b82d4",
    "parked":  "#c9a227",
    "done":    "#7a8699",
}

CUSTOM_CSS = """
:root { --tile-radius: 16px; }

body { padding: 2.5rem 0 3.5rem; }
.container { max-width: 1080px; }

/* ---------- Hero ---------- */
.hero { margin-bottom: 1.6rem; }
.hero h1 { margin: 0 0 .15rem; font-size: 2rem; letter-spacing: -.02em; }
.hero p.meta { margin: 0; color: var(--pico-muted-color); font-size: .92rem; }
.hero .stat { color: var(--pico-color); font-weight: 600; }

/* ---------- Filter bar (segmented pill group) ---------- */
.filters { display: flex; flex-wrap: wrap; gap: .4rem; margin: 0 0 1.4rem; }
.filters button {
  font: inherit; font-size: .86rem; font-weight: 500; cursor: pointer;
  padding: .42rem .95rem; border-radius: 999px;
  border: 1px solid var(--pico-muted-border-color);
  background: var(--pico-card-background-color); color: var(--pico-color);
  transition: border-color .12s ease, background .12s ease, color .12s ease;
}
.filters button:hover { border-color: var(--pico-primary); }
.filters button.active {
  background: var(--pico-primary); border-color: var(--pico-primary);
  color: var(--pico-primary-inverse); font-weight: 600;
}
.filters button .count { opacity: .75; font-weight: 500; margin-left: .1rem; }

/* ---------- Project card grid ---------- */
.tilegrid { display: grid; grid-template-columns: repeat(auto-fill, minmax(272px, 1fr)); gap: 1rem; }
.panel h2.panel-title { font-size: 1.05rem; color: var(--pico-muted-color);
  font-weight: 600; margin: 0 0 .9rem; text-transform: none; }

.card {
  position: relative; display: flex; flex-direction: column; gap: .55rem;
  min-height: 150px; padding: 1.15rem 1.25rem;
  background: var(--pico-card-background-color);
  border: 1px solid var(--pico-muted-border-color); border-radius: var(--tile-radius);
  text-decoration: none; color: inherit;
  transition: transform .14s ease, box-shadow .18s ease, border-color .18s ease;
}
.card:hover { transform: translateY(-3px);
  box-shadow: 0 12px 28px rgba(0,0,0,.12); border-color: var(--pico-primary); }
.card:active { transform: translateY(-1px); }

.card .card-head { display: flex; align-items: center; gap: .5rem; }
.card .card-title { font-size: 1.05rem; font-weight: 600; line-height: 1.25; }
.card .card-title .arrow { margin-left: auto; opacity: 0; transition: opacity .12s ease;
  color: var(--pico-primary); font-size: 1.1rem; }
.card:hover .card-title .arrow { opacity: 1; }

.card .about { flex: 1; color: var(--pico-muted-color); font-size: .84rem;
  line-height: 1.45; margin: 0; }
.card .foot { display: flex; align-items: center; justify-content: space-between;
  gap: .5rem; flex-wrap: wrap; }
.card .updated { font-size: .74rem; color: var(--pico-muted-color); white-space: nowrap; }

/* Dim done cards so the active/ongoing ones pop */
.card[data-status="done"] { opacity: .72; }

/* ---------- Status pill ---------- */
.pill { display: inline-flex; align-items: center; gap: .3rem;
  font-size: .68rem; font-weight: 700; letter-spacing: .02em; text-transform: uppercase;
  padding: .15rem .55rem; border-radius: 999px; line-height: 1.4; }
.pill::before { content: ""; width: .42em; height: .42em; border-radius: 50%;
  background: currentColor; }
@supports not (selector(::before)) { .pill::before { display: none; } }
.pill.active  { background: rgba(47,165,115,.16); color: #1f8a55; }
.pill.ongoing { background: rgba(59,130,212,.16); color: #2563b6; }
.pill.parked  { background: rgba(201,162,39,.18); color: #96780f; }
.pill.done    { background: rgba(122,134,153,.18); color: #5f6b7c; }
[data-theme="dark"] .pill.active  { color: #4fd08c; }
[data-theme="dark"] .pill.ongoing { color: #6ba8f0; }
[data-theme="dark"] .pill.parked  { color: #e3c14f; }
[data-theme="dark"] .pill.done    { color: #a6b0bf; }

/* ---------- Tag chips ---------- */
.tags { display: flex; flex-wrap: wrap; gap: .3rem; }
.tag { font-size: .7rem; font-weight: 500; padding: .08rem .5rem;
  border-radius: 999px; background: var(--pico-secondary-background);
  color: var(--pico-secondary-inverse); }

/* ---------- What's next ---------- */
.whats-next { margin: 0 0 1.8rem; }
.whats-next > h2 { display: flex; align-items: baseline; gap: .5rem;
  font-size: 1.15rem; margin: 0 0 .8rem; }
.whats-next > h2 .sub { font-size: .82rem; font-weight: 400; color: var(--pico-muted-color); }
.whats-next-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(330px, 1fr)); gap: 1rem; }
.next-card { background: var(--pico-card-background-color);
  border: 1px solid var(--pico-muted-border-color); border-radius: var(--tile-radius);
  padding: 1rem 1.15rem; }
.next-card h3 { margin: 0 0 .55rem; font-size: .98rem; }
.next-card h3 a { text-decoration: none; color: inherit; }
.next-card h3 a:hover { color: var(--pico-primary); }
.next-card ul { margin: 0; padding-left: 0; list-style: none; }
.next-card li { font-size: .84rem; line-height: 1.5; padding: .28rem 0 .28rem 1.5rem;
  position: relative; color: var(--pico-color); border-top: 1px solid var(--pico-card-border-color); }
.next-card li:first-child { border-top: 0; }
.next-card li::before { content: "☐"; position: absolute; left: 0; top: .26rem;
  color: var(--pico-primary); font-size: .95rem; }

/* ---------- Footer ---------- */
.sf-footer { margin-top: 3rem; text-align: center; color: var(--pico-muted-color); font-size: .8rem; }
"""


def stamp():
    return __import__("datetime").datetime.now().strftime("%b %d %Y, %I:%M %p")


def open_threads(body_text):
    """Extract `- [ ] ...` items under an 'Open threads' heading."""
    out = []
    section = False
    for line in body_text.splitlines():
        st = line.strip()
        low = st.lower()
        if st.startswith("## "):
            section = low.startswith("## open")
            continue
        if st.startswith("##") and not section:
            continue
        if st.startswith("###") and section:
            break
        if section and st.startswith("- [ ]"):
            item = st[5:].strip()
            if item:
                out.append((item, inline(item)))
    return out


def parse_manifest(path):
    with open(path) as f:
        raw = f.read()
    m = re.search(r"^---\n(.*?)\n---", raw, re.S | re.M)
    meta = {}
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, _, v = line.partition(":")
                meta[k.strip()] = v.strip().strip("\"'")
    body = re.sub(r"^---\n.*?\n---\n?", "", raw, flags=re.S | re.M).strip()
    # Normalise a `tags: [a, b, c]` value into a clean list; drop any stray brackets.
    if "tags" in meta:
        meta["tags"] = meta["tags"].strip("[]'\"")
    return meta, body


def inline(text):
    """Escape then apply inline md: `code`, **bold**, *italic*, checkbox glyphs."""
    s = html.escape(text)
    s = s.replace("[ ]", "<code>☐</code>").replace("[x]", "☑").replace("[X]", "☑")
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", s)
    return s


def md_to_html(text, skip_first_h1=False):
    """Minimal md -> html for manifest body (headings, bullets, bold, code)."""
    out = []
    in_ul = False
    first = skip_first_h1
    for line in text.splitlines():
        s = line.rstrip()
        if not s.strip():
            if in_ul:
                out.append("</ul>"); in_ul = False
            continue
        st = s.strip()
        if st.startswith("# ") and first:
            first = False
            continue
        if st.startswith("### "):
            if in_ul: out.append("</ul>"); in_ul = False
            out.append(f"<h4>{inline(st[4:])}</h4>")
        elif st.startswith("## "):
            if in_ul: out.append("</ul>"); in_ul = False
            out.append(f"<h3>{inline(st[3:])}</h3>")
        elif st.startswith("# "):
            if in_ul: out.append("</ul>"); in_ul = False
            out.append(f"<h2>{inline(st[2:])}</h2>")
        elif st.startswith("- "):
            if not in_ul:
                out.append("<ul>"); in_ul = True
            out.append(f"<li>{inline(st[2:])}</li>")
        else:
            if in_ul: out.append("</ul>"); in_ul = False
            out.append(f"<p>{inline(s)}</p>")
    if in_ul:
        out.append("</ul>")
    return "\n".join(out)


def about_line(body_text, n=150):
    """First non-heading, non-list line as the card's blurb (plain -> caller)."""
    for line in body_text.splitlines():
        st = line.strip()
        if not st:
            continue
        if st.startswith(("#", "-")):
            continue
        # Trim trailing punctuation/fragment
        return st[:n]
    return ""


def write(path, content):
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        f.write(content)
    os.replace(tmp, path)


def head(title):
    return f"""<!DOCTYPE html>
<html lang="en" data-theme="auto"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<title>{html.escape(title)}</title>
<link rel="stylesheet" href="{PICO_HREF}">
<style>{CUSTOM_CSS}</style>
</head><body>
<main class="container">
"""


def foot():
    return f"""<div class="sf-footer">
  Shared space · generated {stamp()} · <a href="https://github.com/andrewsouthard/shared-space">repo</a>
</div>
</main>
</body></html>"""


def pill(status):
    label = STATUS_LABEL.get(status, status)
    return f'<span class="pill {html.escape(status)}">{html.escape(label)}</span>'


def tile_html(s):
    taghtml = "".join(f"<span class='tag'>{html.escape(t)}</span> " for t in s["tags"])
    about = inline(about_line(s["body_text"]))
    return f"""
  <a class="card" href="/{s['slug']}/" data-status="{html.escape(s['status'])}">
    <span class="card-head"><span class="card-title">{html.escape(s['name'])}<span class="arrow">→</span></span></span>
    <p class="about">{about}</p>
    <span class="foot">
      <span class="tags">{taghtml}</span>
      <span class="updated">{html.escape(s['updated'])}</span>
    </span>
  </a>"""


def main():
    manifests = sorted(glob.glob(os.path.join(ROOT, "*", "project.md")))
    spaces = []
    for pm in manifests:
        meta, body = parse_manifest(pm)
        slug = os.path.basename(os.path.dirname(pm))
        name = meta.get("name") or slug.replace("-", " ").title()
        status = (meta.get("status") or "active").lower()
        spaces.append({
            "slug": slug, "name": name, "status": status,
            "updated": meta.get("updated", ""),
            "tags": [t.strip() for t in meta.get("tags", "").split(",") if t.strip()],
            "body": md_to_html(body, skip_first_h1=True),
            "body_text": body,
            "open": open_threads(body),
        })
    spaces.sort(key=lambda s: (0 if s["status"] in ("active", "ongoing") else 1,
                                s["updated"] or ""))

    counts = {st: sum(1 for s in spaces if s["status"] == st) for st in STATUSES}
    open_total = sum(len(s["open"]) for s in spaces)

    # ---- Panels: one filtered grid per status, plus "All" ----
    panels = []
    for st in STATUSES:
        these = [s for s in spaces if s["status"] == st]
        if not these:
            continue
        cards = "\n".join(tile_html(s) for s in these)
        panels.append(f"""<section class="panel" data-status="{html.escape(st)}" hidden>
  <h2 class="panel-title">{STATUS_LABEL[st]} · {counts[st]}</h2>
  <div class="tilegrid">{cards}</div>
</section>""")

    all_cards = "\n".join(tile_html(s) for s in spaces)
    all_panel = f"""<section class="panel" data-status="all" hidden>
  <h2 class="panel-title">All projects · {len(spaces)}</h2>
  <div class="tilegrid">{all_cards}</div>
</section>"""

    # ---- Filter toolbar with counts ----
    def filt_btn(st, active=False):
        label = STATUS_LABEL[st]
        pressed = ' aria-pressed="true"' if active else ""
        return (f"<button type='button' data-status='{st}'{pressed}>"
                f"{label}<span class='count'>({counts[st]})</span></button>")
    filt_html = "".join(filt_btn(st, st == "active") for st in STATUSES)

    filter_js = """<script>
(function(){
  var bars = document.querySelectorAll('#filters button');
  var panels = document.querySelectorAll('section.panel');
  function show(f){
    bars.forEach(function(b){ b.classList.toggle('active', b.dataset.status===f); });
    panels.forEach(function(p){ p.hidden = (p.dataset.status!==f); });
  }
  bars.forEach(function(b){ b.addEventListener('click', function(){ show(b.dataset.status); }); });
  show('all');
})();
</script>"""

    # ---- What's next ----
    todo = [s for s in spaces if s["status"] != "done" and s["open"]]
    if todo:
        next_cards = []
        for s in todo:
            li = "".join(f"<li>{h}</li>" for _, h in s["open"])
            next_cards.append(f"""
  <div class="next-card">
    <h3><a href="/{s['slug']}/">{html.escape(s['name'])}</a> {pill(s['status'])}</h3>
    <ul>{li}</ul>
  </div>""")
        whats_next = f"""<section class="whats-next">
  <h2>What's next <span class="sub">{open_total} open item(s) across {len(todo)} project(s)</span></h2>
  <div class="whats-next-grid">{''.join(next_cards)}</div>
</section>"""
    else:
        whats_next = ""

    # ---- Assemble hub ----
    hub = head("Shared Space · Andrew")
    hub += f"""<header class="hero">
  <h1>Shared Space</h1>
  <p class="meta">Updated {stamp()} · <span class="stat">{len(spaces)}</span> projects ·
     <span class="stat">{open_total}</span> open · tap a card to open its page</p>
</header>

{whats_next}

<div id="filters" class="filters" role="group" aria-label="Filter projects by status">
  <button type="button" data-status="all">All<span class="count">({len(spaces)})</span></button>
  {filt_html}
</div>

{all_panel}
{''.join(panels)}
{filter_js}
"""
    hub += foot()
    write(OUT, hub)

    # ---- Detail pages ----
    for s in spaces:
        taghtml = "".join(f"<span class='tag'>{html.escape(t)}</span> " for t in s["tags"])
        detail = head(f"{s['name']} · Shared Space")
        detail += f"""<p><a href="/">&larr; All projects</a></p>
<article>
  <h1 style="margin:.25rem 0 .15rem">{html.escape(s['name'])} {pill(s['status'])}</h1>
  <p style="margin:0 0 .5rem;color:var(--pico-muted-color);font-size:.85rem">
    <span class="tags">{taghtml}</span><span style="margin-left:.4rem">updated {html.escape(s['updated'])}</span>
  </p>
</article>
{s['body']}
"""
        detail += foot()
        write(os.path.join(ROOT, s["slug"], "index.html"), detail)

    print(f"Wrote hub ({len(spaces)} tiles) + {len(spaces)} detail page(s) using Pico")


if __name__ == "__main__":
    main()