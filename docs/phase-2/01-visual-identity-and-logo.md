# CLARUS — Phase 2: Visual Identity and Logo

**Deliverable:** 1. Complete CLARUS visual identity (with Deliverables 2, 3 at summary level)
**Phase:** 2 — UI/UX Design, Visual Identity & Interactive Experience
**Status:** Draft for team review. Design only. No application code, no Django models, no API work.
**Date:** 25 December 2026.

---

## 1. Brand core

| Item | Decision |
|---|---|
| Name | **CLARUS** — from the Latin word *clarus*, "clear". |
| Primary tagline | **Clarity Before Creativity.** |
| Micro-tagline | **Clarity.** (small line under the logo, footer, and document headers) |
| One-line description | CLARUS turns unclear project requests into clear development plans. |
| Category | AI-powered project requirement analysis and clarification platform. |
| Primary users | Clients with an idea, freelancers, small development teams and agencies. |
| Not | A marketplace. No bids, payments, orders, commissions, contracts or talent hiring in the MVP. |
| Promise | You see what is clear, what is unclear and what is missing **before** work starts — with proof from the client's own words. |
| Personality | Clear · Calm · Candid · Capable · Companion-like |
| Voice | Short, plain, friendly and honest. 8th–10th grade reading level. |

**Positioning statement:** For clients and developers who start projects from informal messages, CLARUS is a requirement clarity workspace that shows confirmed, unclear and missing details with exact quotes, so both sides agree on scope before development begins. Unlike marketplaces or blank AI chat tools, CLARUS separates facts from guesses, shows evidence, and keeps the human in control.

### 1.1 Brand pillars and how they show up in the interface

| Pillar | Meaning | Design proof |
|---|---|---|
| **Clarity** | One look tells you the status. | Three status colours with icon + word; one primary action per screen; plain labels. |
| **Evidence** | Nothing is "confirmed" without proof. | Quote blocks under Confirmed and Unclear items; Missing items say "Not mentioned by client". |
| **Calm** | A serious tool, not a noisy toy. | Deep navy surfaces, soft borders, short motion, no neon, no heavy glow. |
| **Companionship** | Help is friendly and always nearby. | Clu the mascot, gentle helper copy, Help Centre always one click away. |
| **Control** | The user decides. | Editable questions and brief, "AI draft — review before sharing" label, TBC items never become agreed tasks. |

---

## 2. Logo

### 2.1 Concept — "The Clarity Frame"

The mark is a rounded square frame with an **open top-right corner**. A bright dot sits in the opening. It reads two ways:

- A frame = a project scope; the dot completes it = **the missing detail made clear**.
- A soft "C" shape + a spark = **CLARUS** and the moment of clarity.

The mark is original. It is not based on the GitHub logo, Octocat, or any other company's artwork.

```
        ●            ← bright dot fills the open corner
   ┌─────────╮
   │         │       ← rounded frame with a gap at top-right
   │         │
   ╰─────────╯
```

### 2.2 Construction and tokens

| Property | Rule |
|---|---|
| Grid | 48 × 48 px base grid; shown at 24, 32, 40, 48 px |
| Frame | Rounded square, corner radius 10 px on the 48 grid, stroke 4 px, round caps |
| Gap | Top-right corner open; frame ends at x=26 on top and y=22 on the right |
| Dot | 9 px diameter (r=4.5) at (36.5, 11.5); colour `#38BDF8` |
| Frame colour | Gradient `#818CF8 → #6366F1 → #8B5CF6` at 135° (one of the two approved gradients) |
| Wordmark | **CLARUS**, Manrope 800, uppercase, tracking +2.6 px at 30 px size, colour `#F8FAFC` |
| Full lockup | Mark 48 px + 12 px gap + wordmark; total 236 × 56 px |
| Micro-tagline | "Clarity." in Inter 500, 13 px, `#94A3B8`, optional under the wordmark |

### 2.3 Lockups and files

