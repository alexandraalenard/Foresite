# Foresite — Next Tasks (in order)

_Last updated: 11 December 2026_

## 1. Look at the Spline-free hero  ← YOU ARE HERE

Spline is gone. The hero is the video eye alone: human eye → blink → cyber eye → iris
tracks the cursor → explosion on scroll. Committed and pushed to `eye-smooth`.

Check the Vercel preview for `eye-smooth`, or just double-click `index.html` in the
Foresite folder.

- [ ] Land without touching the mouse — a human eye.
- [ ] Move the mouse — one blink, then the warm cyber eye.
- [ ] Sweep left and right — the iris follows. It will STEP between seven positions
      rather than glide. That is the next thing to fix.
- [ ] Scroll — cuts to the explosion; "Ready to be found?" lands before the burst ends.
- [ ] No pale boxed eye at any point.

## 2. The new video

`frames/Cyber_eye_moving_left_right_ec35c1d8_1080p.mp4` is sitting in the frames folder,
untracked. Nothing has been done with it yet.

What to work out from it: how many usable gaze positions it yields, whether the blink and
an explosion are in the same clip (the current explosion is cut in from the first clip —
the only one that has one), and whether all three stages can come from this single clip
so there is no join.

## 3. Collapse the branches

Six branches, none complete. Once the eye is settled: build it once on `eye-smooth`,
merge to `main`, delete `new-eye`, `new-eye-2`, `spline-eye` and
`alexandraalenard-eye-smooth`. Lift `index_1.html` off that last branch first if its
19-frame blending code is worth keeping — it is the only copy.

## 4. Turn Vercel Authentication off

Vercel → foresite → Settings → Deployment Protection. Until this is off, nobody can see
the site and Google cannot crawl it. Nothing else in this list matters until it is done.

## 5. Get `main` current

`main` is ten commits behind and has none of the SEO work. Merging `eye-smooth` to `main`
puts the structured data, `robots.txt`, `sitemap.xml`, the 404 page and the share image
live for the first time.

## 6. Fill in the placeholders

In `index.html`: `[YOUR NAME]`, `[YOUR TOWN/REGION]`, `PLACEHOLDER@gmail.com` (×4),
`WEB3FORMS_ACCESS_KEY_PLACEHOLDER`, `PLACEHOLDER-ADD-YOUR-ABN`.

## 7. Make the contact form send

Free access key at web3forms.com, paste it over `WEB3FORMS_ACCESS_KEY_PLACEHOLDER`,
then submit the form to yourself to test.

## 8. Recover or rebuild the 5 September work

Look for `foresite-update.zip` in Downloads. It holds the Questions page, `styles.css`
and the four-tier pricing. If it is gone, that work has to be rebuilt.

## 9. Add a favicon

The browser tab and Google results currently show a blank page icon.

## 10. Launch steps only Alex can do

- **Google Search Console** — add the site, verify, submit `sitemap.xml`.
- **Bing Webmaster Tools** — import from Search Console, submit the sitemap, turn on
  IndexNow. Bing's index feeds Microsoft Copilot and ChatGPT's web results.
- **Google Business Profile** — service-area suburbs, no shopfront needed.
- Register "Foresite" with ASIC (~$44 for 3 years); check IP Australia's trademark
  register; buy a domain (`foresite.com.au` needs an ABN, ~$20–25/yr).
- **When a real domain is bought**, replace every `foresite-git-main-bears3` in
  `index.html`, `robots.txt` and `sitemap.xml` — canonical, Open Graph and structured
  data all reference it.
- Move off Vercel's free plan before trading: it is non-commercial. Vercel Pro is ~$20/mo
  USD; Cloudflare Pages is free and allows commercial use.

## 11. A decision only Alex can make: the price

Research put the $750 build below the Australian market floor; freelancers charge
$1,500–$2,500 for a basic site. Three options: leave it and price it knowingly as
client acquisition; raise the build to $1,200 / $2,200; or keep $750 but require a
12-month care plan, where the recurring money actually is.
