# CLARUS — Phase 2: Mascot "Clu" — Design and Animation

**Deliverables:** 15. Mascot design · 16. Mascot animation specification
**Phase:** 2 — UI/UX Design
**Assets:** `assets/clu-mascot.svg` · `assets/clu-expressions.svg`
**Status:** Draft. Design specification only. No application code.
**Skill check (`ui-ux-pro-max`):** decorative only, never blocks content, respects reduced motion, no cursor tracking on touch, no flashing, no essential information carried by the mascot.

---

## 1. Why Clu exists

CLARUS talks about missing information and unclear requests. That can feel like criticism. A friendly guide makes the tool feel safe and human. Clu is that guide: it listens, looks at what you are doing, and quietly celebrates when the analysis is ready. It never speaks for the product and never hides behind a button.

**Design rules for Clu:**

1. **Decorative.** Clu is `aria-hidden="true"`. Every message Clu "shows" also exists as real text.
2. **Quiet.** One mascot per page. No pop-ups, no sound, no floating over content.
3. **Respectful of input.** Clu does not move while the user is typing in the same area.
4. **Honest.** Clu celebrates only when a real step finishes. It never pretends to work while nothing happens.
5. **Accessible.** No blink, tilt, float or follow under `prefers-reduced-motion: reduce`; no tracking on touch or coarse pointers.
6. **Original.** Clu is a new character made for CLARUS (see Section 2.3).

---

## 2. Character identity

### 2.1 Profile

| Item | Decision |
|---|---|
| Name | **Clu** (say "clue"). It hints at "clarity" and "a clue". |
| Role | The CLARUS clarity companion. A calm helper who reads the request with you. |
| Personality | Curious, patient, encouraging, a little playful. Never sarcastic, never bossy. |
| Story | Clu is a small "clarity finder" that floats beside your work. Its antenna lights up when it finds something useful. |
| Age / style | Modern, minimal, friendly robot head. Not a pet, not a human, not a child. |
| Voice in copy | Clu does not use a special voice. UI copy stays in the product voice. The name appears in help text and empty states only, e.g., "Clu is checking your request…" (optional). |

### 2.2 Emotional range

Clu shows five useful feelings: **calm, curious, thinking, happy, gentle**. Surprise is a tiny accent (a quick eye widen), not a full emotion.

### 2.3 Originality statement

- Clu is **not** based on GitHub's Octocat, the GitHub "eye-following" visuals, or any other company's mascot, logo or illustration.
- The silhouette is unique: a floating **squircle head (rounded square)** with a **glass visor**, **two round eyes**, **side pods**, and **one antenna with a blue-violet bead**. It has no cat ears, no tentacles, no arms, and no body.
- The rounded-square head echoes the CLARUS logo frame ("the clarity frame").
- All shapes are simple geometry built as an original SVG: circles, rounded rectangles, lines and two small paths.
- Do not copy the eye-tracking code or artwork of other sites. The behaviour below is a common, simple interaction (pupils follow the pointer) implemented from scratch.

---

## 3. Appearance

### 3.1 Front view diagram

```
                 ( ● )            ← antenna bead: cyan → violet, 9 px radius on a 240 grid
                   │               ← antenna stem: 4 px, round cap
              ╭─────────╮
   side pod → │  █████  │ ← side pod (small rounded pill, 16 × 40 px)
              │ ╭─────╮ │
              │ │ ●   ● │ │        ← visor (inset 58, 88, 124 × 84, radius 36)
              │ │             │      eyes: r=20 at (94,128) and (146,128)
              │ │    ◡      │      ← pupils: r=9, highlight r=3, max travel 7 px
              │ ╰─────╯ │
              ╰─────────╯
             (soft ground shadow)   ← decorative ellipse, no blur filter
              head shell: 156 × 140, radius 50, at (42, 58) on a 240 × 240 grid
```

### 3.2 Parts and colours