| Variant | Use | File |
|---|---|---|
| Full lockup (mark + wordmark) | Public nav, auth pages, footer, PDF header, presentation cover | `assets/clarus-logo.svg` |
| Mark only | Favicon, app icon, mobile nav, avatar fallback, loading screen corner | `assets/clarus-mark.svg` |
| Mark + "Clarity." micro-tagline | Footer, PDF footer, social card | Compose in Figma from the two SVGs |
| Mono white | One-colour print or dark photo background | Rec-lour in Figma: mark and text `#F8FAFC`; dot may stay `#38BDF8` |
| Mono dark | Light backgrounds (future documents only; the UI is dark only) | Mark and text `#080B14` with `#4F46E5` dot |

**Clear space:** keep free space equal to **half the mark height** on all sides of the lockup. No text, image or border enters this area.

**Minimum sizes:**

| Variant | Minimum width |
|---|---|
| Full lockup | 132 px (wordmark stays readable) |
| Mark only | 24 px (favicon uses a 32 px PNG export) |

**Backgrounds:** use on `#080B14`, `#0D1220` or `#121A2A`. On busy photos, place the logo on a solid dark panel. Never place the logo on a mid-tone colour where `#F8FAFC` text has less than 4.5:1 contrast.

### 2.4 Logo do and do not

| Do | Do not |
|---|---|
| Keep the mark's open corner and dot together | Close the corner or move the dot outside |
| Keep the gradient inside the frame only | Add glow, bevel or drop shadow to the mark |
| Use the supplied SVG | Stretch, rotate, outline or re-type the wordmark |
| Keep clear space | Place a button, badge or illustration inside the clear space |
| Use mono white when colour is not possible | Put the colour logo on light or noisy backgrounds |

### 2.5 Favicon and app icon

- **Favicon:** mark only on `#080B14` rounded square with 8 px padding, exported at 16, 32, 48 px (SVG + PNG + ICO later in Phase 4).
- **App icon / social avatar:** rounded square `#080B14` with the mark at 60% width, no wordmark.

---

## 3. Colour direction (summary — full system in File 02)

| Role | Core colours | Share of screen |
|---|---|---|
| Surfaces | `#080B14`, `#0D1220`, `#121A2A`, `#182235` | ~60% |
| Text and borders | `#F8FAFC`, `#94A3B8`, `#263449` | ~30% |
| Brand accent | Indigo `#6366F1` family (button fill `#4F46E5`) | ~7% |
| Support accents | Violet `#8B5CF6`, Sky `#38BDF8` | ~1% |
| Status | Green `#22C55E` · Amber `#F59E0B` · Red `#EF4444` (+ dark tinted badge backgrounds) | Only on status items |

**Why the button fill is `#4F46E5` and not `#6366F1`:** white text on `#6366F1` measures **4.47:1**, just below the 4.5:1 minimum for normal text. White on `#4F46E5` measures **6.29:1**. We keep `#6366F1` for accents, icons and borders where it is not small text.

---

## 4. Typography direction

- **Manrope** (700–800) for headlines, big numbers, the wordmark and the overline. It feels modern, geometric and confident.
- **Inter** (400–600) for body text, labels, buttons and forms. It reads well at small sizes and is familiar to users.
- Together they give a technical, premium SaaS feel without looking cold.
- Full scale, line heights and loading rules are in **File 02, Section 3**.

---

## 5. Voice and tone

### 5.1 Principles

1. **Say what happened and what to do next.** No dead ends.
2. **Be honest about uncertainty.** "We could not finish" is better than a fake answer.
3. **Talk to one person.** Use "you" and "your request". Use "we" for CLARUS.
4. **Keep sentences short.** One idea per sentence. Avoid jargon; explain words like "ambiguous" in plain words.
5. **Never blame the user.** "That does not match our records" instead of "Wrong password".
6. **Never promise what CLARUS cannot do.** No "legally binding", no "guaranteed scope", no "perfect requirements".

### 5.2 Word choices

