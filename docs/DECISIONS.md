# Foresite — Key Decisions (and why)

_Last updated: 11 December 2026_

- **Plain HTML, one file + frames folder — no framework.** Simple, fast, cheap to host,
  and understandable by a non-technical owner. No build step to break.

- **GitHub → Vercel auto-deploy.** Set up by IMPORTING the repo into Vercel (not a bare
  or CLI-created project) — the import is what wires up the auto-deploy hook. A project
  created another way did NOT auto-deploy; re-importing fixed it.

- **Frames as separate files, not embedded in the HTML.** Embedding them as base64 made a
  ~5.5 MB `index.html` that some viewers rendered as a black screen. Separate files keep
  each one small, let the browser cache them, and let the page paint before the heavy
  ones arrive.

- **Video frames rather than a still photo.** A photo can lean and zoom but cannot blink
  or explode. The supplied video (1920×1080, 240 frames, 24fps) contains all three
  moments: human eye to ~frame 31, blink and transformation 31–70, settled AI eye to
  ~186, explosion 188–240.

- ~~**The iris tracks the cursor by compositing, not by moving the whole picture.**~~
  **SUPERSEDED 4 Sept — see the section at the end of this file.** Kept as a record of
  what was tried.

- **(superseded)**
  The obvious approach — nudging the entire eye image toward the cursor — reads as the
  whole face sliding around, not as an eye looking at you. Instead the iris was cut out
  as its own layer, the sclera behind it reconstructed, and the eyelid painted back over
  the top. The iris now slides across the white of the eye and disappears behind the lid.
  Costs three image files instead of one; worth it, since this is the thing visitors
  actually look at.

- ~~**The lashes over the iris are reflections, and they belong to the surface, not the iris.**~~
  **SUPERSEDED 4 Sept — the whole compositing approach was dropped.** Kept because the
  reasoning about why the naive detectors failed is still worth not repeating.

- **(superseded)**
  This was the bug behind every "glitchy" report. The pale strokes and the bright highlight
  across the iris are the lashes mirrored in the wet front of the eye. They were baked into
  the iris image, so the iris dragged them around with it.

  Three attempts to detect them failed, and it is worth recording why so nobody repeats
  them: testing for *dark* pixels also catches the dark parts of this iris and gouged holes
  in it; testing for *thin dark* structures (a black top-hat) catches the iris's own radial
  fibres, which are equally thin and dark; and simply shortening the iris's travel hid the
  problem rather than fixing it.

  What worked is a property of the eye, not of the pixels: **an iris ring is the same
  brightness all the way round, and a reflection is not.** Converted to polar coordinates
  the iris is near-constant along the angular axis at any given radius, so a localised
  bright anomaly is a reflection by definition. Those are flagged, the gap is filled from
  the unflagged angles at the same radius (which preserves the fibre texture), and the
  reflection is stored separately as *pure added light* - the original minus the cleaned
  iris.

  The browser draws it with the `lighter` blend at a fixed position, over the moving iris.
  Two consequences worth knowing: at rest the composite reproduces the original video frame
  exactly, and the reflection has no cut-out edge, because it is light being added rather
  than a patch being pasted. `eye_ai_refl.webp` is stored **lossless** for that reason -
  compression noise in its black areas would lay a haze over the whole eye.

- **Following the cursor repaints only the eye, not the whole hero.** Redrawing a
  full-screen image on every animation frame stuttered on large displays. The tracking now
  clips to the eye-opening rectangle, and the canvas backing store is capped at 1.5x
  device pixels.

- **Frame files are requested with a `?v=` tag.** The filenames stay the same between
  versions, so without it browsers and Vercel's CDN serve old images against new code —
  which is exactly what happened once, and looked like the fix had failed. `vercel.json`
  pairs this with must-revalidate on the HTML and long-lived caching on the images. **Bump
  the number in the script whenever the frame files change.**

- **The blink is the transformation.** Human eye closes, circuitry traces across the lid,
  eye reopens cybernetic. Tying the change to the blink means there is no cross-fade or
  cut to explain — it reads as one event.

- **The explosion finishes at 75% of the scroll**, not 100%, so the "Ready to be found?"
  headline arrives while the burst is still on screen rather than after it.

- **Framing is anchored on the iris, not the picture.** A fixed crop that looks right on
  a widescreen monitor pushes the iris almost off a tall phone screen. The canvas now
  positions the iris at 45% of the width on every screen shape.

- **The hero keeps scroll travel on phones.** It previously collapsed to one screen tall
  below 900px wide, which left no room for the explosion to play. Now 220vh.

