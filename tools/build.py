#!/usr/bin/env python3
"""Static site generator (standard library only).

    python3 tools/build.py

Reads tools/content.py and writes index.html, research.html, 404.html, projects/*.html,
sitemap.xml and robots.txt into the repository root, which is what GitHub Pages serves.
"""
import hashlib
import html
import json
import os
import re
import sys
from datetime import date
from urllib.parse import quote

sys.path.insert(0, os.path.dirname(__file__))
import content as C  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
esc = lambda s: html.escape(s, quote=True)
YEAR = date.today().year


def q(path):
    """URL-encode a repo-relative path (folders contain spaces and '&')."""
    return quote(path, safe="/")


def image_size(rel, default=(1200, 800)):
    """Read pixel size from a WebP header (VP8 / VP8L / VP8X) without third-party libraries."""
    try:
        if rel.endswith(".svg"):
            with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
                head = f.read(400)
            w, h = re.search(r'width="(\d+)"', head), re.search(r'height="(\d+)"', head)
            return (int(w.group(1)), int(h.group(1))) if w and h else default
        with open(os.path.join(ROOT, rel), "rb") as f:
            d = f.read(40)
        kind = d[12:16]
        if kind == b"VP8X":
            return 1 + int.from_bytes(d[24:27], "little"), 1 + int.from_bytes(d[27:30], "little")
        if kind == b"VP8 ":
            return int.from_bytes(d[26:28], "little") & 0x3FFF, int.from_bytes(d[28:30], "little") & 0x3FFF
        if kind == b"VP8L":
            b = int.from_bytes(d[21:25], "little")
            return (b & 0x3FFF) + 1, ((b >> 14) & 0x3FFF) + 1
    except OSError:
        pass
    return default


def asset_version(name):
    with open(os.path.join(ROOT, name), "rb") as f:
        return hashlib.sha1(f.read()).hexdigest()[:8]


# Icons that carry their own brand colours (ORCID's official iD icon must not be recoloured)
COLOR_ICONS = {"orcid.svg", "google_scholar_icon.png"}
CSS_V, JS_V = asset_version("style.css"), asset_version("script.js")
PROJECTS = {p["slug"]: p for p in C.PROJECTS}
PROJECT_CATALOG = tuple(
    project for project in C.PROJECTS if not (project.get("is_topic") or project.get("is_detail")))
with open(os.path.join(ROOT, "data", "openalex.json"), encoding="utf-8") as f:
    OPENALEX = json.load(f)
CATEGORY_LABEL = dict(C.CATEGORIES)


# ---------------------------------------------------------------------------
# Shared pieces
# ---------------------------------------------------------------------------
def page(*, title, desc, path, depth, body, nav_active="", extra_head="", body_class="", prefix=None, og_image=None):
    """Wrap `body` in the shared document shell. `depth` is how many folders deep the page lives."""
    p = prefix if prefix is not None else "../" * depth
    url = C.SITE_URL + path
    return f"""<!DOCTYPE html>
<html lang="en">

<head>
    <!-- Google Analytics (GA4): queued now, library loaded after the page has finished loading -->
    <script>
        window.dataLayer = window.dataLayer || [];
        function gtag() {{ dataLayer.push(arguments); }}
        gtag('js', new Date());
        gtag('config', 'G-4WB2LLQP50');
        window.addEventListener('load', function () {{
            if (location.hostname !== 'shyandram.dev') return;
            var load = function () {{
                var s = document.createElement('script');
                s.async = true;
                s.src = 'https://www.googletagmanager.com/gtag/js?id=G-4WB2LLQP50';
                document.head.appendChild(s);
            }};
            if ('requestIdleCallback' in window) requestIdleCallback(load, {{ timeout: 3000 }}); else setTimeout(load, 1);
        }});
    </script>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <meta name="description" content="{esc(desc)}">
    <link rel="canonical" href="{url}">
    <meta name="theme-color" content="#151413">
    <meta property="og:type" content="website">
    <meta property="og:title" content="{title}">
    <meta property="og:description" content="{esc(desc)}">
    <meta property="og:url" content="{url}">
    <meta property="og:image" content="{C.SITE_URL}{q(og_image or 'images/selfie.jpg')}">
    <meta name="twitter:card" content="summary">
    <link rel="icon" href="{p}images/icons/icon-48.png" type="image/png">
    <link rel="apple-touch-icon" href="{p}images/icons/icon-180.png">
    <link rel="preload" href="{p}fonts/geist-latin.woff2" as="font" type="font/woff2" crossorigin>
    <link rel="stylesheet" href="{p}style.css?v={CSS_V}">{extra_head}
</head>

<body class="{body_class}">
    <a class="skip-link" href="#main">Skip to content</a>
{nav(p, nav_active)}
{body}
{footer(p)}
    <button id="backToTop" class="back-to-top" aria-label="Back to top">
        <svg xmlns="http://www.w3.org/2000/svg" width="22" height="22" viewBox="0 0 24 24" fill="none"
            stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <path d="M18 15l-6-6-6 6" />
        </svg>
    </button>
    <script src="{p}script.js?v={JS_V}"></script>
</body>

</html>
"""


