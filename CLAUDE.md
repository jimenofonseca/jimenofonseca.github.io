# jimenofonseca.github.io

## ⚙ Maintenance — keep this file alive

This file is the project's memory. Treat it as reference **and** as something
to correct when it is wrong. Propose additions at the end of any session that
introduced a pattern or a non-obvious gotcha; edit immediately on "remember
this"; on "review CLAUDE.md", re-read the whole thing and flag stale
sections, dead file references, redundancy, and claims that contradict each
other.

| Where things go | |
|---|---|
| here | the live site: two pages, three menu items, current mechanics |
| `docs/retired-site.md` | the nine-page site. **Do not re-document retired pages here** |
| `docs/deploy-and-git.md` | deploy internals, push auth, credential troubleshooting |
| `~/.claude/skills/static-site-workflow/SKILL.md` | anything that would apply to a *second* static site |

- Small surgical edits beat sweeping rewrites; show the diff before
  committing, and commit alongside the work that motivated it.
- **Keep this under ~500 lines.** It hit 983 once. When it grows, factor into
  `docs/` — do not trim by deleting knowledge.
- ⚠ **A stale claim here is worse than a missing one.** This file has
  asserted, at various times: a browser-language redirect that had been
  deleted, light as the theme default after dark became it, a LinkedIn link
  that never existed, and a five-row table it described as four. Each sent a
  session down the wrong path. **When you change behaviour, grep this file
  for what you just made untrue.**

---

Personal website of Jimeno Fonseca, served on GitHub Pages at
`https://jimenofonseca.com` (CNAME → `jimenofonseca.github.io`).
Pure static HTML/CSS/JS, no framework. Nothing builds in CI — GitHub Pages
serves committed files. One local generator, `build-i18n.py`, produces the
German tree; its output is committed, exactly like `build-gallery.py`.

**Two content pages, two languages.** The menu is three items: **Intro**
(`/`), **Work** (an outbound link to the LinkedIn profile — no page) and
**Library** (`/art/`).

⚠ **This used to be a nine-page site** built around an enterprise CDIO/CTO
pitch: Proof of scale, three case studies, eight operating principles,
Appearances, Publications. All retired in the Intro/Work/Art reduction. The
pages sit in `_old/retired-pages/`, and **`docs/retired-site.md` holds
everything that was documented about them** — the case-study mirroring
contract, the employer-disclosure rules in full, the principles split. Read
it before restoring any of it; that reasoning is not re-derivable from the
markup.

## File layout

```
.
├── index.html                  # Intro — h1 (the name), short bio, portrait
├── art/                        # Library — ENCRYPTED (StatiCrypt output; source in private-src/)
├── de/                         # GENERATED. Never hand-edit; run build-i18n.py
├── projects/                   # redirect stub → / (see "Old URLs")
├── CVR/                        # ENCRYPTED CV for one application (build-cv.py; see "The /CVR/ page")
├── _old/                       # UNPUBLISHED (Jekyll underscore rule)
│   ├── retired-pages/          #   the nine-page site, archived intact
│   └── …                       #   plus the original Jekyll site
├── docs/                       # retired-site.md · deploy-and-git.md
├── private-src/                # GITIGNORED — Library plaintext source + its password file
├── assets/
│   ├── portrait.jpg            # Intro portrait
│   ├── og-image.jpg            # 1200×630 share card (both pages)
│   └── photography/            #  8 gallery photos + thumb/ (_originals/ gitignored)
├── style.css                   # All site styles
├── app.js                      # Theme toggle, mobile sidebar, photo lightbox
├── i18n.js                     # EN/DE copy — 31 keys each. Build input only
├── build-gallery.py            # Photo pipeline → writes into private-src/art/index.html
├── build-i18n.py               # Generates de/ from the EN pages + i18n.js
├── build-cv.py                 # Encrypts private-src/<CV>.pdf into CVR/index.html
├── appendix-og-image.py        # Regenerates assets/og-image.jpg
├── validate.js                 # Site checks — CI runs this on every push
├── sitemap.xml                 # Intro only (EN + DE); Library and the stub excluded
└── robots.txt                  # Allow all + Sitemap: pointer
```

### How the site deploys

Branch deploy (Settings → Pages → "Deploy from a branch"). No build step —
Pages serves committed files. `.github/workflows/ci.yml` is the only
workflow and it just runs `node validate.js`.

⚠ **Never add a `.nojekyll` file.** Jekyll's underscore rule is what keeps
`_old/` unpublished, and `_old/` holds the entire former Jekyll site *plus
`_old/retired-pages/`* — the whole nine-page site taken down in the
reduction. `.nojekyll` would publish all of it at `/_old/...`, including a
stray `CNAME` and every page that was deliberately retired.

**Why there is no `pages.yml`, and the rebuild-lag figure:
`docs/deploy-and-git.md`.**

### Old URLs

Sixteen URLs went away in the reduction and **serve 404 on purpose** —
redirect stubs pointing at `/` were offered and declined. One stub survives,
`/projects/` → `/`, because the old Jekyll site published `/Projects.html`
and the destination still exists. `validate.js` skips any page with a
`<meta http-equiv>`.

**The full list, the SEO cost, and the "do not re-justify `/projects/` with
LinkedIn" correction: `docs/retired-site.md`.**

## Design system (Swiss / minimalist)

- **Typography**: Inter Tight (sans) + IBM Plex Mono (labels, numbers)
- **Layout**: flush-left sticky sidebar (240px) + content column (max 1200px)
- **Hairlines, not boxes**: borders between rows, no card shadows
- **Mono is for labels, sans is for content.** IBM Plex Mono uppercase in
  `--accent` marks what is *not* prose: eyebrows, the number rail,
  media-caption kinds, the gear list. Everything read is Inter Tight.
- **One title treatment, never per-section.** Titles are Inter Tight, weight
  500, `var(--fg)`. The retired pages learned this the hard way: one section
  used a 10.5px mono uppercase accent heading, which made it look like a
  different *kind* of content from its neighbours.
- **Language**: one per URL, plain HTML. No JS swap, no browser-language
  detection — see "Two language trees".

### Theme — dark by default, light on request

Two palettes, switched by `[data-theme]` on `<html>` and persisted in
localStorage.

⚠ **Dark lives in bare `:root` and light is the override** —
`html[data-theme="light"]`. This is the *inverse* of the site's original
arrangement, and the inversion is the whole point: **"dark" means no
attribute at all.** A page that ships without `data-theme` renders dark,
which is the intended default, so the attribute can only ever be missing in
the safe direction. The original had light in `:root` with dark as the
override, which meant any page that forgot the attribute rendered light.
**Do not flip it back.**

`prefers-color-scheme` is still not consulted anywhere. The default is a
design decision, not a reading of the visitor's OS — verified: a browser set
to light OS preference still gets the dark site.