| Part (SVG id) | Shape | Fill / stroke | Size on 240 grid | Notes |
|---|---|---|---|---|
| Ground shadow | Ellipse | `#050810`, opacity 0.55 | 104 × 14 at (120, 220) | No CSS blur |
| Antenna stem | Line | `#33455F`, 4 px | (120,60) → (120,34) | Round cap |
| Antenna ring | Circle stroke | `#38BDF8`, opacity 0.22, 2 px | r=15 at (120,24) | Static ring, not a glow |
| Antenna bead `#clu-antenna-bead` | Circle | Gradient `#38BDF8 → #8B5CF6` | r=9 at (120,24) | One small white highlight at (117,21) |
| Side pods | Rounded rects | `#182235`, stroke `#33455F` 2 px | 16 × 40, radius 8 at x=26 and x=198 | Fixed, do not move |
| Head shell `#clu-head` | Rounded rect | Gradient `#1C2840 → #141E31`, stroke `#33455F` 2.5 px | 156 × 140, radius 50 at (42,58) | Small top highlight arc |
| Visor | Rounded rect | `#0A0F1C`, stroke `#263449` 2 px | 124 × 84, radius 36 at (58,88) | Deep ink glass |
| Eye base | Circle | Gradient `#F5F7FF → #CBD5FF`, stroke `#A5B4FC` 1.5 px | r=20 at (94,128) and (146,128) | Warm white, friendly |
| Pupils `#clu-pupil-left/right` | Circle + highlight | `#0B1020` + white highlight r=3 | r=9 at (94,129) and (146,129) | Move as a group |
| Cheeks | Ellipses | `#8B5CF6`, opacity 0.35 | 14 × 8 at (78,162) and (162,162) | Show only in happy states |
| Mouth `#clu-mouth` | Path | `#A5B4FC`, stroke 3.5 px, round cap | "M106 165 Q120 175 134 165" | Replace path for other mouths |

### 3.3 Material and lighting

- Soft, matte shell with one gentle top highlight. No glassmorphism blur, no neon rim light, no chrome.
- The visor is the darkest surface so the eyes are the first thing the viewer sees.
- Light comes from the top-left. Shadows stay soft and small.
- No 3D software or WebGL is needed. A static SVG looks finished. Motion comes from CSS transforms and one small JavaScript loop.

### 3.4 Sizes and clear space

| Placement | Desktop | Mobile | Mascot state |
|---|---|---|---|
| Landing hero visual | 200–240 px | 120–140 px | Neutral → listens → happy; eye tracking on desktop |
| Onboarding card | 140–160 px | 100–110 px | Neutral / curious; reacts on card select |
| Analysis loading card | 112–128 px | 88–96 px | Thinking; eyes follow pointer (desktop) |
| Empty states (dashboard, projects, questions, brief, checklist) | 88–96 px | 72–80 px | Gentle; static on mobile |
| Help Centre intro | 112–120 px | 80 px | Neutral; gentle blink |
| Error pages (404, 500, failed analysis) | 104–112 px | 80 px | Gentle / concerned |
| Login, Signup | Not used | Not used | Keep focus on the form |
| Results, Questions, Brief, Checklist rows | Not used | Not used | Clu never sits inside working data |

**Minimum size:** 72 px. Smaller than that, the eye details disappear.
**Clear space:** 24 px on all sides (desktop) / 16 px (mobile). Nothing overlaps Clu.
**Pointer events:** none. Clu never blocks a button, link or text. Clu is never `position: fixed`.

### 3.5 Layer order inside the SVG

1. Ground shadow → 2. Antenna → 3. Side pods → 4. Head shell → 5. Visor → 6. Cheeks → 7. Eyes → 8. Pupils → 9. Mouth.

The pupils sit **inside** the eye base and are clipped by the eye boundary. Use a clip path per eye (circle r=20) so a pupil can never leave the eye, even if the script is wrong.

---

## 4. Expressions

One SVG has four mouth paths and two cheek ellipses. Only one expression set is visible at a time. Eye shapes change with CSS transform only (scale / rotate); no morphing paths.