| Use | Avoid | Why |
|---|---|---|
| request, message, idea | brief text, input data | Plain words for what the user has |
| requirement, detail | specification item, entity | Beginner-friendly |
| unclear, needs detail | ambiguous, underspecified | Explain the status in plain words |
| missing, not mentioned yet | absent, null | Clear and non-judgemental |
| "Client said:" | "Source citation" | Shows evidence without jargon |
| "To be confirmed" / TBC | TBD, N/A, unknown | One consistent label everywhere |
| "AI draft — review before sharing" | "Auto-generated" | Makes AI's role clear |
| "Try again" | "Retry operation" | Direct next action |
| "Mark as resolved" | "Close ticket" | Matches the question workflow |

### 5.3 Microcopy examples

| Place | Copy |
|---|---|
| Hero headline | Turn Unclear Project Requests Into Clear Development Plans. |
| Hero supporting text | CLARUS helps clients and developers identify missing requirements, clarify expectations and build better project briefs before development begins. |
| Primary CTA (landing) | Analyse a Project |
| Primary CTA (logged in) | New Analysis / client label: Describe My Project |
| Results next step | View Clarification Questions |
| Empty dashboard | Your workspace is ready. Start by analysing your first project request. |
| Empty questions | No questions needed — everything looks confirmed. |
| Analysis error | We could not finish the analysis. Your request is saved. |
| Copy failure | We could not copy automatically. Select the text below and copy it. |
| Save failure | Could not save your changes. Your text is still here — try saving again. |
| AI label | AI draft — review before sharing. |
| TBC helper | To be confirmed. This is not agreed yet. |
| Footer note | CLARUS helps you clarify requirements. It does not give legal advice. |

### 5.4 Role-based wording (D-08)

| Concept | Freelancer / team / agency sees | Client sees |
|---|---|---|
| New request | New Analysis / Paste client request | Describe My Project / Your project idea |
| Results panel | Client request | Your request |
| Confirmed | Confirmed | Confirmed ("Clearly said") |
| Unclear | Unclear | Unclear ("Needs more detail") |
| Missing | Missing | Missing ("Not mentioned yet") |
| Questions page | Clarification Questions | Questions to Answer |
| Next step | View Clarification Questions | See Questions to Answer |
| Brief | Project Brief | My Project Brief |

The status words **Confirmed / Unclear / Missing** stay the same for both roles. The helper text changes.

---

## 6. Iconography and illustration

| Item | Rule |
|---|---|
| Icon set | **Bootstrap Icons** only (MIT, matches Bootstrap 5). Use one style everywhere: outline for navigation, fill for status. |
| Sizes | 16 px inline with small text · 18 px in buttons · 20 px in inputs and sidebar · 24 px in cards and empty states · 32–48 px in feature illustrations |
| Stroke feel | 1.5–2 px visual weight; rounded, calm shapes; no 3D icons, no emoji |
| Decorative icons | `aria-hidden="true"` |
| Icon-only buttons | 44 × 44 px, `aria-label` + tooltip |
| Spot illustrations | Simple geometric SVG scenes using 3–5 shapes, surfaces `#121A2A`/`#182235`, brand indigo, one status colour. No stock photos, no people photos, no hand-drawn doodles. |
| Status illustration | Empty states use a soft indigo circle (`#1A1F45`) with a 48–56 px line icon, or Clu in a gentle pose. |
| Product visuals | Real interface cards (HTML/Figma frames) are the main "hero art". No abstract blob art without meaning. |
| Prohibited | Emoji as icons, gradient-heavy 3D blobs, glassmorphism on every surface, neon cyberpunk, generic stock photos, GitHub mascot or artwork. |

---

## 7. Mascot "Clu" — identity summary

