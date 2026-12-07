# Context Lab visual identity

Agreed 2026-12-07. The reference sheet with drawings is at
https://claude.ai/artifact/24gqXUNMGNfgd6xYjUgZL4.

## Direction

Understated. The site signals engineering competence through precision, not decoration.

**The margin is the context.** A page is one quiet column of serif text. Where there is
context to give (a date, a source, a caption), it sits beside the text in a narrow mono
column. Where there is none, the margin stays empty.

- Text and hairlines only. No cards, icons, gradients, badges or decorative imagery.
- One left edge. The mark, headlines, text, rules and footer all start on the same line.
- Two voices. The serif says what we think. The mono labels what things are.
- One accent. Green means "the right one" and appears at most once on a surface.
- The site's copy is not rewritten as part of design work.

## Mark

**Point**: a dot with an open arc around it. A point, and what surrounds it. It also reads
as a letter c.

- With the name: the symbol followed by "Context Lab" in JetBrains Mono 400. The symbol is
  1.3× the letter height. Source: `layouts/partials/mark.html`.
- Alone: favicon, avatars, anywhere square. Source: `static/favicon.svg`, which inverts in
  a dark browser.
- Always ink on paper or paper on ink. Never green.

## Tokens

All in `assets/site.css` under `:root`. Dark follows the system by default. The header has
a text switch (`dark` / `light`) that sets `data-theme` on `<html>` and remembers the choice.

| Token | Light | Dark | Use |
|---|---|---|---|
| `--paper` | `#fdfdfb` | `#121211` | page |
| `--paper-2` | `#f5f5f1` | `#1b1b19` | code blocks, inline code |
| `--ink` | `#0c0c0c` | `#ecece8` | text, mark |
| `--ink-2` | `#3d3d3d` | `#bdbdb7` | standfirst, secondary prose |
| `--ink-3` | `#6b6b6b` | `#8c8c86` | context column, metadata (AA contrast on paper and paper 2) |
| `--rule` | ink at 10% | ink at 13% | hairlines |
| `--accent` | `#39704d` | `#86c49d` | one word or one path per surface |
| `--struck` | `#a93424` | `#e58672` | headline animation only |

Layout: `--edge` (page margin), `--text` 640px, `--gap` 56px, `--ctx` up to 336px. The
context column appears from 1100px. Below that, its content folds under what it annotates.
The frame is 1032px wide (text + gap + context). On wider screens it is centred, and the
header and footer content align to its edges.

## Type

| Role | Face | Size / leading |
|---|---|---|
| Display | Newsreader 500 | up to 96 / 1.02 |
| Page title | Newsreader 500 | up to 60 / 1.05 |
| Article title | Newsreader 500 | up to 54 / 1.06 |
| Heading | Newsreader 500 | up to 28 / 1.2 |
| Body | Newsreader 400 | 17–19 / 1.7 |
| Context, metadata | JetBrains Mono 400 | 12 / 1.65 |
| Navigation | JetBrains Mono 400 | 13 |

Newsreader is self-hosted as a variable font with the optical-size axis, so large type uses
the display cut automatically. Page titles end with a full stop.

## Pages

- **Landing**: the headline on two lines, one line of text, the address. Nothing else.
- **Field notes list**: title in the text column, date in the context column.
- **Article**: date and author beside the title. The front matter `description` is shown as
  a standfirst. Footnotes become margin notes. Figures are numbered, with the caption in
  the margin. Each `h2` gets a `§` mark in the left gutter. Code sits on `--paper-2` with
  comments in `--ink-3` and keywords in a heavier weight, no other highlighting.
- **Services**: entries separated by hairlines. On wide screens the name sits on the left and
  the description on the right, so the full frame is used. No margin content.
- **Contributors**: three across on wide screens, two on smaller ones, every second person
  offset. People come from `data/contributors.yaml`.
- **Header**: mark left, section links right, current section underlined, then the theme
  switch in `--ink-3`. At 640px and below the links fold behind a two-line menu toggle and
  open as a stacked list under the header.
- **Footer**: GitHub link left, copyright right.

## Where things live

- `assets/site.css`: all styles. Served as one minified, fingerprinted file.
- `layouts/`: Hugo's current layout structure (`baseof.html`, `home.html`, `_partials/`, `_markup/`).
- `data/contributors.yaml`: the people on the contributors page and in the site metadata.
- `layouts/_markup/render-image.html`: gives article images their dimensions and lazy loading,
  and converts photos and screenshots to resized WebP.
- `layouts/_partials/og-image.html`: draws each article's title onto `assets/og/base.png` for
  its share image, unless the article sets its own `image`.
- `tools/`: how the fonts and share images are produced. See `tools/README.md`.
- `layouts/home.llms.txt` and the `*.markdown.md` templates: `/llms.txt` and a plain Markdown
  copy of every article, the services page and the contributors page, for LLMs and agents.

## Rules that are easy to break

- Do not add a second accent colour, or use green for links, buttons or states.
- Do not put anything in the context column that is not about the thing beside it.
- Do not add sections to the landing page.
- Diagrams in articles: images get a light plate in dark mode. New diagrams should use 1px
  ink lines, mono labels, and at most one green path.
- Keep every colour as a token. A literal colour in a template will break dark mode.

## Checking a change

Run `hugo server` and look at the landing page, the field notes list, one article with
footnotes and figures (`why-we-love-id-jag`), and the services page. Check each at a wide
window, at phone width, and in dark mode.