| Expression | Eyes | Pupils | Mouth | Bead / antenna | Head | Use |
|---|---|---|---|---|---|---|
| **Neutral** | Open circles, 1.0 scale | Centre | Soft smile `◡` | Steady cyan | 0° | Default, landing rest, help |
| **Listening / curious** | Scale 1.08 | Look at the focused field or pointer | Small "o" | Cyan | Tilt up to 4° | Input focus, onboarding, question review |
| **Thinking** | Scale Y 0.85 (soft squint) | Look up-right (max travel) | Short flat line `—` | Violet | 1–2° tilt | Analysis loading, while a brief generates |
| **Happy** | Arc eyes `^ ^` (scale Y 0.25, or swap to arc paths) | Hidden inside arcs | Open smile `◡` filled | Cyan, ring visible | 2° tilt | Selection, resolved question, checklist item done |
| **Celebrating** | Arc eyes `^ ^` | Hidden | Open smile | Bead scale 1.25 then back; antenna sways ±6° | Small bounce | Analysis complete, all checklist items done (once) |
| **Gentle** | Open circles, scale Y 0.94 | Slightly down-left | Soft smile | Steady cyan | -1° tilt | Empty states |
| **Concerned** | Open circles, scale Y 0.9 | Down-centre | Small flat / slight frown | Bead dims to 60% opacity | 0° | Failed analysis, 404, 500, form error (subtle) |

**Rules:**

- No angry, crying or red-eyed Clu. Errors are calm and helpful.
- No expression lasts more than 1.2 s unless it is a resting state (neutral, thinking, gentle).
- "Surprised" is a 220 ms eye widen (scale 1.12) plus a small "o" mouth. It plays once when a real step completes, then returns to happy or neutral.
- Expressions change only at meaningful moments (focus, select, finish, error, empty state). No random expression switching.

---

## 5. Interactive behaviour

### 5.1 When the eye tracking is active

Eye tracking turns on only when **all** of these are true:

| Condition | Check |
|---|---|
| Device has a precise pointer | `(hover: hover) and (pointer: fine)` media query is true |
| User has not asked for reduced motion | `prefers-reduced-motion: reduce` is false |
| Clu is visible | IntersectionObserver reports at least 25% visible |
| Tab is active | `document.visibilityState === "visible"` |
| The page is not in a typing lock | User is not typing in an input inside the same card |

If any condition is false, the pupils return to centre and the loop stops.

### 5.2 Eye-follow rules (plain-language algorithm)

1. Each eye has a **centre point** (eye base centre in the viewport). Recalculate on scroll, resize and when the mascot moves (for example, the hero panel entrance).
2. On pointer move, calculate the vector from the eye centre to the pointer: `dx = pointer.x − eye.x`, `dy = pointer.y − eye.y`.
3. Find the **maximum pupil travel** inside the eye: `maxTravel = eyeRadius − pupilRadius − padding` = `20 − 9 − 4 = 7 px` on the 240 px design grid. Scale this value by the displayed mascot size. A clip path also limits the pupil, as a safety net.
4. If the pointer is farther than `maxTravel`, use a vector of length `maxTravel` in the same direction (clamp). Otherwise use the pointer vector itself.
5. **Smooth** the pupil position. On each animation frame, move the current position a fraction toward the target: `current += (target − current) × (1 − e^(−dt × 10))`. This feels natural and gives the same result at 60 Hz and 120 Hz screens.
6. When the distance to the target is below 0.15 px, snap and set the pupil transform only when it actually changes.
7. Apply the same offset to both pupils, but calculate each eye's vector from its own centre so the eyes converge naturally when the pointer is close.
8. **Return home:** when the pointer leaves the window, the pointer is idle for more than 2.5 s, or tracking turns off, the target becomes the home position: the primary CTA centre if it is visible on screen, otherwise the pupil centre. The return uses the same smoothing (about 350–450 ms to settle).
9. **Look at the main CTA:** when the pointer is idle for 2.5 s on the landing hero, Clu looks toward the centre of the primary CTA ("Analyse a Project"). If the CTA is scrolled out of view, look back to centre. Do not look at the CTA again for 6 s after the pointer moves (avoid a fighting feeling).
10. **Idle sway:** no random eye movement. When the pointer is idle and the CTA has been looked at, the target is centre.

**Sensitivity:** a pointer move of 1 px should not move the pupil by 1 px. Because the target is clamped to 7 px (about 3% of the 240 px mascot), the eyes feel attentive but calm. Maximum pupil speed is limited by the smoothing, not by the pointer speed.