| Item | Decision |
|---|---|
| Name | **Clu** (say "clue") — the CLARUS clarity companion. |
| Originality | Original character drawn for CLARUS. Not copied from GitHub's Octocat, cursor-eye demos, or any existing mascot. |
| Form | A small floating rounded-square robot head with a dark navy shell, deep-ink glass visor, two large expressive eyes, a small smile and a single antenna with a blue-violet bead. |
| Why this form | A head = thinking and listening. Two big eyes = attention and friendliness. Rounded square = the "clarity frame" from the logo. Antenna bead = the spark of an insight. |
| Role | Decorative guide only. It never carries information, never blocks content, and never replaces a label or button. |
| Where it appears | Landing hero visual, onboarding, analysis loading screen, selected empty states, Help Centre intro, error pages (gentle). Not on Login, Signup, results cards, or inside the brief editor. |
| Technical plan | Inline SVG + CSS transforms + a small vanilla JavaScript pointer loop. No 3D library, no canvas. Respects `prefers-reduced-motion`; no eye tracking on touch or coarse pointers. |
| Files | `assets/clu-mascot.svg` (front view with animatable IDs), `assets/clu-expressions.svg` (neutral, curious, thinking, happy) |
| Full specification | **File 03 — Mascot Design and Animation** |

**Concept art note:** AI image generation was busy during this session, so no raster concept art was made. The SVG assets in `assets/` are the source of truth. Raster concept art can be generated later if the team wants mood images for the presentation.

---

## 8. Brand applications (design guidance)

| Application | Design |
|---|---|
| **Website favicon** | Mark only on `#080B14` rounded square, 32 × 32 px export |
| **Public nav** | Full lockup at 32 px mark + 22 px wordmark, left aligned, 72 px nav height |
| **App sidebar** | Full lockup at 28 px mark + 20 px wordmark, top block 72 px; micro-tagline "Clarity." under the wordmark in 12 px `#7C8AA3` |
| **Loading screen** | Mark only, top-left; Clu centred in the card |
| **PDF brief (Phase 18)** | Header: full lockup 28 px on dark cover band or dark logo on white header; footer: "CLARUS · Clarity Before Creativity. · Page X of Y"; AI draft label and TBC badges use the same status colours |
| **Social share card (1200 × 630)** | `#080B14` background, subtle hero spotlight, headline "Turn unclear requests into clear plans.", full lockup top-left, Clu bottom-right, status badges row (Confirmed · Unclear · Missing) |
| **Presentation cover** | `#080B14`, full lockup top-left, tagline "Clarity Before Creativity.", one-line product description, team name and date |
| **Empty states** | Soft indigo circle icon or Clu gentle pose, short title, one line, one button |
| **Emails (not in MVP)** | Plain text + simple HTML, logo top, one action, no tracking pixels |

---

## 9. Identity do and do not

| Do | Do not |
|---|---|
| Keep the dark navy base and calm spacing | Add neon glow, cyberpunk grids, or purple-pink AI gradients |
| Use one indigo primary action per screen | Use indigo or violet for every button |
| Show status with icon + word + colour | Use colour alone to carry meaning |
| Use Manrope for headings and Inter for body | Add a third typeface or use all-caps body text |
| Let Clu be a quiet companion | Let the mascot cover text, follow the cursor on mobile, or animate non-stop |
| Use Bootstrap Icons | Mix icon packs or use emoji as icons |
| Keep copy short and honest | Use hype words ("revolutionary", "magic", "guaranteed") |

---

## 10. Phase 1 conflicts and Phase 2 decisions (brand)

| ID | Phase 1 | Phase 2 brief | Resolution |
|---|---|---|---|
| P2-D01 | Tagline "Clarity." (Q-05) | Tagline "Clarity Before Creativity." | Use **Clarity Before Creativity.** as the primary tagline. Keep "Clarity." as a small micro-tagline. |
| — | Logo concept not defined | Original mascot required | Create the original Clarity Frame mark (visual identity work) and the original mascot **Clu** (P2-D09 in File 00). Both are new work, not copies. |
| P2-D02 | Accent blue `#2563EB` | Indigo `#6366F1` family | Adopt the Indigo family; primary button fill `#4F46E5` for contrast. |
| P2-D06 | Footer: How it works, Help, Log in | Footer: About, Features, How It Works, Help Centre, Contact, Privacy Policy, Terms | Footer links About, Contact, Privacy and Terms to sections inside the Help Centre (P2-D17). No extra pages in the MVP. |

Next: **File 02 — Design Tokens and Foundations**.