- **The hero uses whole, untouched video frames. Nothing is composited.** Three cleverer
  approaches were tried and every one made it worse. Recorded here so they are not tried
  again:

  1. *Cross-fading two gaze frames* to smooth the stepping. They are different eye
     positions, not a tween, so blending them is a double exposure - the pupil and lashes
     ghost against themselves. At rest the eye sits at a fractional position, so it stayed
     permanently doubled: the whole hero looked out of focus after the blink.
  2. *Shifting the whole image* by the sub-step remainder, to keep the eye continuous. The
     eye moves smoothly but the entire picture jerks by ~25px every time the frame changes.
  3. *Compositing a fixed plate behind a moving eye crop*, to hold the HUD still. It does
     hold the HUD still - but lash strands cross the crop boundary and the two frames do not
     line up, so the lashes come out visibly mangled.

  What actually works is the dull answer: draw one whole frame, and only ever step between
  **consecutive** video frames. The HUD then moves by one frame of its own animation, which
  is what the video does when it plays. Measured outside the eye: a 1-frame step changes the
  picture by 5.7 grey levels; the 10-frame gap that used to be in the set changed it by
  11.6, which is why that frame was dropped even though it cost 17px of range.

  **The HUD does still drift slightly as the eye tracks, and that is inherent.** The clip's
  overlay is not stable frame to frame. The only clean way to remove it entirely is a
  re-generated clip with a steady HUD - not more compositing.

- **Never cross-fade between two gaze frames.** It looks like the obvious way to smooth
  the stepping as the eye tracks, and it was tried. It is wrong: the frames show the eye in
  *different positions*, so blending them is a double exposure, not a tween. The pupil,
  the iris rings and the lashes all ghost against themselves, and because the eye sits at a
  fractional position at rest it stayed permanently doubled - which reads as the whole hero
  going blurry the moment the blink ends.

  What works instead: draw the single nearest frame, sharp, and shift the whole image
  horizontally by whatever distance is left over. The offset is never more than about 16px
  and it moves the entire picture rather than one feature, so it is invisible - but the gaze
  lands exactly on the cursor instead of snapping between frames. See `gShift` in the
  script.

- **The cursor maps to pupil POSITION, not to frame number.** The eye does not move at an
  even rate through the clip - frames 92-102 are eleven near-identical far-left frames, and
  then it sweeps fast. Mapping the cursor to the frame index therefore put the pupil at 790
  (hard left) when the cursor was at dead centre, and the eye never rested front-on. The
  measured pupil x of every gaze frame is stored in `GAZE_POS` and the cursor interpolates
  against that. Measured after the fix: the pupil travels 261px across the screen, against
  25px before.

  `GAZE_POS` and `GAZE_N` must always agree. They silently disagreed once - the lookup
  returned `undefined` and pinned the eye to the last frame - so the build now refuses to
  save when they do not match.

- **Frames are exported at the source resolution, 1920 wide.** They were 1360, and the hero
  is shown at around 2000px on a large screen, so everything was being upscaled ~1.5x and
  read as soft. Dropping the eleven redundant far-left frames paid for the extra size: the
  folder is smaller than it was at 1360.

- **The site is light, not dark.** The video's own edges are pale - warm skin on the left,
  light grey on the right, averaging about `#BEB1AE`. Against black the frame always ended
  on a visible edge, however it was feathered. Against a warm off-white it dissolves. The
  page background is `#F4EFEA`, and the hero frame is inset slightly (`FIT` in the script)
  with its edges faded out (`FEATHER`), so the footage melts into the page rather than
  sitting on top of it.

  The colour tokens were **renamed, not just re-valued**: `--ink` now means the page
  background and `--paper` the text, which would have read backwards on a light site.
  They are `--bg`, `--bg-raised`, `--text`, `--text-2`, `--text-3`, plus `--line`,
  `--line-soft`, `--signal`, `--signal-dim`, `--shut` and `--good`.

  Every foreground/background pair was checked against WCAG AA and adjusted until it
  passed: body text 16.4:1, secondary 7.7:1, small mono labels 5.1:1, the gold accent
  5.3:1 (it had to darken from `#E9B15C` to `#8F5409` to clear 4.5:1 on a light ground),
  button borders 3.3:1. Rules and hairlines sit below that deliberately - they are
  decoration, not information.

