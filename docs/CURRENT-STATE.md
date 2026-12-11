# Foresite — Current State

_Last updated: 11 December 2026_

## Where the code actually lives

Six branches exist and no single one has everything. This is the main source of
confusion and should be collapsed as soon as the eye is settled.

| Branch | Gaze frames | SEO files | Notes |
|---|---|---|---|
| `main` | 9 | no | **What is deployed.** 4 Sept. Ten commits behind. |
| `new-eye` | 19 | no | First clip ("SYSTEM_A", cool grey). |
| `new-eye-2` | 7 | yes | Second clip ("RODC LAFY", warm). |
| `spline-eye` | 7 | yes | `new-eye-2` plus the Spline layer. |
| `eye-smooth` | 7 | yes | **Current branch.** Was identical to `spline-eye`; now diverges. |
| `alexandraalenard-eye-smooth` | 19 | no | Created by GitHub from a web upload. Holds `index_1.html`. |

`eye-smooth` had zero commits of its own until 11 December — it was a second name
pointing at `spline-eye`, which is why checking it kept showing the Spline eye.

## Done

- Full marketing site built as a single `index.html` plus a `frames/` folder. No build
  step, no framework.
- Hero eye, three stages: human eye on landing, blink into the cyber eye on first cursor
  movement, iris follows the cursor, explosion scrubbed by scroll. Works on desktop, on
  phones (tap, with the iris drifting on its own), and under reduced motion.
- Hero rebuilt from the second eye clip (4 Sept): seven gaze positions, every frame
  registered so the face stays locked and only the iris moves.
- SEO and AI-visibility work (4 Sept): `robots.txt` separating live answer bots from
  training bots, `sitemap.xml`, ProfessionalService / Person / WebSite / FAQPage
  structured data, Open Graph and Twitter cards with a rendered share image, a matching
  404 page, security headers, one h1, nav tap targets above the WCAG 2.2 24px floor.
  **All of this is on `eye-smooth` and `new-eye-2` only — none of it is live.**
- Dimming wash over the hero removed; the footage now feathers into the page background
  at its four edges instead (canvas `feather()`, `FEATHER = 0.06`).
- **Spline removed entirely (11 Dec).** Layer, CSS, loader script and the 5 MB `spline/`
  folder are gone. See DECISIONS.md.

## Verified in a real browser (11 Dec, Chromium 1243, after the Spline removal)

- No console errors. The only 404 is `/favicon.ico` — the site has no favicon.
- No horizontal scroll at 1920, 1500, 1024, 768, 390 or 360px.
- All five hero nav links hit-testable; `.stage-ui` pointer-events back to `auto`.
- No broken internal anchors.
- All four hero stages render correctly: landing, blink, tracking, explosion.

## Blocking anyone seeing the site

**Vercel Authentication is ON for every `.vercel.app` address, production included.**
Anyone sent the link gets a Vercel login screen, and Google cannot crawl it — so the
sitemap, structured data and AI-visibility work are pointing at a locked door.
Fix: Vercel → foresite → Settings → Deployment Protection → turn Vercel Authentication
off.

## Known gaps

- **Seven placeholders still in `index.html`:** `[YOUR NAME]` ×3, `[YOUR TOWN/REGION]` ×2,
  `PLACEHOLDER@gmail.com` ×4, `WEB3FORMS_ACCESS_KEY_PLACEHOLDER`,
  `PLACEHOLDER-ADD-YOUR-ABN`. The contact form cannot send until the Web3Forms key is in.
- **The 5 September work is on no branch.** A separate Questions page, a split-out
  `styles.css` and four pricing tiers ($800 / $1,000 / $1,500 / $2,500) were delivered as
  `foresite-update.zip` and never unzipped. Recoverable if that zip is still in Downloads.
- No favicon.
- `sitemap.xml` lists one page, dated 4 September.
- Leftover `frame_000.webp` … `frame_047.webp` on some branches, unused.
- Vercel's free plan is non-commercial. Cloudflare Pages is free and allows commercial use.