def nav(p, active):
    items = [
        ("about", "About", f"{p}about.html"),
        ("research", "Research & publications", f"{p}research.html"),
        ("contact", "Contact", "#contact" if active == "home" else f"{p}index.html#contact"),
    ]
    links = []
    for key, label, href in items:
        cur = ' aria-current="page"' if key == active else ""
        links.append(f'                <li><a href="{href}"{cur}>{esc(label)}</a></li>')
    links.append(f'                <li class="nav-utility"><a href="{C.BLOG}" target="_blank" rel="noopener">Learning ↗</a></li>')
    links.append(f'                <li class="nav-utility"><a href="{C.CV_URL}" target="_blank" rel="noopener">CV ↗</a></li>')
    return f"""    <header class="site-nav">
        <div class="container">
            <div class="logo"><a href="{p}index.html"{' aria-current="page"' if active == 'home' else ''}>{C.NAME}</a></div>
            <button class="nav-toggle" aria-expanded="false" aria-controls="site-menu" aria-label="Menu"><span></span></button>
            <nav aria-label="Primary">
                <ul class="nav-links" id="site-menu">
{chr(10).join(links)}
                </ul>
            </nav>
        </div>
    </header>"""


def footer(p):
    socials = [
        ("mailto:" + C.EMAIL, "Email", "email_white_44dp.png", ""),
        (C.GITHUB, "GitHub", "github_white_44dp.png", ' target="_blank" rel="noopener"'),
        (C.LINKEDIN, "LinkedIn", "linkedin_white_44dp.png", ' target="_blank" rel="noopener"'),
        (C.BLOG, "Blog", "blog_white.svg", ' target="_blank" rel="noopener"'),
        (C.MEDIUM, "Medium", "medium_white_44dp.png", ' target="_blank" rel="noopener"'),
        (C.SCHOLAR, "Google Scholar", "google_scholar_icon.png", ' target="_blank" rel="noopener"'),
        (C.ORCID, "ORCID", "orcid.svg", ' target="_blank" rel="noopener"'),
    ]
    icons = "\n".join(
        f'                <a href="{u}"{t} title="{n}"><img src="{p}images/icons/{i}" alt="{n}" class="social-icon{" is-color" if i in COLOR_ICONS else ""}" '
        f'width="18" height="18" loading="lazy"></a>'
        for u, n, i, t in socials)
    return f"""    <footer class="site-footer">
        <div class="container">
            <div class="social-links">
{icons}
            </div>
            <p class="footer-text">&copy; {YEAR} {C.NAME}. All rights reserved.</p>
        </div>
    </footer>"""


def authors_html(authors):
    return esc(authors).replace(C.NAME, f"<strong>{C.NAME}</strong>")


def snapshot_date():
    try:
        return date.fromisoformat(OPENALEX["retrieved"]).isoformat()
    except (KeyError, TypeError, ValueError):
        return ""


def is_count(value):
    return type(value) is int and value >= 0


def citation_link(pub_id):
    work = (OPENALEX.get("works") or {}).get(pub_id) or {}
    count, url, retrieved = work.get("citations"), work.get("id"), snapshot_date()
    if not retrieved or not is_count(count) or not isinstance(url, str) or not re.fullmatch(r"https://openalex\.org/W\d+", url):
        return ""
    label = "citation" if count == 1 else "citations"
    return (f'<a class="pub-link" href="{esc(url)}" target="_blank" rel="noopener" '
            f'title="OpenAlex snapshot, retrieved {retrieved} (UTC)">{count:,} {label} · OpenAlex</a>')


def research_metrics():
    author = OPENALEX.get("author") or {}
    retrieved = snapshot_date()
    fields = (("Citations", "citations"), ("h-index", "h_index"), ("Indexed works", "works"))
    metrics = [(label, author[key]) for label, key in fields if is_count(author.get(key))]
    if not retrieved or not metrics:
        return ""
    rows = "\n".join(f'                <tr><th scope="row">{label}</th><td>{value:,}</td></tr>'
                     for label, value in metrics)
    return f"""<section class="research-metrics" aria-labelledby="metrics-title">
        <h2 id="metrics-title">Research profile</h2>
        <table class="metrics-table" aria-labelledby="metrics-title">
            <thead><tr><th scope="col">Metric</th><th scope="col">All time</th></tr></thead>
            <tbody>
{rows}
            </tbody>
        </table>
        <p class="metrics-date"><a href="https://openalex.org/authors/A5113014816" target="_blank" rel="noopener">OpenAlex ↗</a>
        <span>Retrieved <time datetime="{retrieved}">{retrieved}</time> (UTC)</span></p>
    </section>"""


