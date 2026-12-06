# Shyang-En Weng — personal site

Live: https://shyandram.dev/

Static site served by GitHub Pages straight from the repository root.
The HTML pages are **generated** from a single content file, so edit the source, not the HTML:

| What | Where |
|---|---|
| Profile, education, experience, awards, projects, publications | `tools/content.py` |
| Page templates and shared nav/footer | `tools/build.py` |
| Styles / behaviour | `style.css`, `script.js` |

```bash
python3 tools/build.py   # regenerates index.html, about.html, research.html, 404.html, projects/*.html, sitemap.xml, robots.txt
```

The build uses only the Python standard library. Asset URLs get a content hash (`style.css?v=…`), so there is
no manual cache-busting. Commit the regenerated HTML together with the content change.

Images are WebP (`images/**.webp`); the original PNG/JPG files are kept next to them as source/OG images.

The font is self-hosted: Geist (`fonts/geist-latin.woff2`, latin subset, SIL Open Font License). Responsive image
variants (`IMG_4067-800.webp`, `selfie-280/560.webp`, `icons/icon-48/180.png`) are generated assets; originals
(`IMG_4067.JPEG`, `selfie.jpg`, `icons/icon.jpg`) are kept as sources.

No ads or third-party fonts. Google Analytics (GA4, ID in `tools/build.py`) loads after the page has finished loading.
The build renders the reviewed `data/openalex.json` snapshot as HTML. The source and retrieval date accompany the
metrics, and visiting the page makes no OpenAlex API request. Missing counts are omitted. To refresh from a network
with API access:

```bash
python3 tools/update_openalex.py
# Review data/openalex.candidate.json, then explicitly replace the published snapshot:
cp data/openalex.candidate.json data/openalex.json
python3 tools/build.py
```

Optionally set `OPENALEX_API_KEY` in the environment running the update; do not commit the key. Review the generated
candidate and matched works before replacing the published snapshot. The refresh never overwrites the published
snapshot, matches
only unique exact normalized titles, and records retrieval date rather than the source's last update date. There is
no automatic scheduled refresh; repeat these commands on the desired cadence and publish the resulting changes.

The ORCID iD icon (`images/icons/orcid.svg`) is ORCID's official, unmodified icon (from orcid.org); it is shown only to
link to the owner's own ORCID record, per ORCID's iD display guidelines.