| Where | What |
|---|---|
| `style.css` | dark tokens in `:root`; light tokens in `html[data-theme="light"]` |
| each page's `<html>` | **no** theme attribute — dark is the absence of one |
| each page's `<head>` | an inline script applying `light` before paint, if stored |
| each page's sidebar | `class="opt active"` on the **dark** span |
| `app.js` | `applyTheme()` writes `light` or deletes the attribute; `toggleTheme()` flips |
| both pages | `<meta name="color-scheme" content="dark light">` |

Light is near-black on off-white: **19.0:1**, past WCAG AAA (dark is 17.9:1
the other way). `--muted` is 4.6:1 and `--accent` 7.5:1 in light, both fine.

⚠ **The portrait's filter is theme-scoped.** `.hero-figure img` carries
`grayscale(0.15) brightness(0.92)` to stop the photo glaring against the
dark ground; `html[data-theme="light"] .hero-figure img` resets it to
`grayscale(0)`. If the filter is ever made unconditional again, light mode
gets a needlessly muted portrait.

⚠ **`app.js`'s init must never call `applyTheme()`.** It writes to
localStorage, so calling it on load stamps a theme on a first-time visitor
who never chose one — freezing the guess and making a future change to the
site default invisible to everyone who has ever loaded the page. Init calls
`syncThemeToggle()` instead, which only touches the `.active` class. This
was a live bug once, when `localStorage.getItem('theme') || 'light'` wrote
`light` on first paint.

The share card is **dark only** — it is a generated JPEG, so it cannot
follow a runtime toggle. That is fine and not worth solving.

## Sidebar navigation order

**Three items, one flat `.nav-group`, no group label** — numbered 01–03
because nothing conflicts any more (the old About group was deliberately
*un*numbered to avoid colliding with Case Studies 01–03).

| | | |
|---|---|---|
| 01 | Intro | `/` — `→` |
| 02 | Work | `https://www.linkedin.com/in/jimenofonseca/` — `↗`, `target="_blank"` |
| 03 | Library | `/art/` — `→` |

**Work is an outbound link, not a page.** There is no `/work/`. Nothing
intercepts clicks any more, so it needs no special handling — the browser
just follows it.

⚠ **The third item is called "Library" but lives at `/art/`**, and its keys
are still `nav.art`, `art.title`, `art.desc`. The label has now been renamed
twice — "Art" → "Off the clock" → "Library" — and the URL and the key names
were deliberately left alone each time, same call as `nav.openSource` on the
retired IPCC page. `/art/` is short, already in `sitemap.xml` and submitted
to Search Console, and no reader sees a key name. **Do not rename either for
tidiness**, and do not read the mismatch as leftover from an unfinished
rename. German: **Bibliothek**, which keeps the menu to single words:
*Intro · Arbeit · Bibliothek*. `nav.art` is also the page's `<h1>`, so the
label and the heading always move together.

⚠ **GitHub and Google Scholar are gone from the Person JSON-LD `sameAs`** —
an explicit decision, not an oversight. `sameAs` holds Wikidata
(`Q140798347`) and LinkedIn only. The Library page's Code cards now link out
to six GitHub repositories, and **that is not a reason to put GitHub back in
`sameAs`**: those are links to individual projects, not a claim that the
profile is the same entity. Do not "restore" either one.

## Workflows

### Updating copy

1. Edit `i18n.js` — **both** `en:` and `de:`.
2. `python3 build-i18n.py` — rewrites the English fallbacks from `en:` and
   regenerates the whole `de/` tree from `de:`.
3. `node validate.js`, then commit `i18n.js`, the English pages and `de/`
   together.

Forgetting step 2 fails CI by design. ⚠ `og:`/`twitter:` tags carry no i18n
attribute, so they do **not** follow — hand-edit them in the same pass.

### Updating structure (HTML / CSS)

Edit the **English** page (`index.html`, or `private-src/art/index.html` for
the Library — never `art/index.html`, which is ciphertext), then run
`build-i18n.py` to mirror it into `de/`. Never hand-edit `de/`.

### Working on the Library page (`/art/`)

⚠ **The Library is password-protected with StatiCrypt (Oct 2026).** The repo
is public, so the plaintext must never be committed:

| File | What |
|---|---|
| `private-src/art/index.html` | **the real source** — gitignored, edit this |
| `private-src/.staticrypt-password` | the password, one line — gitignored. **Never write it into this file, a commit message or any tracked file** |
| `art/index.html`, `de/art/index.html` | StatiCrypt output, committed. Never hand-edit |

`build-i18n.py` does the whole job: `PRIVATE = {'art/index.html'}` makes it
read the source from `private-src/`, write the refreshed English plaintext
back there, and encrypt both languages (pinned `staticrypt@3.5.4` via npx,
English/German prompt text in `PROMPT`, a fixed non-secret `SALT` so
"Remember me" survives rebuilds, 30-day remember). It aborts **before**
deleting `de/` if the source or the password file is missing.

⚠ **`private-src/` exists only on Jimeno's machine** — not in git, not on
GitHub. Losing it loses the editable Library; recovering means decrypting
the committed page with `npx staticrypt@3.5.4 <file> --decrypt --config
false --salt <SALT from build-i18n.py>` and the password (without `--salt`
it fails with "could not decrypt"). Copy it by hand when switching
machines, like `_originals/`.

⚠ **Only the HTML is protected.** Photos, stills and other files under
`assets/` are public at their URLs, and every earlier plaintext version of
`art/index.html` stays readable in git history. To change the password, edit
the password file and re-run `build-i18n.py`.

`validate.js` skips any page containing `staticrypt-html`, and `/art/` is
out of `sitemap.xml` because crawlers would only index the prompt. Before
committing, check `grep -c Ledgerline art/index.html` is `0`.


`/art/` is **one page, four parts, in this order: 01 Code, 02 Text, 03 RGB
(the photographs), 04 Video** — each a plain `<section class="art-part">`: a
numbered eyebrow, one row of cards, one caption line. The order is Jimeno's;
Music used to be part 01 and Photography 02 until he reordered them and
folded the music video into Video. The base `section` rule supplies the hairline between them and
`section:first-of-type` keeps `.page-intro` borderless, so the parts carry no
layout CSS beyond `.art-part .eyebrow { margin-bottom: 18px }`, which pulls
each label down onto its media so the pair reads as one block.

- **Code**: seven app cards, each an outbound link to a GitHub repository.
- **Text**: seventeen publication cards, each an outbound link to the paper.
- **RGB** — the photographs; the key is still `nav.photography`, same call as
  `nav.art`: 8 photos from `assets/photography/`, in a **horizontal
  scroller**, not a grid. The `app.js` lightbox binds to `.photo-grid
  figure[data-full]`; `cursor: zoom-in` is the only affordance, since no
  prose tells people to click.