def pub_html(pub, depth, *, show_project=True, attrs="", heading="h3"):
    p = "../" * depth
    tags = [f'<span class="chip is-neutral">{C.PUB_TYPES[pub["type"]]}</span>']
    if pub.get("award"):
        tags.append(f'<span class="badge">{esc(pub["award"])}</span>')
    tag_row = f'\n                <div class="pub-tags">{"".join(tags)}</div>' if tags else ""
    title_language = f' lang="{esc(pub["lang"])}"' if pub.get("lang") else ""
    links = "".join(
        f'<a class="pub-link" href="{esc(u)}" target="_blank" rel="noopener">{esc(n)}</a>' for n, u in pub["links"])
    revision = ""
    if pub.get("arxiv_revised"):
        revised = date.fromisoformat(pub["arxiv_revised"])
        revision = f' · Revised <time datetime="{revised}">{revised.day} {revised:%b %Y}</time>'
    proj = ""
    if show_project and pub.get("project"):
        pr = PROJECTS[pub["project"]]
        slug = pr["slug"]
        href = f"{p}projects/{slug}.html" if depth == 0 else f"{slug}.html"
        if pub.get("project_section"):
            href += f'#{pub["project_section"]}'
        label = "Research topic" if pr.get("is_topic") else "Project"
        proj = f'<a class="pub-project" href="{href}">{label}: {esc(pr["short"])} →</a>'
    return f"""            <article class="pub" data-pub-id="{esc(pub["id"])}"{attrs}>{tag_row}
                <{heading} class="pub-title"{title_language}>{esc(pub["title"])}</{heading}>
                <p class="pub-authors">{authors_html(pub["authors"])}</p>
                <p class="pub-venue">{esc(pub["venue"])} · {esc(pub["date"])}{revision}</p>
                <div class="pub-foot">{links}{proj}{citation_link(pub["id"])}</div>
            </article>"""


def task_preview(panels, css_class, note=None):
    images = []
    for label, src, alt in panels:
        width, height = image_size(src)
        images.append(f"""                    <div>
                        <img src="{q(src)}" alt="{esc(alt)}" width="{width}" height="{height}" loading="lazy" decoding="async">
                        <span>{esc(label)}</span>
                    </div>""")
    if note:
        images.append(f'                    <span class="task-preview-note">{esc(note)}</span>')
    return f'''<div class="{css_class} task-preview">
{chr(10).join(images)}
                </div>'''


def card_html(pr):
    href = f"projects/{pr['slug']}.html"
    thumb = ""
    if pr.get("task_preview"):
        thumb = f'\n                {task_preview(pr["task_preview"], "card-thumb", pr.get("thumb_note"))}'
    elif pr.get("thumb") and not pr.get("thumb_note"):
        w, h = image_size(pr["thumb"])
        cover = " is-cover" if pr.get("fit") == "cover" else ""
        thumb = f"""
                <div class="card-thumb{cover}">
                    <img src="{q(pr['thumb'])}" alt="" width="{w}" height="{h}" loading="lazy" decoding="async">
                </div>"""
    badge = f'<span class="badge">{esc(pr["award"])}</span> ' if pr.get("award") else ""
    return f"""            <article class="project-card" data-category="{pr["category"]}">{thumb}
                <div class="card-body">
                    <p class="card-meta">{badge}{pr["year"]} · {CATEGORY_LABEL[pr["category"]]}</p>
                    <h3><a href="{href}">{pr["title"]}</a></h3>
                    <p>{pr["summary"]}</p>
                    <span class="card-more">View project →</span>
                </div>
            </article>"""


def theme_list():
    items = []
    for title, description, label, href in C.RESEARCH_DIRECTIONS:
        items.append(f"""<li>
            <h3>{esc(title)}</h3>
            <p>{esc(description)}</p>
            <a class="text-link internal" href="{esc(href)}">{esc(label)}</a>
        </li>""")
    return '<ul class="research-themes">' + "\n".join(items) + '</ul>'


def sr_comparison(prefix=""):
    lq, hq = C.SR_DEMO_IMAGES
    width, height = image_size(hq)
    return f"""<figure class="sr-comparison" data-sr-comparison>
                <div class="sr-comparison-frame">
                    <img src="{prefix}{q(lq)}" alt="Low-resolution view of a bicycle against a brick wall" width="{width}" height="{height}" loading="lazy" decoding="async">
                    <img class="sr-comparison-hq" src="{prefix}{q(hq)}" alt="High-resolution view of the same scene with clearer wheel spokes and brick texture" width="{width}" height="{height}" loading="lazy" decoding="async">
                    <span class="sr-comparison-divider" aria-hidden="true"></span>
                </div>
                <div class="sr-comparison-control">
                    <span aria-hidden="true">LQ</span>
                    <input type="range" min="0" max="100" value="50" aria-label="Reveal the high-resolution image" aria-valuetext="50% high-resolution image" disabled>
                    <span aria-hidden="true">HQ</span>
                </div>
                <figcaption>Generated demo · LQ created by 8× downsampling.</figcaption>
            </figure>"""


def featured_research():
    evidence = {
        "lightweight-enhancement": f"""<figure class="featured-evidence feature-figure">
                {task_preview(C.LOW_LIGHT_TASK_PREVIEW, "featured-task-preview")}
                <figcaption>Same scene at two exposure levels · <a href="projects/lightweight-enhancement.html#overview">Full illustration</a></figcaption>
            </figure>""",
        "diffusion-sr": sr_comparison(),
        "dynamic-illuminance": f"""<figure class="featured-evidence feature-figure">
                {task_preview(C.EXPOSURE_RANGE_TASK_PREVIEW, "featured-task-preview")}
                <figcaption>Road scenes under different lighting · <a href="projects/dynamic-illuminance.html#overview">Exposure range</a></figcaption>
            </figure>""",
    }
    cards = []
    for slug, summary, methods in C.FEATURED_RESEARCH:
        title = PROJECTS[slug]["title"]
        href = f"projects/{slug}.html"
        links = "\n".join(
            f'                <a class="text-link internal" href="{href}#{esc(section)}">{esc(label)}</a>'
            for label, section in methods)
        cards.append(f"""        <article class="featured-work" aria-labelledby="feature-{slug}">
            <div class="featured-copy">
                <h3 id="feature-{slug}"><a href="{href}">{esc(title)}</a></h3>
                <p>{esc(summary)}</p>
            </div>
            {evidence[slug]}
            <div class="section-actions featured-links">
{links}
            </div>
        </article>""")
    return "\n".join(cards)


