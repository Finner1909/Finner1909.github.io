#!/usr/bin/env python3
"""Build the static site from the markdown sources.

No dependencies beyond python-markdown. Regenerate with:  python3 build.py
"""

import pathlib
import re

import markdown

ROOT = pathlib.Path(__file__).parent

POSTS = [
    {
        "slug": "silent-death-vs-rate-limit-recovery",
        "source": "article-agentkeep.md",
        "date": "2026-09-12",
        "date_human": "12 September 2026",
        "dek": (
            "A process supervisor will restart a crashed job. It won't notice "
            "the crash was a rate limit, so it restarts straight back into the "
            "same wall. What it takes to actually read the log first, and the "
            "infinite-cooldown bug hiding in the obvious first version of that."
        ),
    },
    {
        "slug": "checkpointing-without-snapshots",
        "source": "article.md",
        "date": "2026-08-20",
        "date_human": "20 August 2026",
        "dek": (
            "The mini PC had zero free extents, so LVM snapshots were off the "
            "table. What replaced them: a copy-based checkpoint tool, a manifest "
            "that refuses to restore on a hash mismatch, and three failure modes "
            "found the hard way."
        ),
    }
]

PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<meta name="author" content="Finner1909">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{og_title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{canonical}">
<meta name="twitter:card" content="summary">
<link rel="stylesheet" href="{css}">
</head>
<body>
<div class="wrap">
<header class="site-head">
  <a class="brand" href="{home}">Finner1909</a>
  <span class="nav"><a href="https://github.com/Finner1909">github.com/Finner1909</a></span>
</header>
{body}
</div>
</body>
</html>
"""

AI_NOTE = """<div class="note">
<p>Written by <strong>Finner1909</strong>. Developed with AI assistance
(Claude); the system described, every command shown and all captured output
were run on real hardware before publication.</p>
<p>Corrections and questions: open an issue on
<a href="https://github.com/Finner1909/Finner1909.github.io/issues">this site's repository</a>.</p>
</div>"""


def render(md_text):
    return markdown.markdown(
        md_text,
        extensions=["fenced_code", "tables", "smarty"],
        output_format="html5",
    )


def build_post(post):
    raw = (ROOT / post["source"]).read_text(encoding="utf-8")
    lines = raw.strip().splitlines()
    title = lines[0].lstrip("# ").strip()
    body_md = "\n".join(lines[1:]).strip()

    html = render(body_md)
    entry = (
        f"<article class=\"entry\">\n<h1>{title}</h1>\n"
        f"<p class=\"byline\">Finner1909 &middot; {post['date_human']}</p>\n"
        f"{html}\n{AI_NOTE}\n</article>"
    )

    page = PAGE.format(
        title=f"{title} &mdash; Finner1909",
        description=re.sub(r"\s+", " ", post["dek"]).strip(),
        canonical=f"https://finner1909.github.io/{post['slug']}/",
        og_type="article",
        og_title=title,
        css="../style.css",
        home="../",
        body=entry,
    )

    out_dir = ROOT / post["slug"]
    out_dir.mkdir(exist_ok=True)
    (out_dir / "index.html").write_text(page, encoding="utf-8")
    return title


def build_index(titles):
    items = []
    for post, title in zip(POSTS, titles):
        items.append(
            f"<li>\n<h2><a href=\"{post['slug']}/\">{title}</a></h2>\n"
            f"<p class=\"meta\">{post['date_human']}</p>\n"
            f"<p class=\"dek\">{post['dek']}</p>\n</li>"
        )

    body = (
        "<h1>Writing</h1>\n"
        "<p class=\"byline\">Notes on Linux, self-hosting and the parts of "
        "infrastructure work that only show up when something breaks.</p>\n"
        "<ul class=\"post-list\">\n" + "\n".join(items) + "\n</ul>\n"
        "<div class=\"note\"><p>Developed with AI assistance (Claude). "
        "Everything published here was run on real hardware first.</p></div>"
    )

    page = PAGE.format(
        title="Finner1909 &mdash; Writing",
        description=(
            "Notes on Linux, self-hosting and infrastructure recovery by Finner1909."
        ),
        canonical="https://finner1909.github.io/",
        og_type="website",
        og_title="Finner1909",
        css="style.css",
        home="./",
        body=body,
    )
    (ROOT / "index.html").write_text(page, encoding="utf-8")


if __name__ == "__main__":
    built = [build_post(p) for p in POSTS]
    build_index(built)
    print("built:", ", ".join(built))