- **Media queries live at the END of the stylesheet, and must stay there.** The stylesheet
  declares its layout rules twice: a base pass and a components pass. The responsive
  blocks were sitting between the two, so the components pass silently overrode every one
  of them. **The mobile layout had never actually applied** - phones were being served the
  desktop two-column grid, and the whole page could be swiped sideways to about 1024px on
  a 390px screen. Moving the media queries below the components pass fixed it, along with
  two genuine layout faults it had been masking: grid items default to `min-width: auto`,
  so the pricing tiers forced their column wider than the screen, and the contact section
  never collapsed to one column. Verified at 360, 390, 768 and 1500px: no horizontal
  overflow at any of them.

- **Pricing.** Flat fees ($750 / $1,500) for honesty and simplicity vs hourly. Care plans
  ($100 / $250) are the real recurring value; hosting costs about nothing to deliver.

- **The hero leads on the AI shift, not on the service.** The old opening line described
  what Foresite does; it created no urgency. It now reads as one sentence - *"We're on the
  cusp of the AI revolution. Is your business invisible to AI?"* - with the owner's
  existing bold headline kept exactly as it was and the new framing wrapped around it.

  "Future-proof" was deliberately **not** used, though it was the owner's first instinct.
  It is an absolute promise about an unknowable future and sits badly next to the
  misleading-conduct rule below. The supporting copy says what the work *is* - modern,
  fast, structured so AI tools can read and understand the business - and stops short of
  promising what it will *achieve*.

  The supporting paragraph is built on one contrast: *"Google offered your customers ten
  options. AI offers them one."* "Names" is used rather than "recommends" because it is
  colder and closer to what actually happens. The closing line - *"The time to move your
  business into the AI revolution is now"* - deliberately echoes the headline's opening, so
  the paragraph lands back where it started.

  **One phrase was corrected against the owner's draft.** She wrote *"most small business
  websites can't be read at all."* That is not true - AI can read almost any website; what it
  cannot do is make sense of most of them. It now reads *"most small business websites were
  never built to be read by AI agents,"* which completes the "read" thread and is accurate -
  the claim is about what those sites were designed for, not about what is technically
  possible. Overstating is
  precisely what undercuts an honest-broker positioning, and it is the kind of claim a
  prospect can disprove in thirty seconds. Hold this line if the copy is revisited.

  Note on capitalisation: "AI revolution" is lower-case in both the opening line and the
  closing one. Keep them matching.

  Note for whoever edits this next: the hero has no dimming overlay behind it any more, so
  every line of hero text carries its own light halo instead. The lead-in was the one piece
  that did not, and it washed out over the bright part of the eye. If the copy changes
  again, re-check the contrast rather than assuming.

- **Honesty positioning.** No "GEO" buzzword in customer copy. Never promise a business
  WILL appear in AI answers — that is a misleading-conduct risk under Australian Consumer
  Law. Sell the setup work only. The footer carries a disclaimer to that effect.

- **Founding-clients section** instead of fake testimonials — honest about being new, and
  turns it into a fair-deal hook.


---

## 4 September 2026 — hero rebuilt from the second eye clip

- **Swap whole video frames; composite nothing.** Four approaches were tried before this
  and all four were worse:
  1. *Nudge the whole picture toward the cursor.* Reads as the face sliding around, not
     as an eye looking at you.
  2. *Cut the iris out as its own layer, rebuild the sclera behind it, paint the eyelid
     back over the top.* Left a white hole where the iris had been and mangled the lashes
     wherever a strand crossed the cut line.
  3. *Cross-fade between two gaze frames.* They are different eye positions, not a tween,
     so the eye ghosted against itself — the "it all goes blurry after the blink" report.
  4. *Shift the whole frame by the sub-step remainder to smooth the gaps.* The eye moved
     continuously but the whole picture jerked about 25px per step — the "the whole screen
     now jumps around" report.

  What ships: whole, untouched frames. Nothing cut out, nothing composited, nothing
  shifted at runtime.

- **Only frames where the eye was AT REST are used.** The clip's flicks are motion blurred
  in the source footage. Sharpness measured as the variance of the Laplacian in a ring
  around the pupil: mid-flick frames score under 200, resting frames 1000–2200. Using
  consecutive frames therefore meant using blurred ones, which is exactly why the iris
  looked soft everywhere except hard left.

- **Every frame is registered to a common reference before export.** The camera in the
  second clip drifts about 70px sideways and 24px vertically across its ten seconds.
  Because the gaze frames now come from moments far apart in the clip, raw frames would
  slide the whole face as the cursor moved. Each frame is translated back onto frame 86
  (phase correlation on a patch of cheek) and cropped to a common rectangle. Measured
  face-region movement per step is now the same as it was with consecutive frames.