def tl_item(date_txt, inner):
    return f"""            <div class="timeline-item">
                <div class="timeline-date">{esc(date_txt)}</div>
                <div class="timeline-body">
{inner}
                </div>
            </div>"""


# ---------------------------------------------------------------------------
# Home page
# ---------------------------------------------------------------------------
def build_home(*, about_page=False):
    edu = []
    for e in C.EDUCATION:
        lines = [f"<p>{esc(l)}</p>" for l in e["lines"]]
        if e.get("gpa"):
            lines.append(f"<p><strong>GPA:</strong> {esc(e['gpa'])}</p>")
        if e.get("extra"):
            lines.append(f"<p><em>{esc(e['extra'])}</em></p>")
        courses = ""
        if e["courses"]:
            lis = "".join(f"<li><strong>{esc(g)}</strong> — {esc(t)}</li>" for g, t in e["courses"])
            courses = f'\n                    <details class="coursework"><summary>Relevant coursework</summary><ul>{lis}</ul></details>'
        inner = (f'                    <h3>{esc(e["org"])}</h3>\n                    <span class="timeline-sub">{esc(e["role"])}</span>\n'
                 f'                    {"".join(lines)}{courses}')
        edu.append(tl_item(e["date"], inner))

    exp = []
    for e in C.EXPERIENCE:
        parts = [f'                    <h3>{esc(e["title"])}</h3>',
                 f'                    <span class="timeline-sub">{esc(e["org"])}</span>']
        if e.get("advisor"):
            parts.append(f'                    <p class="aside">{esc(e["advisor"])}</p>')
        parts += [f"                    <p>{esc(t)}</p>" for t in e["paras"]]
        if e["bullets"]:
            parts.append("                    <ul>" + "".join(f"<li>{esc(b)}</li>" for b in e["bullets"]) + "</ul>")
        exp.append(tl_item(e["date"], "\n".join(parts)))

    awards = []
    for d, title, sub, extra in C.AWARDS:
        parts = [f"                    <h3>{esc(title)}</h3>", f'                    <span class="timeline-sub">{esc(sub)}</span>']
        if extra:
            parts.append(f'                    <p lang="{"zh-TW" if "書卷獎" in extra else "en"}">{esc(extra)}</p>')
        awards.append(tl_item(d, "\n".join(parts)))

    selected = "\n".join(pub_html(pb, 0)
                         for pb in C.PUBLICATIONS if pb["selected"])
    contacts = [
        ("mailto:" + C.EMAIL, "email_white_44dp.png", "Email", C.EMAIL, ""),
        (C.LINKEDIN, "linkedin_white_44dp.png", "LinkedIn", "Shyandram", ' target="_blank" rel="noopener"'),
        (C.GITHUB, "github_white_44dp.png", "GitHub", "Shyandram", ' target="_blank" rel="noopener"'),
        (C.BLOG, "blog_white.svg", "Blog", "blog.shyandram.dev", ' target="_blank" rel="noopener"'),
        (C.MEDIUM, "medium_white_44dp.png", "Medium", "@shyangen104", ' target="_blank" rel="noopener"'),
        (C.SCHOLAR, "google_scholar_icon.png", "Scholar", "Google Scholar Profile", ' target="_blank" rel="noopener"'),
        (C.ORCID, "orcid.svg", "ORCID", "orcid.org/" + C.ORCID_ID, ' target="_blank" rel="noopener"'),
    ]
    contact_html = "\n".join(
        f'            <a href="{u}"{t} class="contact-card"><img src="images/icons/{i}" alt="" class="contact-icon{" is-color" if i in COLOR_ICONS else ""}" '
        f'width="24" height="24" loading="lazy"><h3>{n}</h3><p>{v}</p></a>' for u, i, n, v, t in contacts)

    jsonld = json.dumps({
        "@context": "https://schema.org", "@type": "Person", "name": C.NAME, "alternateName": C.NAME_ZH,
        "url": C.SITE_URL, "image": C.SITE_URL + "images/selfie.jpg",
        "jobTitle": "PhD candidate, Computer Vision",
        "affiliation": {"@type": "CollegeOrUniversity", "name": "National Yang Ming Chiao Tung University"},
        "sameAs": [C.GITHUB, C.LINKEDIN, C.BLOG, C.MEDIUM, C.SCHOLAR, C.ORCID],
    }, ensure_ascii=False)

    body = f"""    <main id="main">
        <header class="hero">
            <picture class="hero-background" aria-hidden="true">
                <source media="(min-width: 900px)" srcset="images/IMG_4067.webp">
                <img src="images/IMG_4067-800.webp" alt="" width="800" height="600" fetchpriority="high">
            </picture>
            <div class="container hero-content">
                <div class="hero-text">
                    <p class="eyebrow">PhD candidate at NYCU</p>
                    <h1>{C.NAME}</h1>
                    <p class="hero-name-zh" lang="zh-TW">{C.NAME_ZH}</p>
                    <p class="hero-lead">{esc(C.PROFESSIONAL_TITLE)}</p>
                    <p class="hero-note hero-detail">Image processing · Pattern recognition · Deep learning</p>
                    <div class="btn-row">
                        <a href="research.html" class="btn">Research &amp; publications <span aria-hidden="true">→</span></a>
                        <a href="#contact" class="text-link internal">Get in touch</a>
                    </div>
                </div>
                <div class="hero-photo">
                    <img src="images/selfie-280.webp" srcset="images/selfie-280.webp 280w, images/selfie-560.webp 560w" sizes="(max-width: 600px) 76px, (max-width: 860px) 132px, clamp(204px, 18vw, 240px)" alt="Portrait of {C.NAME}" class="profile-pic" width="560" height="560" decoding="async">
                </div>
            </div>
        </header>

        <section id="research" class="section">
            <div class="container">
                <div class="section-head">
                    <h2 class="section-title" id="featured-research">Featured research</h2>
                    <div class="section-actions">
                        <a href="research.html#projects" class="text-link internal">All projects</a>
                        <a href="research.html#publications" class="text-link internal">All publications</a>
                    </div>
                </div>
                <div class="featured-grid" role="region" aria-labelledby="featured-research" tabindex="0">
{featured_research()}
                </div>
            </div>
        </section>

        <section id="publications" class="section">
            <div class="container">
                <h2 class="section-title">Selected publications</h2>
                <div class="pub-grid is-compact">
{selected}
                </div>
            </div>
        </section>

        <section id="learning" class="section">
            <div class="container learning-panel">
                <p class="eyebrow">Learning &amp; education</p>
                <h2>Pixels → Perception</h2>
                <p>Explore learning resources on computer vision and machine learning.</p>
                <a href="{C.BLOG}" class="text-link" target="_blank" rel="noopener">Explore the learning platform</a>
            </div>
        </section>

        <section id="about" class="section">
            <div class="container">
                <h2 class="section-title">Biography</h2>
                <p class="about-copy">{esc(C.ABOUT)}</p>
            </div>
        </section>

        <section id="education" class="section">
            <div class="container">
                <h2 class="section-title">Education</h2>
                <div class="timeline">
{chr(10).join(edu)}
                </div>
            </div>
        </section>

        <section id="experience" class="section">
            <div class="container">
                <h2 class="section-title">Experience</h2>
                <div class="timeline">
{chr(10).join(exp)}
                </div>
            </div>
        </section>

        <section id="awards" class="section">
            <div class="container">
                <h2 class="section-title">Honors &amp; Awards</h2>
                <div class="timeline">
{chr(10).join(awards)}
                </div>
            </div>
        </section>

        <section id="contact" class="section">
            <div class="container">
                <h2 class="section-title">Get in touch</h2>
                <div class="contact-grid">
{contact_html}
                </div>
                <div class="contact-actions">
                    <a href="{C.CV_URL}" class="text-link" target="_blank" rel="noopener">Download CV</a>
                    <a href="{C.SLIDES_URL}" class="text-link" target="_blank" rel="noopener">Research slides</a>
                </div>
            </div>
        </section>
    </main>"""
    # Keep the long-form CV on its own page while retaining the old home anchors.
    about_start = body.index('        <section id="about"')
    contact_start = body.index('        <section id="contact"', about_start)
    biography = body[about_start:contact_start]
    if about_page:
        about_body = f'''    <main id="main">
        <header class="page-head"><div class="container"><p class="eyebrow">About</p>
            <h1>Background &amp; experience</h1><p class="page-lead">Education, research experience, and academic service.</p>
            <nav class="section-actions page-links" aria-label="About links">
                <a class="text-link internal" href="#education">Education</a>
                <a class="text-link internal" href="#experience">Experience</a>
                <a class="text-link internal" href="#awards">Awards</a>
                <a class="text-link internal" href="research.html#service">Academic service</a>
                <a class="text-link" href="{C.CV_URL}" target="_blank" rel="noopener">Curriculum vitae</a>
                <a class="text-link" href="mailto:{C.EMAIL}">Email</a>
            </nav>
        </div></header>
{biography}
    </main>'''
        return page(title=f"About | {C.NAME}", desc=f"Background and experience of {C.NAME}.",
                    path="about.html", depth=0, body=about_body, nav_active="about")
    academic_summary = "\n".join(
        f"""                    <li>
                        <span class="academic-period">{esc(period)}</span>
                        <div>
                            <h4>{esc(title)}</h4>
                            <p class="academic-affiliation">{esc(affiliation)}</p>
                            <p class="academic-summary">{esc(summary)}</p>
                        </div>
                    </li>"""
        for period, title, affiliation, summary in C.HOME_ACADEMIC_TIMELINE
    )
    about_summary = f'''        <section id="about" class="section home-about"><div class="container">
            <div>
                <h2 class="section-title">About</h2>
                <p class="about-copy"><span class="home-about-full">{esc(C.ABOUT)}</span><span class="home-about-brief">{esc(C.HOME_ABOUT_BRIEF)}</span></p>
            </div>
            <section id="education" class="academic-overview" aria-labelledby="academic-history">
                <h3 id="academic-history">Education &amp; experience</h3>
                <ol id="experience" class="academic-timeline" role="list">
{academic_summary}
                </ol>
                <div class="section-actions academic-links">
                    <a class="text-link internal" href="about.html#education">Full academic background</a>
                    <a id="awards" class="text-link internal" href="about.html#awards">Honors &amp; awards</a>
                </div>
            </section>
        </div></section>

'''
    research_start = body.index('        <section id="research"')
    body = body[:research_start] + about_summary + body[research_start:about_start] + body[contact_start:]
    return page(
        title=f"{C.NAME} | {C.PROFESSIONAL_TITLE}", desc="Shyang-En Weng’s work in computer vision, image processing, pattern recognition, and deep learning.",
        path="", depth=0, body=body, nav_active="home", body_class="home-page",
        extra_head=f'\n    <script type="application/ld+json">{jsonld}</script>')