### 5.3 Head tilt

- Only on hero, onboarding, loading and Help intro (not on small empty-state mascots).
- Target angle = `(clampedPointerX / maxPointerX) × 4°`, where `maxPointerX` is half the viewport width. The sign follows the direction of the pointer: pointer right → gentle clockwise tilt (positive), pointer left → negative.
- Smoothing constant `k = 6` (slower than the eyes, so the head "follows" the eyes). Maximum tilt ±4°. Minimum effective tilt 0.2°; below that, snap to 0°.
- Transform origin: the head centre (120, 128 on the 240 grid). Rotate only `#clu-head` (not the shadow). The antenna bead lags 1–2 px behind the head, smoothed with `k = 4`, for a natural finish.
- On focus in an input, the tilt moves toward the field's x position; on blur it returns to 0°.
- Disabled on touch and reduced motion.

### 5.4 Blink

- Blink = both eyes scale Y to 0.08 around their centre, then back. Eye base and pupil scale together.
- Duration 140 ms total: close 60 ms, open 80 ms. Easing: `ease/out` for the close, `ease/standard` for the open.
- Timing: first blink at a random 3.5–7 s after the mascot appears. Then a random 3.5–7 s gap. 12% chance of a double blink (second blink 120 ms after the first).
- Does not blink while the "happy/celebrating" arc eyes are shown. Pauses when the tab is hidden and when the mascot is off-screen.
- On input focus, postpone a blink until the pointer/typing pause.
- Under reduced motion: no blink; eyes are drawn open and static.

### 5.5 Reaction matrix

| Page / moment | Trigger | Clu's reaction | Duration | Notes |
|---|---|---|---|---|
| Landing hero | Page load, hero timeline ends | Neutral → looks at the message → looks at the three cards → looks at the brief → happy for 600 ms | One pass, follows the hero timeline | After that, eyes follow the pointer; idle looks at CTA |
| Landing hero | Pointer moves | Pupils follow; head tilts up to 4° | Continuous while active | Fine pointers only |
| New Analysis (client or freelancer) | User focuses the text area | Curious; pupils look toward the field; head tilts toward it | Until blur + 600 ms | Mascot is not shown on this page in the MVP; reaction is listed for the optional helper panel illustration only if the team adds a small Clu there (not required) |
| Onboarding | User selects a goal card | Happy; eyes arc for 500 ms; bead pops once | 500 ms, once per selection | Then returns to neutral while the user reads |
| Analysis loading | Page loads | Thinking; pupils look up-right; soft squint; slow blink every 4–6 s | Until the analysis ends | No cursor tracking while thinking (keeps focus on the stages) |
| Analysis loading → success | Backend reports a completed analysis | Celebrating: eye arcs, small bounce (6 px), bead pop, antenna sway | 900 ms, once | Then the page redirects to Results. Announce "Analysis complete" in text too |
| Analysis loading → error | Backend reports failure | Concerned; returns to neutral after 1.5 s | 1.5 s, once | Error text and Try Again button carry the meaning |
| Results (first view) | Completed analysis | Not shown on the results page | — | The results content is the star |
| Checklist | All work items ticked done | Celebrating, once | 900 ms, once | Only if Clu is shown in the all-done success card |
| Empty states | Page with no data | Gentle; slight down-left look; soft blink | Resting | Static under reduced motion |
| Help Centre intro | Page load | Neutral, gentle blink, eyes follow pointer | Resting | — |
| 404 / 500 | Page load | Gentle / concerned | Resting | Static under reduced motion |
| Any page | User presses a button | No reaction unless listed above | — | Clu does not react to every click |

---

## 6. State machine