- **Gaze frames are matched on eyelid opening too.** The lid opening drifts through the
  clip (roughly 360px early, 435px in the middle, 495px late). A big step between
  neighbouring frames reads as the eye blinking open as the cursor moves.

- **Two clips, spliced.** The second clip has a far bolder iris and stays sharp almost
  throughout, but **has no explosion**. The first clip has the explosion. They were
  generated from the same base image and overlay almost exactly, so the burst is cut in
  from the first clip at the frame where the sparks have already swallowed the iris, faded
  over four scroll indices. The join lands on white particles, not on a different eye.

- **What would actually widen the eye's range** is a new clip where the eye moves *slowly*
  rather than flicking — slow movement gives sharp frames across a continuous range. That
  is a re-generation request, not something that can be fixed in code. This clip gives
  about 210px of travel across seven usable positions.


---

## 4 September 2026 (later) — applied from The Website Recipe Book

Five research agents compiled a reference book ("The Website Recipe Book", kept as a
Claude artifact). These are the findings that were implemented on this site, and why.

- **Four form fields, not five.** Completion falls off between five and seven fields:
  roughly 23% at three, 17% at five, 11% at seven. "Business name" was dropped because
  the website address supplies it. The website field stays because friction that
  visibly buys the visitor something - here, the free check - is tolerated.

- **A visible reply-time promise under the form.** The strongest single number in the
  whole research pass: leads contacted within five minutes are about 21x more likely to
  convert (MIT / InsideSales), 78% of customers buy from whoever replies first, and the
  average business takes 47 hours while 58% never reply at all. The promise on the page
  is now a commitment that has to be kept.

- **robots.txt that separates the two kinds of AI bot.** Live-answer bots
  (OAI-SearchBot, Claude-User, PerplexityBot) fetch a page the moment somebody asks a
  question; training bots (GPTBot, ClaudeBot, CCBot, Google-Extended) do not affect
  answers at all. Most "block AI bots" snippets online block both without saying so.
  The file explains this inline so nobody breaks it later.

- **Bing matters more than it looks.** Bing's index feeds both Microsoft Copilot and
  ChatGPT's web results. Google Search Console alone is not enough. Bingbot is
  explicitly allowed, and Bing Webmaster Tools is now a launch step.

- **A "Straight answers" section.** Two jobs at once. It answers the objections the
  GoDaddy 200-client survey says clients actually have - 30% had already tried DIY
  before hiring a professional - and it is exactly the content shape the one
  peer-reviewed GEO study rewards: concrete statistics (+41% for quotations, +33% for
  statistics, +30% for cited sources), with keyword stuffing scoring zero.

- **Structured data added, but not oversold.** Google states plainly that structured
  data is NOT required to appear in its AI features. It is here as hygiene - an
  unambiguous set of facts for every engine - not as a lever. FAQ rich results were
  retired by Google in May 2026; the FAQPage schema is kept for other engines only.

- **One h1, not two.** The hero's second headline is a scroll state of the same
  heading, not a second heading, so it is now a <p> with the same styling.

- **Nav tap targets raised to clear 24px.** WCAG 2.2 SC 2.5.8. They were 19px.

- **Open Graph and Twitter card meta plus a rendered share image.** The link previously
  pasted into Facebook, LinkedIn or a text message as bare text.

- **Deliberately NOT changed: the prices.** The research says $750 is below the
  Australian market floor (freelancers $1,500-$2,500 for a basic build) and works out
  at $30-$50 an hour, and that clients ranked price below vision, trust and value.
  That is a business decision for the owner, not a code change.

- **The font stylesheet no longer blocks the first paint.** It was a plain
  `<link rel="stylesheet">` to Google Fonts, which means the browser refuses to draw
  anything at all until Google answers. Measured on a connection where Google Fonts hung:
  first paint went from 0.2s to 12.7s, and the page looked completely broken. It now
  loads with the `media="print"` / `onload` pattern, so the page renders in its fallback
  faces (Georgia, Arial) and swaps when the real ones arrive. Re-measured with Google
  Fonts deliberately hung for twenty seconds: first paint 244ms.

  Measured Core Web Vitals after the change: LCP 196ms unthrottled, 408ms on simulated
  slow 4G, CLS 0 to 0.03. The book's thresholds are 2500ms and 0.1.


---

## 5 September 2026 — the Spline cursor-tracking eye (branch `spline-eye`)

A Spline 3D scene that tracks the cursor continuously, replacing ONLY the gaze stage.
The blink and the explosion are untouched video frames as before.

