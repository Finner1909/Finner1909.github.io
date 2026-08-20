# Finner1909.github.io

Source for <https://finner1909.github.io> — writing on Linux, self-hosting and
infrastructure recovery.

## Layout

```
article.md                            markdown source for the current post
build.py                              static site generator (python-markdown only)
style.css                             single stylesheet, light + dark
index.html                            generated — post index
checkpointing-without-snapshots/      generated — post
```

## Building

```bash
pip install markdown
python3 build.py
```

`build.py` regenerates every HTML file from the markdown sources listed in its
`POSTS` table. Generated HTML is committed so GitHub Pages can serve it directly;
`.nojekyll` disables Jekyll processing.

## Note on authorship

Developed with AI assistance (Claude). Everything published here was run on real
hardware before it was written about.