# ---------------------------------------------------------------------------
# Research page
# ---------------------------------------------------------------------------
def build_research():
    cards = "\n".join(card_html(pr) for pr in PROJECT_CATALOG)
    cat_buttons = "".join(
        f'<button type="button" class="filter" data-filter="{k}" aria-pressed="{str(k == "all").lower()}">{v}</button>'
        for k, v in C.CATEGORIES)

    years = sorted({pb["year"] for pb in C.PUBLICATIONS}, reverse=True)
    groups = []
    for y in years:
        items = "\n".join(
            pub_html(pb, 0, attrs=f' data-type="{pb["type"]}"', heading="h4")
            for pb in C.PUBLICATIONS if pb["year"] == y)
        groups.append(f"""        <div class="year-group" data-group>
            <h3>{y}</h3>
            <div>
{items}
            </div>
        </div>""")
    type_buttons = '<button type="button" class="filter" data-filter="all" aria-pressed="true">All</button>' + "".join(
        f'<button type="button" class="filter" data-filter="{k}" aria-pressed="false">{v}</button>'
        for k, v in C.PUB_TYPES.items())

    review_journals = "\n".join(f"                        <li>{esc(journal)}</li>"
                                for journal, _year, _count in C.REVIEWING)
    academic_tools = "\n".join(
        f'<li><h5>{esc(sp["name"])}</h5><p>{esc(sp["summary"])}</p><div class="resource-links">'
        + "".join(f'<a class="text-link" href="{esc(url)}" target="_blank" rel="noopener">{esc(label)}</a>'
                  for label, url in sp["links"])
        + '</div></li>' for sp in C.SIDE_PROJECTS)
    body = f"""    <main id="main">
        <header class="page-head">
            <div class="container research-header">
                <div class="research-intro">
                <p class="eyebrow">Research</p>
                <h1>Research &amp; publications</h1>
                <p class="page-lead">Research in image processing, pattern recognition, and deep learning, with projects in image restoration, object detection and tracking, image generation, and edge deployment.</p>
                    <div class="section-actions page-links">
                        <a href="#publications" class="text-link internal">Browse publications</a>
                        <a href="{C.SCHOLAR}" class="text-link" target="_blank" rel="noopener">Google Scholar</a>
                        <a href="{C.ORCID}" class="text-link" target="_blank" rel="noopener">ORCID</a>
                        <a href="{C.GITHUB}" class="text-link" target="_blank" rel="noopener">GitHub</a>
                    </div>
                </div>
                {research_metrics()}
            </div>
        </header>

        <div class="toolbar">
            <div class="container">
                <nav class="tabs" aria-label="Sections" data-spy>
                    <a href="#directions">Directions</a>
                    <a href="#projects">Projects</a>
                    <a href="#service">Peer review</a>
                    <a href="#publications">Publications</a>
                </nav>
            </div>
        </div>

        <section id="directions" class="section">
            <div class="container">
                <h2 class="section-title">Research atlas</h2>
                {theme_list()}
            </div>
        </section>

        <section id="projects" class="section">
            <div class="container">
                <div class="section-head">
                    <h2 class="section-title">Projects</h2>
                    <span class="muted" data-count role="status" aria-live="polite"></span>
                </div>
                <div class="filters" role="group" aria-label="Filter projects" data-filter-group="category" data-target="project-list" hidden>{cat_buttons}</div>
                <div class="card-grid is-3" id="project-list">
{cards}
                </div>
                <section id="software" class="project-resources" aria-labelledby="code-and-tools">
                    <h3 id="code-and-tools">Code &amp; tools</h3>
                    <div class="resource-columns">
                        <div>
                            <h4>Implementations &amp; deployment</h4>
                            <ul class="resource-list">
                                <li><h5>Lightweight image enhancement</h5>
                                    <div class="resource-links">
                                        <a class="text-link" href="https://github.com/Shyandram/CPGA-Net-Pytorch" target="_blank" rel="noopener">CPGA-Net</a>
                                        <a class="text-link" href="https://github.com/Shyandram/CPGA-Net_Plus" target="_blank" rel="noopener">CPGA-Net+</a>
                                        <a class="text-link internal" href="projects/lightweight-enhancement.html#edge-ai">Edge deployment</a>
                                    </div>
                                </li>
                                <li><h5>Dynamic exposure enhancement</h5>
                                    <div class="resource-links">
                                        <a class="text-link" href="https://github.com/Shyandram/CPGA-DIA" target="_blank" rel="noopener">CPGA-DIA</a>
                                    </div>
                                </li>
                            </ul>
                        </div>
                        <div>
                            <h4>Academic tools</h4>
                            <ul class="resource-list">{academic_tools}</ul>
                        </div>
                    </div>
                </section>
            </div>
        </section>

        <section id="service" class="section" aria-labelledby="peer-review-title">
            <div class="container">
                <div class="peer-review-panel">
                    <div class="section-head">
                        <div>
                            <p class="eyebrow">Academic service</p>
                            <h2 class="section-title" id="peer-review-title">Peer review</h2>
                        </div>
                        <a href="{C.ORCID}" class="text-link" target="_blank" rel="noopener">ORCID record</a>
                    </div>
                    <ul class="peer-review-journals" role="list">
{review_journals}
                    </ul>
                </div>
            </div>
        </section>

        <section id="publications" class="section">
            <div class="container">
                <div class="section-head">
                    <h2 class="section-title">Publications</h2>
                    <span class="muted" data-count role="status" aria-live="polite"></span>
                </div>
                <div class="publication-search" hidden>
                    <label for="paper-search">Search publications</label>
                    <input id="paper-search" type="search" placeholder="Title, author or venue">
                </div>
                <div class="filters" role="group" aria-label="Filter publications" data-filter-group="type" data-target="pub-list" hidden>{type_buttons}</div>
                <div class="filter-empty" hidden>
                    <p>No publications match your search and filter.</p>
                    <button class="btn btn-outline" type="button" data-reset-publications>Clear search and filters</button>
                </div>
                <div id="pub-list">
{chr(10).join(groups)}
                </div>
            </div>
        </section>
    </main>"""
    return page(
        title=f"Research & Publications | {C.NAME}".replace("&", "&amp;"),
        desc="Shyang-En Weng’s research and publications in image processing, pattern recognition, image restoration, object detection, and image generation.",
        path="research.html", depth=0, body=body, nav_active="research", body_class="research-page")