```mermaid
stateDiagram-v2
    [*] --> Hidden
    Hidden --> Idle: mascot enters viewport (prefers-reduced-motion: static SVG)
    Idle --> Tracking: pointer move (fine pointer, motion allowed)
    Tracking --> Idle: pointer idle 2.5 s / pointer leaves / tab hidden
    Idle --> Blink: random 3.5–7 s
    Blink --> Idle: 140 ms
    Idle --> Curious: focus on a linked input / card select hover
    Curious --> Happy: card selected / real step done
    Curious --> Idle: blur / pointer leaves
    Happy --> Idle: 500–600 ms
    Idle --> Thinking: analysis starts
    Thinking --> Celebrating: analysis completed
    Thinking --> Concerned: analysis failed
    Celebrating --> Idle: 900 ms
    Concerned --> Idle: 1.5 s
    Idle --> Gentle: empty state rendered
    Gentle --> Idle: content arrives
```

The state machine is conceptual. In code, an expression class on the mascot wrapper (for example `data-clu-mood="thinking"`) selects CSS; a small script handles pointer math and timers.

---

## 7. Animation specification (mascot)

| # | Animation | Trigger | Behaviour | Duration | Easing | Repeat | Desktop | Mobile | Reduced motion |
|---|---|---|---|---|---|---|---|---|---|
| M1 | Eye follow | Pointer move, all conditions in 5.1 true | Pupils move inside the eye boundary, clamped to 7 px, smoothed | Continuous; settles in ~350–450 ms | Frame smoothing (k=10) | While active | Yes | No | No — static eyes |
| M2 | Blink | Random every 3.5–7 s | Eyes scale Y to 0.08 then back; 12% double blink | 140 ms (60 close / 80 open) | ease-out / standard | Yes, randomised | Yes | Optional static or slow 6 s blink; default no blink | No |
| M3 | Head tilt | Pointer move / input focus | Head rotates up to ±4° toward pointer x; bead lags 1–2 px | Continuous; settles ~500 ms | Frame smoothing (k=6, bead k=4) | While active | Yes | No | No |
| M4 | Idle float | Hero hero panel only | Whole mascot moves up 6 px and back | 6 s per direction | ease-in-out | Alternate, pauses off-screen | Yes | No | No |
| M5 | Curious reaction | Select / focus | Eyes scale 1.08, small "o" mouth | 250 ms in, hold | ease-out | Once per trigger | Yes | Yes (instant swap under reduced motion) | Instant expression swap, no scale |
| M6 | Happy reaction | Card selected | Arc eyes, open smile, cheeks, 2° tilt | 500 ms | ease-out | Once per selection | Yes | Yes | Instant expression swap |
| M7 | Celebrate | Analysis complete / all tasks done | Eye arcs, 6 px bounce, bead scale 1.25, antenna sway ±6° | 900 ms | ease/success for bounce, ease-out for the rest | Once | Yes | Yes (bounce reduced to 2 px) | No — static happy expression |
| M8 | Concerned | Error | Eyes slightly down, flat mouth, bead dims | 1.5 s then neutral | ease-out | Once | Yes | Yes | Instant expression swap |
| M9 | Antenna bead pop | Happy / celebrate start | Bead scale 1 → 1.25 → 1 | 220 ms | ease-out | Once per reaction | Yes | Yes | No |
| M10 | Bead pulse (optional) | Thinking state | Bead opacity 0.7 → 1 → 0.7 | 1.8 s | ease-in-out | 2 times, then stop | No (keeps calm) | No | No |

**Performance rule:** only `transform` and `opacity` are animated. No `filter: blur`, no box-shadow animation, no SVG path morphing. The head, eyes, pupils, mouth and bead are separate groups so CSS can target them without redrawing the whole SVG.

---

## 8. SVG structure and hooks for later phases

`assets/clu-mascot.svg` contains these IDs. Phase 4 and Phase 8 can attach styles and scripts to them:

| ID / class | Element | Used for |
|---|---|---|
| `#clu-head` | `<g>` | Head tilt transform |
| `#clu-antenna` | `<g>` | Antenna sway |
| `#clu-antenna-bead` | `<circle>` | Bead pop / dim / colour state |
| `#clu-eye-left`, `#clu-eye-right` | `<g>` | Blink scale, expression scale, clip path |
| `#clu-pupil-left`, `#clu-pupil-right` (`.clu-pupil`) | `<g>` | Follow transform |
| `#clu-mouth` | `<path>` | Mouth shape swap (add siblings `#clu-mouth-o`, `#clu-mouth-flat`, `#clu-mouth-open` in the implementation SVG) |
| `#clu-cheeks` | `<g>` | Show only in happy / celebrating |

