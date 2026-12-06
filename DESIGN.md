# Precision, Clarity & Restoration

The site presents Shyang-En Weng’s public research in efficient, faithful image restoration. The home page introduces the researcher, moves into representative work, and connects that work to publications, software, learning, and contact. The Research page explains the relationships between projects and provides the complete archive. Each project page gives readers a direct path from the question to the method, evidence, and original publication.

## Composition

Keep the existing dark background, warm accent, portrait, and “Efficient vision. Faithful restoration.” identity. Use typography, spacing, and rules to distinguish sections. Keep About ahead of Research in navigation and retain a short About section on the homepage. Lead Featured Research with Lightweight Image Enhancement and show the original CPGA-Net architecture. Feature Real-World Super-Resolution as a second project with links to its methods.

The Scribble references are 009-portfolio-01 for the editorial home and 010-portfolio-02 for paper detail. Use the asymmetric grouping from 011-portfolio-03 selectively within research sections. An evidence-first gallery prototype helped test figure scale and reading order. The editorial home leaves space for name, affiliation, and actions on narrow screens while giving the research figure a dedicated place.

## Projects and publications

The Projects catalog lists research projects, each with its own question, methods, and public evidence. Lightweight Image Enhancement groups CPGA-Net and CPGA-Net+. Real-World Super-Resolution groups OD-CLIP, IDaS-SR, and the NTIRE 2026 entry IDaS-ESR. Method pages give detail and link back to their projects. Research Atlas connects the projects with the broader research directions.

Use descriptive project and method names for cards, page headings, and metadata. Introduce model names in the technical descriptions and explain the task in one sentence. Keep project URLs stable when display names change.

The Publications archive holds authors, publication status, citations, and original sources. Each record links to its project or the relevant section of a research topic. When a project page includes a publication, it renders that same archive record in a publication section.

## Shared specifications

| Element | Specification |
| --- | --- |
| Canvas and surfaces | Warm dark canvas `#151413`, panels `#201e1c`, white `#fff` where an original scientific figure requires it |
| Text and actions | Body `#f6f0e8`, supporting `#c2b9af`, captions `#a69c91`, primary actions and focus ring `#ffad71` |
| Typography | Georgia for selected display headings, self-hosted Geist for prose and UI, CJK system fallback for 翁祥恩, tabular numerals for values, monospace for BibTeX |
| Scale | Home name 32–78 px across tested layouts, section headings 32–46 px, body 16 px at 1.65 line height, metadata generally 12–14 px |
| Layout | Maximum container 1216 px with 20–36 px side gutters, 65–75 character reading columns where practical, consistent inner alignment across sections |
| Research cards | One evidence-led series, one supporting work, smaller intact thumbnails elsewhere. Use text when an archive item lacks a meaningful public preview |
| Project figures | Preserve aspect ratio, caption and attribute the original, link to the source image as a fallback, and provide keyboard-accessible dialog enlargement on project pages |
| Tables and citations | Mark up headings, units and captions. Show reported conditions and link to the source table. Wrap BibTeX on narrow screens |
| Navigation | About, Research, Software, Learning, CV. Use the existing URLs and anchors, visible focus, current-page indication, and a mobile menu with Escape and focus return |
| Interaction | Use native links, buttons, details and dialog. Keep archive filters in the URL. Respect reduced motion and keep navigation, archive content, metrics, and figures available when the enhancement script is unavailable |
| Academic metrics | Render the reviewed snapshot as a compact table with metric labels and right-aligned counts. Include the retrieval date, source, and per-work links. Omit absent values |

## Content and implementation

Edit `tools/content.py` for public content, `tools/build.py` for templates, and shared `style.css` and `script.js` for presentation and enhancement. Generate all HTML with `python3 tools/build.py`. Keep the approved OpenAlex data flow in the README. Reuse existing routes and maintain author metadata in the publication records.

Limit new research material to what can be traced to an official public work and is appropriate for this site. Link to public paper figures where permission to republish specific image samples is uncertain. Record the public source with any quantitative claim. Keep design experiments and review evidence outside the site served by GitHub Pages.