# ---------------------------------------------------------------------------
# Project pages
# ---------------------------------------------------------------------------
def figure_html(src, alt, source=None):
    w, h = image_size(src)
    path = "../" + q(src)
    reference = f' · <a href="{esc(source)}" target="_blank" rel="noopener">Paper figure ↗</a>' if source else ""
    return f"""                <figure class="figure">
                    <a href="{path}" class="figure-frame" data-zoom aria-label="Open figure: {esc(alt)}">
                        <img src="{path}" alt="{esc(alt)}" width="{w}" height="{h}" loading="lazy" decoding="async">
                    </a>
                    <figcaption>{esc(alt)}{reference}</figcaption>
                </figure>"""


def evaluation_table(evaluation):
    headings = "".join(f'<th scope="col">{esc(label)}</th>' for label in evaluation["columns"])
    rows = "\n".join(f'<tr><th scope="row">{esc(name)}</th>'
                     + "".join(f'<td>{esc(value)}</td>' for value in values) + '</tr>'
                     for name, *values in evaluation["rows"])
    return f"""<table class="evaluation-table">
        <caption>{esc(evaluation["caption"])}</caption>
        <thead><tr>{headings}</tr></thead>
        <tbody>{rows}</tbody>
    </table>"""


def evaluation_html(evaluation):
    return f"""{evaluation_table(evaluation)}
    <p class="evidence-source">{esc(evaluation["note"])}
        <a href="{esc(evaluation["source"])}" target="_blank" rel="noopener">See the evaluation and visual examples ↗</a></p>"""