- **Video**: five cards, newest first, each labelled Lecture, Promotion or
  Concert.

⚠ **To drop a photo, delete it from `_originals/` too.** The gallery markup
is generated, so pulling a `<figure>` and the two JPEGs is only half the job
— the next `build-gallery.py` run rebuilds the list from `_originals/` and
brings the photo straight back. ⚠ **Five originals still need deleting on
Jimeno's machine**: `photo-05` (removed earlier) and `photo-06`, `-12`,
`-13`, `-16` (the karst reflection, the cyclist, the night bridge, the
park — removed at his request). Until they go, the next `build-gallery.py`
run republishes all five. Remaining: `01 02 04 07 10 11 14 15`.

⚠ **The page has no prose at all, and that is the design.** The whole page is
the h1, four numbered eyebrows, four rows of cards and four caption lines.
Removed in stages: three paragraphs (`v2.music.p1`, `v2.photo.p1`,
`v2.photo.p2`), the `.gear-list` camera aside, and finally the lede
(`v2.art.lede`, "Music I have recorded, and photographs I keep coming back
to.") — the h1 already says what the page is. `.art-text`, `.gear-*` and the
last use of `.page-lede` went with them. **Do not add explanatory prose
back.**

#### The concert card (the music video)

⚠ **There is no Music part any more.** The music video is the last card in
the Video row; its own part, with its eyebrow and *Clip · Summer 2025*
caption, went in the reorder, along with `nav.music` and
`v2.music.caption.kind`. Its category label is *Concert* (DE *Konzert*;
it read *Music video* until Jimeno renamed it)
(`v2.clip.desc`, the key's name surviving from when it was a descriptor
line). Everything below still describes the card itself.

⚠ **The music video used to be an inline YouTube iframe, and the embed is
gone on purpose.** It was a full-width 16/9 block — the most prominent thing
on a page where it is the least prominent part. It is now a single
`.app-card.clip-card` linking to `youtu.be/CjSOICJPt3E`, which cut `/art/`
from 2772px to 2498px at 1440x900 and made Music look like the three rows
under it. **Do not restore the embed without being asked.** `.video-wrap` is
still in `style.css`, unused, so restoring one does not mean rewriting it.

**The card leads with the video's own still**, full-bleed across the top of
the square (`.clip-shot`, whose negative margins undo the card padding),
with a drawn play glyph over it and the text below. It is the only card that
leads with an image rather than a `currentColor` line drawing, so
`.clip-card .app-repo` gets `margin-top: auto` to do the job `.app-mark`'s
`flex-grow` does elsewhere.

⚠ **The still is hotlinked from `img.youtube.com`, not committed**, because
`img.youtube.com` is blocked by the session egress proxy and no session here
can download it. That puts one third-party *image* back on the page — no
script, no cookies, no main-thread cost, nothing like the iframe. `src` is
`maxresdefault.jpg` with an inline `onerror` falling back to
`hqdefault.jpg`: maxres exists for any upload at 720p or better but is not
guaranteed, hqdefault always is, and `object-fit: cover` crops hqdefault's
4:3 letterbox away. **If a self-hosted still is ever wanted, Jimeno has to
supply the frame** — put it in `assets/`, point `src` at it and drop the
`onerror`. ⚠ A hotlinked still also silently follows the video: re-cut the
upload and the card changes with no commit here.

#### The photo scroller

⚠ **`.photo-grid` is a flex row that scrolls sideways, and the class name is
a lie kept on purpose.** It was a 3-column CSS grid; it is now
`display: flex; overflow-x: auto` with `scroll-snap-type: x proximity`,
fixed-width figures (320px, 260px under 901px, 72vw under 521px) and a
themed thin scrollbar. The name stayed because **`app.js`'s lightbox and
`build-gallery.py` both key off `.photo-grid`** — renaming it means touching
the generator and the runtime, for nothing a reader sees. Gone with the grid:
`grid-template-columns`, the 2-column and 1-column breakpoints, and the
`figure:last-child:nth-child(3n + 1) { grid-column: 2 }` orphan-centring
rule, which has no meaning in a single row.

It bought back real vertical space — the page went **2823px → 1714px at
1440x900 and 5116px → 1197px on a 390px phone**, which is what the scroller
was for.

⚠ **`.shell`'s content track is `minmax(0, 1fr)`, and that is load-bearing
for the scroller.** A bare `1fr` track has `min-width: auto`, so it is sized
by its content's *min-content* width — and a flex row of 12 fixed-width
thumbs has a min-content of 3480px. With plain `1fr` the content column blew
out to that width, `overflow-x: auto` never engaged, and the whole page
scrolled sideways on a phone. The `0` floor is what lets the scroller clip.
Both the desktop and the ≤900px `.shell` rules carry it. **Do not "simplify"
either back to `1fr`.**

The container takes `role="region"` + `tabindex="0"` (via
`data-i18n-aria="nav.photography"`, which reads *RGB* in both trees) because a
scroll container whose children are not focusable cannot be reached by
keyboard at all.

#### The Code cards

Seven app cards, one per repository. They share the photo scroller's
mechanics through grouped selectors (`.photo-grid, .app-row, .pub-row { … }`),
so a change to the scroll behaviour reaches all three rows.

⚠ **`.app-row` / `.app-card` are the shared *link-card* classes, not
Code-only** — the Video row (talks and the music video) uses exactly the
same two. The name is as much of a half-truth as `.photo-grid`, and kept for the
same reason: a third near-identical pair of classes would triple every
grouped selector for nothing a reader sees.

⚠ **The container is `.app-row`, never `.photo-grid`.** `app.js` binds its
lightbox to `.photo-grid figure` and `build-gallery.py` rewrites whatever
sits between the GALLERY markers inside a `.photo-grid`. Putting the cards
in a second `.photo-grid` would hand them to one or both.

⚠ **The tiles are CSS and inline SVG, not generated images.** The obvious
route was `appendix-og-image.py` again — draw six JPEGs. That would have
been wrong twice over: a drawn tile carries baked-in dark tokens and sits on
the light palette as a hole, and the app names would be pixels no crawler
and no screen reader can read. Everything on a card is live text and a
`currentColor` line drawing, so both themes and both languages come free.
**Do not "upgrade" these to images.**

The names are invented — *Bayes Atlas*, *Ledgerline*, *Nudge Meter*,
*Windrunner*, *Climascope*, *Gradient*, mapped to `HBLM-USA`, `FineBank`,
`BSTS-SG`, `WoW-SG`, `DEG-USA` and `EnthalpyGradients`. ⚠ **The mono repo
name on each card is what makes an invented name checkable — do not remove
it for tidiness.** The marks are original abstract geometry (a bell curve, a
bar rail, a step change, wheels under a gust, a projection fan, stacked
bands); each says what the project does without borrowing anyone's logo.

**Six of the seven are `jimenofonseca/*`; the seventh is
`architecture-building-systems/CityEnergyAnalyst`**, added on request after
the first six shipped. ⚠ **That card is titled with the project's real
name, *City Energy Analyst*, not an invented one** — it was *Urban Twin*
until Jimeno renamed it; the six `jimenofonseca/*` cards keep their
invented names. ⚠ **That card alone prints `owner/repo`** — the
others print the bare repository name, because printing `JIMENOFONSECA/` six
times is noise, while hiding CEA's owner would imply it is his repository
rather than the ETH chair's, which he co-created. `.app-repo` carries a
two-line `min-height` so the one wrapping label does not lift its card's
name out of line with its neighbours, and `.app-card .app-desc` reserves
two lines for the same reason: Jimeno's longer descriptors for Bayes Atlas
(*Bayesian hierarchical learner for energy forecast*) and Nudge Meter
(*Bayesian deep metalearner for behavioural change*) wrap, and lifted those
names ~19px above the rest. ⚠ Those two descriptors are his wording, with
*behavioural* in the site's British spelling where he wrote *behavioral*.

Still deliberately absent: the forked `causalimpact` and this website's own
repository.

#### The Text cards

Seventeen publication cards in a third scroller, `.pub-row` / `.pub-card`,
sharing the same square and the same scroll mechanics as the Code cards. The
insides differ: a drawn mark (`.pub-mark`), a mono year in `--accent`, the
title filling the card, the venue closing it, and the card links out — the same contract as the
repository name on a Code card, one click to check the claim.

**Where the list came from.** ⚠ Google Scholar, OpenAlex, Crossref, Semantic
Scholar, doi.org and research-collection.ethz.ch are **all blocked by the
session egress proxy**, so no session can pull the profile itself. The list
on the page was transcribed from a **PDF of the Scholar profile that Jimeno
exported and uploaded**. If it needs extending, ask him for a fresh export
rather than trying to fetch one.

⚠ **It is a curated subset of a 57-entry profile, and the caption says
"Selected".** Left out on purpose:
- **Zenodo software releases** — five `CityEnergyAnalyst` version DOIs and a
  `RegionalEnergyAnalyst` one. That software is already the Code section;
  listing its releases as publications would pad the row.
- **Cooling Singapore technical reports** — eight deliverables, grey
  literature rather than publications.
- **Short conference pieces** (several `Energy Procedia` papers, workshop
  and symposium items) and one 2010 student project.
- ⚠ **Two journal articles whose titles Scholar truncated with an ellipsis**
  — the 2017 *livability of spaces* paper and the 2013 *Novel approach for
  decentralized energy supply …* paper. **They are missing because a
  truncated title is a wrong title, not because they do not count.** Add
  them the moment someone supplies the full titles.

**Linking.** Six cards point at a **verified DOI** (or, for the thesis, the
ETH Research Collection handle); the other eleven point at a Google Scholar
search for the exact quoted title. ⚠ **Never invent a DOI to make the set
uniform.** A Scholar title search always resolves; a guessed DOI silently
sends a reader to someone else's paper.

⚠ **No citation counts on the cards.** The Scholar export has them, and they
fail the same test the OG card applies to a job title: they expire. The year
and the venue cannot.

**Each paper has its own line drawing**, added at Jimeno's request because
the Code marks "look very nice". Same idiom — 64x64 viewBox,
`currentColor`, 1.5px strokes, original abstract geometry — and each says
what the paper is about: a life-cycle loop round a substation bay, two
towers with a dashed twin of their line, a sun over blocks, a citation
network, a projection inside its uncertainty band, a radial feeder, a
street grid with one network run traced through it, an open book for the
thesis, and so on. They are matched to cards by a fragment of the title in
the build script, not by position, so reordering the row cannot shuffle
them. ⚠ **A new paper needs its own drawing**; do not reuse one.

⚠ **The marks are top-aligned and smaller than the Code ones** (64px, 44px
at ≤900px) — these cards carry up to five lines of title, and at 260px the
fullest leaves ~65px. Top-aligning keeps every year and title at one
height across the row, where centring them in spare space as `.app-mark`
does would scatter them. The ≤900px override sits *after* the base rules,
for the same equal-specificity reason as the Video cards'.

⚠ **Titles are never translated or trimmed.** A paper's title is its title
in both trees, and `-webkit-line-clamp: 9` on `.pub-title` is a guard
against a future monster, not a design — nothing reaches it today.

#### The Video cards

The concert card's anatomy, repeated: `.app-row` of `.app-card.clip-card`,
a 16/9 still on top, the title, then **one grey mono line: category,
publisher, year** (`LECTURE · ETH ZÜRICH · 2025`). The year lives in the mono line, not the
title, so every card carries it in the same place. ⚠ **The label is the
publisher Jimeno names, not the platform**: the BIM talk reads `AXPO` and
the course `CITY ENERGY ANALYST` although both are YouTube links; only the
concert still says `YOUTUBE`. Do not "correct" those to the host.

**The category leads the grey line** — Jimeno's call, after two other
placements were tried and dropped: a line under the title (it landed at a
different height on every card and crowded the publisher) and an accent
label above the title (he preferred it grey and with the publisher). **Do
not move it back out.** Categories are his: *Lecture* (DE *Vortrag*),
*Promotion*, *Concert* (DE *Konzert*), each a `data-i18n` span
inside `.app-repo`. ⚠ **German for Promotion is *Imagefilm*, not
*Promotion*** — in German a *Promotion* is a doctorate, which on this site,
beside `Dr. sc. ETH Zürich`, would read as a claim.

⚠ **The separators are glued with `&nbsp;`** — `Lecture&nbsp;· ETH
Zürich&nbsp;· 2025&nbsp;↗` — so a line can only break *after* a dot.
Without it the City Energy Analyst card, the one long label, wrapped with
the `↗` alone on its second line. It now breaks as `PROMOTION · CITY
ENERGY ANALYST ·` / `2022 ↗`.

⚠ **Video cards are nearly full.** At 320px the still, a two-line title and
a two-line grey line leave ~26px; at 260px (≤900px) they met with no gap,
which is why a media block **after** the clip-card rules drops the title to
17px and the still's margin to 12px there. (It sat in the earlier
breakpoint block first and did nothing — the later rules win at equal
specificity.) A three-line title will not fit. `.clip-card .app-repo` sets
`min-height: 0`, since the Code row's two-line floor would add an empty
line on every one-line card.