**Expression styling plan (design, not code):** set `data-mood="neutral | curious | thinking | happy | celebrating | gentle | concerned"` on the mascot wrapper. CSS rules show the right mouth, hide/show cheeks, set eye scale and arc states. The script only changes the attribute and the pupil CSS custom properties (`--clu-look-x`, `--clu-look-y`, `--clu-tilt`) on the wrapper. Inline SVG is used (not `<img>`) so CSS can reach the IDs. If JavaScript fails or is blocked, the static neutral SVG is still visible.

---

## 9. Accessibility checklist

- [ ] Wrapper has `aria-hidden="true"`; no informative text lives only in the mascot.
- [ ] The hero visual has a text description for screen readers; the animation is decorative.
- [ ] `pointer-events: none`; Clu never covers a button, input, link or toast.
- [ ] No eye tracking with touch/coarse pointer; no hover-only interactions depend on Clu.
- [ ] `prefers-reduced-motion: reduce`: no follow, blink, tilt, float, bounce, pop or sway. Static neutral or final-frame SVG.
- [ ] No flashing; no element blinks more than 3 times per second.
- [ ] Blink and float pause when the tab is hidden and when the mascot is off-screen.
- [ ] Text near the mascot keeps 4.5:1 contrast; Clu never sits behind text.
- [ ] Focus rings are not hidden by the mascot.
- [ ] On mobile, Clu uses the static SVG with no JavaScript loop.
- [ ] The page works fully if the mascot SVG is removed.

---

## 10. Implementation notes for later phases (no code now)

| Concern | Plan |
|---|---|
| Tech | Inline SVG + CSS transforms + one small vanilla JS module. No GSAP, no Three.js, no canvas, no animation library. |
| Pointer listener | One passive `pointermove` listener for the page; a single `requestAnimationFrame` loop while Clu is visible and active. No layout reads inside the loop except cached eye centres (recalculated on resize/scroll/mascot entrance). |
| Smoothing | Exponential smoothing with elapsed time (`1 − e^(−dt × k)`) so 60 Hz, 120 Hz and 144 Hz screens look the same. |
| Pause rules | IntersectionObserver stops the loop off-screen; `visibilitychange` pauses blink and float; reduced-motion media query stops everything at load and on change. |
| Frame budget | Pupil + head update is ~20 arithmetic operations per frame. Target under 0.3 ms per frame on a mid-range laptop. |
| CSS hooks | Classes on wrapper: `clu`, `clu--hero`, `clu--loading`, `clu--empty`, `clu--sm`. Mood attribute: `data-mood`. CSS custom properties: `--clu-look-x`, `--clu-look-y`, `--clu-tilt`. |
| No JS fallback | Neutral static SVG; all content remains visible. |
| File size | SVG under 6 KB gzipped. Script under 3 KB gzipped. |
| Testing | Desktop Chrome/Edge/Firefox/Safari; iPhone Safari touch (no tracking); Android Chrome touch (no tracking); keyboard only (no mascot behaviour required); reduced motion; tab hidden; mascot scrolled off-screen. |

---

## 11. Mascot QA checklist

- [ ] Does Clu look original and not like GitHub's mascot or any other character?
- [ ] Are the pupils always inside the eye circles, at every mascot size (72–240 px)?
- [ ] Does the eye movement feel smooth and calm (no jitter, no instant jumps)?
- [ ] Does Clu return to centre when the pointer leaves or rests?
- [ ] Does Clu look at the hero CTA after 2.5 s of pointer rest?
- [ ] Does Clu react on input focus and card select without getting in the way?
- [ ] Does Clu celebrate only when a real step finishes (analysis complete, all items done)?
- [ ] Does Clu stay static on touch devices and with reduced motion?
- [ ] Does Clu pause off-screen and when the tab is hidden?
- [ ] Is `aria-hidden="true"` set, with no information lost?
- [ ] Does every page work with the mascot removed?
- [ ] Is Clu absent from Login, Signup, results cards and the brief editor?

Next: **File 04 — Hero Animation and Motion Design**.