def build_project(pr):
    slug = pr["slug"]
    sections = []
    for s in pr["sections"]:
        figs = "\n".join(figure_html(*figure) for figure in s.get("figures", []))
        figs = figs + "\n" if figs else ""
        evaluation = s.get("evaluation", pr.get("evaluation") if s["id"] == "evidence" else None)
        evidence = evaluation_html(evaluation) if evaluation else ""
        comparison = sr_comparison("../") + "\n" if s.get("sr_comparison") else ""
        sections.append(f"""                <section id="{s["id"]}">
                    <h2>{s["title"]}</h2>
{s["html"].strip()}
{figs}{comparison}{evidence}
                </section>""")
    related_slugs = {slug}
    related_slugs.update(p["slug"] for p in C.PROJECTS if p.get("parent_project") == slug)
    pubs = [pb for pb in C.PUBLICATIONS
            if pb.get("project") in related_slugs or pb["id"] in pr.get("publication_ids", ())]
    pub_heading = "Publication" if len(pubs) == 1 else "Related publications"
    if pubs:
        pub_items = "\n".join(
            pub_html(pb, 1, show_project=pb.get("project") != slug or bool(pb.get("project_section")))
            for pb in pubs)
        sections.append(f"""                <section id="publications">
                    <h2>{pub_heading}</h2>
{pub_items}
                </section>""")
    if pr.get("bibtex"):
        sections.append(f'''                <section id="citation"><h2>Citation</h2>
                    <pre class="citation" tabindex="0" aria-label="BibTeX"><code>{esc(pr["bibtex"])}</code></pre>
                </section>''')

    toc_items = [(s["id"], s["title"]) for s in pr["sections"]] + ([("publications", pub_heading)] if pubs else []) + ([("citation", "Citation")] if pr.get("bibtex") else [])
    toc = "\n".join(f'                        <a href="#{i}">{t}</a>' for i, t in toc_items)

    facts = "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in pr["facts"])
    topics = "".join(f"<li>{esc(topic)}</li>" for topic in pr["chips"])
    links = "".join(
        f'<a href="{esc(u)}" class="text-link" target="_blank" rel="noopener">{esc(l)}</a>'
        for l, u in pr["links"])
    resources = f'\n                <nav class="section-actions page-links" aria-label="Project resources">{links}</nav>' if links else ""
    award = f' <span class="badge" style="margin-left:.6rem">{esc(pr["award"])}</span>' if pr.get("award") else ""

    pager = []
    breadcrumb = '<a href="../research.html#directions">Research topics</a>' if pr.get("is_topic") else '<a href="../research.html#projects">Projects</a>'
    if pr.get("parent_project"):
        parent = PROJECTS[pr["parent_project"]]
        pager.append(f'<a href="{parent["slug"]}.html"><small>Related research →</small><span>{parent["title"]}</span></a>')
        if pr.get("is_detail"):
            breadcrumb = f'<a href="{parent["slug"]}.html">{esc(parent["title"])}</a>'
    elif not pr.get("is_topic"):
        index = PROJECT_CATALOG.index(pr)
        if index > 0:
            prev_pr = PROJECT_CATALOG[index - 1]
            pager.append(f'<a class="prev" href="{prev_pr["slug"]}.html"><small>← Previous</small><span>{prev_pr["title"]}</span></a>')
        if index < len(PROJECT_CATALOG) - 1:
            next_pr = PROJECT_CATALOG[index + 1]
            pager.append(f'<a class="next" href="{next_pr["slug"]}.html"><small>Next →</small><span>{next_pr["title"]}</span></a>')
    pager_html = f'\n                <nav class="pager" aria-label="Related research">{"".join(pager)}</nav>' if pager else ""

    body = f"""    <main id="main">
        <header class="page-head">
            <div class="container">
                <nav class="breadcrumb" aria-label="Breadcrumb">{breadcrumb}<span aria-hidden="true">/</span><span aria-current="page">{esc(pr["short"])}</span></nav>
                <p class="eyebrow">{pr["year"]} · {CATEGORY_LABEL[pr["category"]]}{award}</p>
                <h1>{pr["title"]}</h1>
                <p class="subtitle" lang="zh-TW">{pr["title_zh"]}</p>
                <p class="page-lead">{esc(pr["summary"])}</p>
                <ul class="project-tags" aria-label="Project topics">{topics}</ul>{resources}
            </div>
        </header>

        <div class="container project-layout">
            <article class="prose">
                <details class="mobile-project-toc">
                    <summary>On this page</summary>
                    <nav class="toc" aria-label="On this page">
{toc}
                    </nav>
                </details>
{chr(10).join(sections)}{pager_html}
            </article>

            <aside class="project-aside">
                <div class="aside-block">
                    <h2>At a glance</h2>
                    <dl class="facts">{facts}</dl>
                </div>
                <div class="aside-block toc-block">
                    <h2>On this page</h2>
                    <nav class="toc" aria-label="On this page" data-spy>
{toc}
                    </nav>
                </div>
            </aside>
        </div>
    </main>

    <dialog id="lightbox" class="lightbox" aria-label="Enlarged figure">
        <button type="button" class="lightbox-close" aria-label="Close enlarged figure" autofocus>Close</button>
        <div class="lightbox-inner"><img alt=""></div>
    </dialog>"""
    plain_title = pr["title"].replace("&amp;", "&")
    return page(
        title=f"{pr['title']} | {C.NAME}",
        desc=f"{plain_title} — {pr['summary']}",
        path=f"projects/{pr['slug']}.html", depth=1, body=body, nav_active="research",
        og_image=pr.get("thumb") if not pr.get("thumb_note") and pr.get("thumb", "").lower().endswith((".png", ".jpg", ".jpeg", ".webp")) else None)