**Ordered by year, newest first**, as the Text row is; within 2025 the two
lecture parts stay together, then the concert:

| Card | Category | Link | Year |
|---|---|---|---|
| *From Code to Company — What have we built?* | Lecture | ETH `DTLiuDe91xF` | 2025 |
| *From Code to Company — What is next?* | Lecture | ETH `LHD7ZDvZ9DI` | 2025 |
| *Concert X-Band Zürich* | Concert | YouTube `CjSOICJPt3E` | 2025 |
| *Integrating BIM and digital twins at Axpo* | Promotion | YouTube `S84aLW_PXXY` | 2024 |
| *City Energy Analyst executive course* | Promotion | YouTube `5uJvzQDoz30` | 2022 |

All titles are Jimeno's own wording, except the BIM card's, which is the
caption that video had on the retired `digital-transformation` page and may
not be its published title. `fctc` in the ETH path is **From Code to
Company: Energy Tools That Power the Future**, a 2025 event run by
Superurbana; the two cards are one talk recorded in two parts.

⚠ **The two From Code to Company cards use self-hosted stills Jimeno
supplied**, because `video.ethz.ch` has no predictable thumbnail URL and is
blocked by the session egress proxy:

| Card | Still | Drawn play glyph? |
|---|---|---|
| *What have we built?* | `assets/video/from-code-to-company.webp` (1846x992, the event's title slide) | **No** — the frame already has the ETH player's play button in it; drawing ours too gives two concentric buttons |
| *What is next?* | `assets/video/from-code-to-company-what-is-next.webp` (2000x1095, Jimeno on stage) | Yes, like the YouTube cards; it sits on his chest, clear of his face |

So the pair is deliberately inconsistent about the glyph — **do not "fix"
it** without a clean frame for *What have we built?*. `.clip-shot.blank`
(an empty 16/9 panel with the glyph in `--accent`) is still in `style.css`
for the next ETH talk that arrives without a frame.

**Two YouTube cards are self-hosted too**, with frames Jimeno supplied in
place of YouTube's thumbnails, so they have no `onerror` fallback and still
draw the play glyph:

| Card | Still | Note |
|---|---|---|
| *City Energy Analyst executive course* | `assets/video/city-energy-analyst-course.webp` (1479x825) | inline `object-position: left center` spends the `cover` crop on the right edge, where a sliver of the next frame survives; burnt-in subtitle *how to plan a low carbon city.* |
| *Integrating BIM and digital twins at Axpo* | `assets/video/bim-digital-twins-axpo.webp` (2000x1125, exactly 16/9) | burnt-in German subtitle; the glyph lands on the window, clear of every face |

⚠ **Only the concert card still hotlinks `img.youtube.com`** (as described
under the concert card). Four of the five Video stills are now committed
files in `assets/video/`.

⚠ **One more video he supplied is held back** —
`youtube.com/watch?v=lFmHrS78vRg` — because nobody here could see what it
is and search finds nothing for the ID. Add it when he sends a title; do
not invent one.

Talk titles are not keyed, for the same reason paper titles are not.

### Updating the photo gallery

```bash
# 1. Drop full-size originals (any size, any name) into:
open assets/photography/_originals/

# 2. Generate web-size fulls + 600x600 thumbs AND rewrite the <figure> blocks
#    between the GALLERY-START / GALLERY-END markers in private-src/art/index.html,
#    then re-encrypt with: python3 build-i18n.py
python3 build-gallery.py

# 3. Commit
git add assets/photography/ art/ de/ && git commit -m "Update photo gallery" && git push origin main
```

Uses macOS native `sips`, no ImageMagick. `_originals/` is gitignored.

⚠ **`build-gallery.py` writes into `private-src/art/index.html`** (the
Library's plaintext source), so run `build-i18n.py` after it to re-encrypt.
If you ever restore `/photography/`, move the target back, or the generator
silently updates a page nobody serves.

### The /CVR/ page (password-protected CV)

`jimenofonseca.com/CVR` serves a German CV for a job
application (Dec 2026); the company is deliberately not named in tracked files. **The PDF is never committed as a file** — the repo
is public, so a `.pdf` under the site root would be downloadable by anyone,
password page or not, and would stay in git history forever.
`build-cv.py` base64-embeds the PDF in a small page, StatiCrypt-encrypts it
into `CVR/index.html`, and the decrypted page rebuilds the PDF as a blob for
an inline viewer plus a *PDF herunterladen* link.

| File | What |
|---|---|
| `private-src/cv.pdf` | the CV — gitignored (`PDF` in `build-cv.py`) |
| `private-src/.cv-password` | its password — gitignored, **separate from the Library's**. Never write it into a tracked file |
| `CVR/index.html` | ciphertext, ~950 KB, committed. Never hand-edit |

To swap the CV: replace the PDF (or point `PDF` at a new name), run
`python3 build-cv.py`, commit `CVR/`. The page is German, English-only in
the sense that there is no `/de/CVR/`: `build-i18n.py` skips any
`staticrypt-html` page not in its own `PRIVATE` set, and `validate.js`
skips it too. It is noindex (in the prompt page, inserted after encryption)
and not in `sitemap.xml`. The URL is case-sensitive — `/cvr` is a 404.

⚠ **Run `build-i18n.py` only when something changed** — every run
re-encrypts the Library with fresh randomness, so it shows a diff on
`art/` and `de/art/` even when nothing did. Revert those with
`git checkout -- art/index.html de/art/index.html` if that is all it is.

### Adding a new page

Three things are required or CI fails: the English file, a `build-i18n.py`
run, and the page's two `<loc>` entries in `sitemap.xml`. Copy the inline
`<head>` script from an existing page too, or someone who chose light gets a
flash of dark on that page.

For anything large, build it as `art/index-new.html` / `index-new.html` with
temporary asset names, preview locally, then swap onto the canonical names
and fix the internal references — all in one commit.

### Local preview

```bash
python3 -m http.server 8080    # → http://localhost:8080/
```

`.claude/launch.json` defines the same for Claude's preview tool.

## Two language trees — one URL per language

English at `/` and `/art/`, German at `/de/` and `/de/art/`. Every page ships
its text as plain HTML in **one** language.

**Why:** Google indexes what is in the HTML and does not run a language
switcher — so while both languages shared one URL, every German string was
invisible to search, including to the German-speaking recruiters the `/de/`
tree exists for.

`i18n.js` is the only place copy lives (`en:` + `de:`, 31 keys each) and is
**build input, never served to browsers**. English pages are hand-authored
and `build-i18n.py` refreshes their fallbacks from `en:`; **`de/**` is
generated and must never be hand-edited** — the generator deletes and
rewrites the tree.

- Every page has a **self-referential canonical** and names `en`, `de` and
  `x-default` in its `hreflang` set, itself included. The set must be
  **reciprocal**: if German names English but not vice versa, Google
  silently discards the whole annotation.
- **`x-default` points at English**, the primary language.
- **No redirect by browser language.** Each URL serves one language always;
  the sidebar switcher links to the counterpart. Google advises against
  language-sniffing redirects, and one would contradict the canonical.

## ⚠ EN/DE parity — non-negotiable

**Every change to an English `i18n.js` key MUST update the German equivalent
in the same edit and the same commit.** Never defer "I'll do German later".

`grep -n "'your.key.name'" i18n.js` returns two lines — one per block. Edit
both. If you cannot write the German, ship a literal translation with a
`// FIXME(de)` comment rather than an English-only key.

⚠ Two traps. **On bulk edits, assert the change landed exactly twice** — a
regex requiring whitespace after the colon silently misses keys written
`'key':'value'`, which has caused a real one-sided edit here. And **parity
means *equivalent*, not *simultaneously edited***: "The Outcome" maps to
"Das Ergebnis" because German does not split Result/Outcome, so an English
rewording sometimes needs no German change. Do not "fix" those.

### What the tooling enforces, and what it does not

✅ `node validate.js` checks **2 pages** — the Intro in English and German
(the encrypted Library is skipped) — each
against its *own* language block, plus: EN/DE key parity; every `data-i18n`
key exists; exactly one `Person` JSON-LD per home page with a `url` matching
its canonical; a self-referential canonical and a reciprocal `hreflang` set
with a matching `<html lang>`; and that `sitemap.xml` lists **exactly** the
validated pages — that last one because the page list comes from a directory
scan while the sitemap is hand-written, so **add a page → add its `<loc>`**.
CI runs it on every push and PR.

❌ Nothing verifies the German is *good*, only that it exists — still a human
job. `data-i18n-html` keys are checked for existence only, so verify inline
markup by hand.

## i18n key conventions

31 keys per language. `nav.*` is the sidebar plus the four Library part
headings; `home.*` / `art.*` are per-page `<title>` and `<meta description>`;
`hero.h1` is the Intro heading (the name); `about.bio` is the bio; `v2.*` is
everything else — the four caption kinds, the seven `v2.app.*` card
descriptors, the three video categories (`v2.video.lecture`,
`v2.video.promo`, and `v2.clip.desc` for *Concert*) and the chrome
(`v2.theme.label`, `v2.lang.label`, `v2.menu.open`). The `v2.` prefix is an
artefact of an old redesign, not a version scheme.

⚠ **The app names and the publication titles are deliberately not keys.**
"Bayes Atlas", "Ledgerline" and the rest are invented proper nouns that read
the same in both languages, and a paper's title is the title of that paper
in every language — translating one would name a work that does not exist.
Both sit in the HTML; only the descriptor line under an app name is keyed.

Every key MUST exist in both blocks; `node -c i18n.js` after editing.
`data-i18n` sets `textContent`, `-html` sets `innerHTML`, `-content` sets a
`<meta>`'s `content`, `-aria` sets `aria-label`.

## ⚠ HTML fallbacks must match the `en:` values

Every `data-i18n` element carries hardcoded fallback text and every
`data-i18n-content` a hardcoded `content` attribute. **Crawlers index that
fallback** — Google never runs `applyLang()`. So `build-i18n.py` rewrites
them from `en:`; never hand-patch the HTML.

Skip the generator and the site serves two versions: current copy to
visitors, superseded copy to search engines and LinkedIn's scraper. That
happened — the publications page advertised "an h-index of 20" to Googlebot
long after the visible text moved on. `validate.js` catches it now.

## Social meta & structured data

Both pages carry `<link rel="canonical">`, Open Graph (`og:type`,
`og:site_name`, `og:locale`, `og:url`, `og:title`, `og:image` +
width/height/alt) and Twitter card tags, all pointing at
`https://jimenofonseca.com/assets/og-image.jpg` (1200x630).

⚠ **Every description on the site is the string `Jimeno Fonseca`** — all
twelve of them: `<meta name="description">`, `og:description` and
`twitter:description`, on both pages in both languages. `home.title` and
`art.title`'s page name aside, the titles are the same. This is deliberate
and was arrived at twice.

They used to read "Jimeno Fonseca turns digital technology into lasting
capability. Head of Digital Engineering at Axpo Grid, …" — the retired
slogan plus the job title, stripped from the hero, the sidebar, the share
card and the title tag, with the metadata as the last place it survived.

⚠ **They were briefly deleted outright, and that was wrong.** Removing
`og:description` does not give LinkedIn nothing — it makes LinkedIn **scrape
the page body instead**, so the card quotes the bio (Axpo, the PhD, the lot)
with no control over which sentence it picks. A deliberately minimal
description is the only way to suppress that. **Do not remove them again.**

The Person JSON-LD keeps **no** `description`: nothing scrapes it, so it has
no fallback to suppress, and a copy of `name` would be noise. The entity
still carries name, url, image, jobTitle, worksFor, alumniOf, knowsAbout and
sameAs.

⚠ **The SEO cost is accepted.** `<title>` is the strongest on-page signal
there is, and the home page no longer matches a query like *"digital
technology leader energy"*; nothing in the metadata carries those keywords
now. A name search is unaffected, or slightly better, since the title is
exactly the query. **Do not "restore" the positioning line.**

⚠ **Four keys now share the `en:` value `Jimeno Fonseca`** — `hero.h1`,
`home.title`, `home.desc`, `art.desc`. `translate_static_meta()` builds its
reverse map with `setdefault`, so the first one wins (currently `art.desc`)
and the rest are unreachable through it. That is harmless only because all
four have the *same* German value. **Give any one of them a different German
string and a static `og:` tag on some other page will silently pick up the
wrong translation.** If that day comes, disambiguate the English values or
give the tag its own key.

- ⚠ **The `og:`/`twitter:` tags are deliberately static — never wire them to
  `data-i18n`.** Scrapers run no JS, so an i18n attribute buys nothing and
  doubles the parity burden. The flip side, and the thing that keeps biting:
  **when an `i18n.js` key changes, the social copy does not follow.** Edit it
  by hand in the same pass. `build-i18n.py` translates these into German by
  exact reverse-lookup of the `en:` values, so the English tag must match its
  key's value verbatim or the German card silently stays English.
- ⚠ **Exactly one `Person` JSON-LD block, on `index.html` only.** It is the
  entity anchor; a second block hands Google conflicting claims about the
  same person. That has happened once — a hand-edit added one at the top of
  `<head>` while the original sat further down. Its `url` must match the
  page's canonical exactly (no `www.`, keep the trailing slash).
  `validate.js` enforces both. `sameAs` holds Wikidata (`Q140798347`) and
  LinkedIn; GitHub and Google Scholar were removed deliberately.
- ⚠ **No location anywhere.** The footer's "Zürich, CH", the JSON-LD
  `homeLocation` and the city in `og:image:alt` were all removed on request.
  `homeLocation` is a genuine local-SEO signal for a Zürich-based candidate,
  so it is the kind of thing a later session will want to "restore" — don't.
  The only Zürich left is **ETH Zürich**, which is a degree, not an address.

Regenerate the share card with `python3 appendix-og-image.py` (needs
`pillow`, `fonttools`, `brotli`; pulls Inter Tight from npm so the card
matches site typography). ⚠ **It reads `assets/portrait.jpg` and crops a
panel of it**, so swapping the portrait silently staled the card until this
was noticed — regenerate it in the same commit, always.

The card is **dark** (the exact `:root` tokens) and carries the domain, the
name, `Dr. sc. ETH Zürich` beneath it, and the portrait. No rule: a hairline
with nothing under it reads as a cut-off card rather than a deliberate one.
The card stays dark whatever the site toggle says — it is a generated JPEG.

⚠ **The portrait is pasted as a whole circle through a mask, not cropped
into a panel.** It used to be a full-bleed 430px column, which sliced the
left and right off a circular avatar. It is now centre-square-cropped,
scaled to a 470px diameter and pasted through a 4x-supersampled elliptical
mask. The mask does two jobs: it shows the complete circle, and it drops the
source's pure-black corners, which would otherwise sit on the card's
`#0c0c0c` as a faint but visible rectangle. The vertical hairline went with
the panel.

⚠ **Everything that could go stale is deliberately absent**, because
LinkedIn caches OG images hard and a wrong card outlives the correction:

| Out | Why |
|---|---|
| slogan | It led with "I turn technology into lasting capability." over a strapline found nowhere on the site. The card was the last place that survived the reduction. |
| company | Neither the employer nor Superurbana. |
| job title | Would go out of date on every promotion. |
| | **but a conferred degree is not a job title** — `SUB` reads `Dr. sc. ETH Zürich`, which can no more become untrue than the name can. That is the test for anything added here: not "is it a credential" but "can it expire". |
| city | Removed from the footer, the JSON-LD `homeLocation` and `og:image:alt` on request; this is the most public surface of the four. |

A name is the one thing that cannot become untrue. **Do not add copy back.**
`og:image:alt` is just `"Jimeno Fonseca"` so it describes what the image
actually shows.

After changing meta or the card, re-scrape at
<https://www.linkedin.com/post-inspector/> and validate at
<https://search.google.com/test/rich-results>.

### When the job title changes

`Head of Digital Engineering` sits in four places — change them together,
EN **and** DE: `i18n.js` → `home.desc` and `about.bio`; and `index.html`'s
JSON-LD (`jobTitle`, `description`) and `og:`/`twitter:` descriptions.

⚠ **Re-derive that list if the pages change shape.** It has been wrong twice
— it once carried two keys that rendered on no page at all, and it listed
`v2.role` after the sidebar role line was deleted.

**The sidebar carries the name only** — the `Digital Engineering — Axpo
Grid` role line was removed from the brand block on both pages and `v2.role`
deleted, so nothing states the title above the fold any more; it survives
only in the bio and the metadata.

⚠ **The bio still names Axpo**, so the employer-disclosure rules still bite
even with the case studies gone: never publish Axpo revenue, margin, pricing
method or internal headcount; budget *scope* is Jimeno's own authority and is
fine as a band; never call the role a "department" / "Abteilung"; name the
issuing body on every credential. **A claim with no number in it can still be
disclosure** — "revenue-generating" and "OPEX liability" survived two sweeps
that were only looking for figures. Full reasoning in
`docs/retired-site.md`.

⚠ **The current bio (Oct 2026) says he and his teams "spearhead digital
transformation programs, new digital products and services and the
maintenance of enterprise-technology"** — Jimeno's own wording, replacing an
earlier "builds and commercialises digital & IT products and services" that
he had kept after it was flagged as a disclosure-style claim. **Do not strip
or reword it in a confidentiality sweep**; raise it with him instead. The bio's other wording is his too, apart from three edits he
approved: "and co-founder of Superurbana" → "and co-founded", "member of
CIGRE's work" → "a member of CIGRE's working group", "asset-management" →
"asset management". It says *co-founded*
for both the City Energy Analyst and Superurbana, which supersedes an
earlier "founder and developer everywhere" instruction.

## The Intro page

An `<h1>`, one paragraph, and the portrait. That is all it is meant to be.

⚠ **`hero.h1` holds the name, not a slogan.** It used to read "I turn digital
technology into lasting capability.", with `hero.p` as a supporting lede;
both went in the reduction. An `<h1>` was *kept*, with the name in it,
because this page is now the site's entire search surface and a home page
with no heading is a real defect. **Do not read the sparse hero as
unfinished**, and do not add a tagline unless asked. Gone with the slogan:
the `page-eyebrow`, the `bio-label`, and the portrait's `figcaption` (it held
the name, which the `h1` now says centimetres away). `#bio` stays so old deep
links land.

⚠ **The `#recently` section held nine LinkedIn embeds. Do not bring them
back** — unfiltered, aged badly, duplicated a surface that already exists,
and ~7.5s of script evaluation on a mid-range phone.

### The portrait, and the dead space under it

`assets/portrait.jpg` — **809x809, shown as a circle.** No caption, no JS.

⚠ **The hero portrait is round by CSS.** The current file (Oct 2026) is a
square-cropped photo with a real background; the circle is the
`border-radius`. The previous file was a circular avatar on a pure-black
field, which is where the round treatment came from. In the old 3:4 box, `object-fit:
cover` cropped 25% off its sides *and* left the black corners showing, which
is glaring against the light palette. `.hero-figure img` therefore carries
`aspect-ratio: 1/1` + `border-radius: 50%`, which clips the corners away
entirely so the circle sits on whichever page background is active.

**If a future portrait is a plain rectangle again**, drop the
`border-radius` and put `aspect-ratio` back to `3 / 4` with
`object-position: center top` — the layout was originally built for a 3:4
portrait and reads better with one. Match `width`/`height` on the `<img>` to
the real file either way, and bump the `?v=N` on its `src`.

⚠ **`main.content` is stretched to 100vh whatever is on the page**, because
`.shell` carries a `min-height: 100vh` and the sticky sidebar is
`height: 100vh`. On a one-section page the whole surplus lands below the
content — measured at 1440x900 with the old 3:4 portrait: 64px of section
padding, **196px of empty stretched content box**, and 96px of main padding.

`main.content:has(> .hero)` therefore drops its `.hero` padding-bottom and
trims its own to 56px. **The `:has()` scoping is load-bearing** — the
Off-the-clock page has real sections and must keep `display: block` and its
96px padding.

⚠ **It used to centre the hero in that surplus, and that was reverted.**
Centring balanced a tall 3:4 portrait, but the portrait is now a 440px
circle — ~150px shorter — so centring pushed the whole page down and read as
sagging on a big screen. Top-aligned now: `h1` sits at 64px at every viewport
height, and the slack all collects at the bottom, which is simply how a short
page looks. **Do not reintroduce `justify-content: center` here** unless the
portrait goes back to being tall.

⚠ **Whitespace below the content is expected and is not a bug.** The page is
a heading, a paragraph and a picture inside a 100vh frame; there is simply
less content than viewport. Do not chase it with centring, a taller
portrait, or extra copy.

## Page transition

A 220ms cross-fade, done by the browser. Four rules in `style.css` and **no
JavaScript at all**:

```css
@view-transition { navigation: auto; }
::view-transition-old(root), ::view-transition-new(root) { animation-duration: 220ms; }
.sidebar { view-transition-name: sidebar; }   /* holds still across pages */
@media (prefers-reduced-motion: reduce) { @view-transition { navigation: none; } }
```

Cross-document view transitions need the at-rule in **both** documents,
which they get by sharing `style.css`. Unsupported browsers (Firefox, for
now) navigate instantly — normal web behaviour, and no worse than before.

⚠ **This replaced a ~2s "hyperspace jump"** — a JS overlay of 120 stretching
star streaks plus an arrival deceleration: 109 lines of `app.js`, ~135 of
`style.css`, its own theme tokens, and a `sessionStorage` flag read before
paint. **Its real cost was 1150ms added to every navigation**, because the
click handler let the animation finish before navigating. Gone, with
`docs/hyperjump.md`; git history has both.

It also took `isInternalNav()` with it, so nothing intercepts link clicks
now. If you ever reintroduce that, it existed to exclude cross-origin links
and `target="_blank"` so the Work link never triggered the effect.

## Mobile performance

Measured on an emulated Pixel 5, 4x CPU throttle, third party answering in
800ms. Two changes did nearly all the work: the non-blocking font stylesheet
took FCP from ~1,100ms to ~330ms, and deleting the LinkedIn embeds removed
~7.5s of the 11.5s main-thread total.

- **The Google Fonts stylesheet must stay non-blocking.** A third-party
  `<link rel="stylesheet">` in the critical path holds first paint for a full
  round trip. It loads as `media="print" onload="this.media='all'"` with a
  `preload` warming the request and a `<noscript>` fallback; `display=swap`
  keeps text readable meanwhile. **Do not "tidy" this into a plain link.**
- **Only request weights that exist in `style.css`** — 300, 400, 500.
- **gtag loads on the `load` event**, queueing into `dataLayer` first so the
  pageview is not lost. In the head it cost a 171ms forced reflow.
- The portrait carries `width`/`height`, `fetchpriority="high"`,
  `decoding="async"` and an explicit `aspect-ratio`, so CLS is 0.

Still open, needing macOS `sips`: `/art/`'s gallery thumbnails are ~4x
oversized (~1.3 MB across 12 files).

The portrait sits in a 440px CSS box, which is 880 device px on a 2x display;
the file is 809px square, so it is close enough and wants no `srcset`.
**Keep replacements around 800-900px on the long edge** to hold that.

⚠ **`style.css` keeps many dead rules** after the reduction — `.principle*`,
`.proof*`, `.outcome*`, `.cs-*`, `.page-nav`, `.page-stats`, `.page-actions`,
`.cta-link`, `.bio-label`, `.feed-more`. Left alone on purpose: one cached
file, zero runtime cost, and a blind prune risks the **runtime-created**
classes that look dead to a grep — `lightbox`, `lightbox-caption`,
`lightbox-close`, `lightbox-nav`, `open`.

## Common gotchas

- **Edited `i18n.js` and forgot `build-i18n.py`** — `validate.js` fails with
  `stale-fallback`. Run the generator; do not hand-patch HTML.
- **Hand-edited something under `de/`** — the next generator run silently
  discards it. German copy lives in `i18n.js`, nowhere else.
- **The inline `<head>` script is load-bearing again.** Its only job is
  applying a stored *light* choice before paint, so someone who picked light
  does not get a flash of dark. It no longer does language detection (that
  went with the runtime `i18n.js`) or the hyperjump arrival flag (with the
  hyperjump). **A new page must copy it.**
- **Absolute asset paths** (`/style.css`, `/app.js`) so they resolve from any
  nested directory.
- ⚠ **`style.css` and `app.js` carry `?v=N` — bump it when their behaviour
  changes.** Both are still fetched at runtime, and GitHub Pages serves them
  with `Cache-Control: max-age=600` and no way to change that without a CDN.
  Unversioned, a returning visitor keeps running the old JS for up to ten
  minutes. That bit us the moment the hyperjump was deleted: the code was
  gone from `main`, Pages had deployed, and the effect still played from
  cache. Currently `style.css?v=16` and `app.js?v=4`; the portrait carries
  its own `?v=5`. (This line has been stale before — check the pages, not
  this sentence, before assuming a number.)

  There is **no pre-commit hook** doing this any more — the old one existed
  for `i18n.js` and went when `i18n.js` stopped being served. Bumping is
  manual, so a change to either file that visitors must see immediately
  needs the version bumped in **both** English pages, then
  `build-i18n.py`. Note also that a rebase fires no hooks, which is how the
  old scheme once shipped `v=38` twice.
- **`.gitignore` does not untrack.** Two videos committed *before* the ignore
  rules kept shipping — 92 MB published that no page referenced.
  `git rm --cached` fixed it. Add a large asset and later ignore it → check
  `git ls-files`, not the ignore rule. This frees the *published* site, not
  `.git`; the objects stay in history.
- **Photos in `_originals/` never reach GitHub** (gitignored). Copy the
  folder by hand when switching machines.
- **Pages rebuild lag**: 30–60s after a push. If a change still is not
  visible after that, check the deploy actually ran
  (`pages build and deployment`, not just CI) before assuming the code is
  wrong — and then check the browser cache, which is the likelier answer for
  `style.css` / `app.js`.

## Pushing

**Always `git push origin main`** — never the URL-with-embedded-token form.
Pushing to an explicit URL uploads the commits but leaves
`refs/remotes/origin/main` stale, so every local tool reports unpushed work
and Jimeno has to "push" again from GitHub Desktop to sync the ref.

The PAT is in the macOS Keychain via the `osxkeychain` helper, so plain
`git push origin main` just works. `git config http.postBuffer 524288000` is
already set for this clone — needed for 20+ MB photo batches.

**Credential troubleshooting and large-push symptoms:
`docs/deploy-and-git.md`.**