- **Written in plain JavaScript, not React.** The supplied handoff assumed a Next.js
  codebase (`components/SplineEye.tsx`, `next/dynamic`, `npm install`). This site is one
  static `index.html` with no build step, so none of that applies. Same behaviour,
  written as a plain script: dynamic `import()`, an IntersectionObserver, and the same
  gating.

- **It is an enhancement layered OVER the video eye, never a replacement.** The video eye
  keeps running underneath and the Spline layer fades in on top. Every failure path -
  no WebGL, runtime unreachable, scene unreachable, a runtime error - leaves the site
  exactly as it is without Spline. This is why the fallback is the working video eye
  rather than a static image: nobody gets a worse experience than today.

- **Loads only when it can pay for itself.** Fine pointer, no reduced-motion, after the
  blink has finished, when the hero is in view, and only if a WebGL context can be
  created. Measured: phones make ZERO Spline requests, reduced-motion makes zero.

- **The runtime is self-hosted, the scene is not.** The runtime is @splinetool/runtime
  2.0.37 verbatim under `spline/runtime/` (fetched by `spline/fetchrt.py`) so the hero
  does not depend on a third party's uptime. The SCENE loads from the live Spline URL so
  republishing in Spline updates the site without touching the repo, with the committed
  copy at `spline/scene.splinecode` as the fallback if Spline is unreachable.

- **The pointer has to be able to reach the canvas.** Spline listens on its own canvas,
  and `.stage-ui` sits above it. Without `pointer-events: none` on that overlay (and
  `auto` back on the links and buttons) the iris does not track at all. This was
  observed, not assumed.

- **Cover-framing the scene was tried and rejected.** The Spline camera frames the eye
  with padding, so at the hero's shape it renders letterboxed. Oversizing the canvas to
  cover the box crops into the eye - the one thing Alex asked not to happen - and STILL
  leaves a gutter on wide screens where the video eye shows through underneath, so two
  different eyes are visible at once. The layer now sits on the site's own background
  instead. The real fix is to reframe the camera in Spline.

- **Measured cost:** 760 KB of JavaScript compressed plus a 640 KB scene, 56 requests.
  It does not touch the load: LCP 148ms unthrottled and 436ms on simulated slow 4G,
  CLS 0 to 0.06 - unchanged from before, because none of it loads until after the blink.

- **NOT solved, raised rather than fixed:** the Spline eye is a visibly different eye
  from the video one - cooler skin, different lashes, a concentric blue iris instead of
  the cyan arc rings. This is more than a colour cast and a CSS filter will not fix it.

---

## Spline removed entirely (11 December 2026) — supersedes the whole section above

The Spline eye is gone: the layer, its CSS, its loader script, and the 5 MB `spline/`
folder. The hero is the video eye alone.

- **Why.** Watched end to end in a real browser, the page showed THREE different faces
  in sequence: the warm human eye, the warm cyber eye, then the Spline eye fading in on
  top of it about a second after the blink — a different face in a letterboxed box with
  the page background showing down both sides. Alex's words: "remove this creepy eye
  part - the rest was actually really good."

- **The layering idea was sound and still failed.** Fading an enhancement in over a
  working fallback is a good pattern, but it assumes the two look the same. These never
  did, and the camera framing was never fixed, so the "enhancement" was the worse of the
  two every time it loaded.

- **What it cost to carry.** 2.24 MB of runtime JavaScript, a 656 KB scene, 56 extra
  requests, and a scene that had to be re-published by hand in Spline whenever anything
  changed.

- **Two bugs went with it.** `.stage-ui { pointer-events: none }` existed only so the
  Spline canvas could receive the cursor; it also made the hero text unselectable. And
  the Spline CSS had been pasted into the middle of an existing comment, leaving three
  lines of orphaned comment text in the stylesheet that silently swallowed the
  `@media (prefers-reduced-motion) .hero-eye-img { animation: none }` rule below it.
  Both fixed; the reduced-motion rule now parses (verified: 207 CSS rules before,
  200 after — eight Spline rules out, one recovered).

- **If cursor tracking needs to be smoother than the frame set allows**, draw the iris
  in code over the existing footage rather than importing a second 3D eye. Same artwork,
  no join, no second face, about 3 KB.

- **`core.autocrlf` set to `true` in this repo.** The working copy is on Windows with
  CRLF line endings; the repo is LF. Git was about to report every doc and every Spline
  file as entirely rewritten. This is the standard Windows setting and it made the
  index.html diff read as the 145 lines actually removed instead of 3,753.