# ---------------------------------------------------------------------------
# 404, sitemap, robots
# ---------------------------------------------------------------------------
def build_404():
    body = """    <main id="main">
        <div class="container" style="padding: 12rem var(--gutter) 6rem;">
            <p class="eyebrow">404</p>
            <h1 style="font-size: clamp(2.4rem, 6vw, 4rem); margin: 1rem 0;">Page not found</h1>
            <p class="muted" style="margin-bottom: 2rem;">The page you're looking for doesn't exist or has moved.</p>
            <a href="/" class="btn">Back to home</a>
        </div>
    </main>"""
    out = page(title=f"Page not found | {C.NAME}", desc="Page not found.", path="404.html", depth=0, body=body,
               prefix="/")   # may be served from any URL, so assets are root-relative
    return out.replace('<meta name="theme-color"', '<meta name="robots" content="noindex">\n    <meta name="theme-color"')


def write(rel, text):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("wrote", rel)


def main():
    write("index.html", build_home())
    write("about.html", build_home(about_page=True))
    write("research.html", build_research())
    write("404.html", build_404())
    for pr in C.PROJECTS:
        write(f"projects/{pr['slug']}.html", build_project(pr))
    urls = ["", "research.html", "about.html"] + [
        f"projects/{p['slug']}.html" for p in C.PROJECTS]
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "".join(f"  <url><loc>{C.SITE_URL}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {C.SITE_URL}sitemap.xml\n")


if __name__ == "__main__":
    main()
