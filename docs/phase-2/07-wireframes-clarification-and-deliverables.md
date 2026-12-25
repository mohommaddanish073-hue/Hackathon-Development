# CLARUS — Phase 2: Wireframes and High-Fidelity Specs — Clarification and Deliverables

**Deliverables:** 7. Page wireframes · 8. High-fidelity UI direction · 9–11. Desktop, tablet and mobile layouts
**Pages in this file:** 9. Clarification Questions · 10. Project Brief Editor · 11. Deliverables Checklist
**Status:** Draft. Design specification only. No application code. Uses the app shell from File 06, Section 0.

---

## 1. Clarification Questions — `/projects/<id>/questions/`

### 1.1 Purpose

Give the user a prioritised, editable list of questions to ask the client (or, for a client, to answer), with one-click copy and a clear path to the brief.

| Question | Answer |
|---|---|
| Where am I? | The question list for this project (step 3 of 5). |
| What can I do here? | Review, select, edit, copy, resolve or dismiss questions; record the client's answers. |
| What should I do next? | **Generate Project Brief**. |

**Access:** owner. **Role labels:**

| Element | Freelancer / team / agency | Client |
|---|---|---|
| H1 | Clarification Questions | Questions to Answer |
| Subline | "Review these before you share them. Edit anything that does not sound right." | "Review these before you share them with your developer. Edit anything that does not sound right." |
| Info line | "These questions come from unclear, missing and conflicting items. They are suggestions, not final words — check them first." | "These questions come from unclear, missing and conflicting parts of your idea. They are suggestions to help you decide or explain." |
| Primary | **Generate Project Brief** | **Generate My Project Brief** |

### 1.2 Desktop wireframe

```
Breadcrumb: My Projects / E-commerce website for clothing business / Questions
┌─ MAIN ───────────────────────────────────────────────────────────────────────────────────────┐
│ Clarification Questions                                         [✓ 9 questions] [↑ 4 High]     │
│ Review these before you share them. Edit anything that does not sound right.                  │
│                                                                                              │
│ ① Request ━━━ ② Results ━━━ ③ Questions ━━━ ④ Brief ━━━ ⑤ Checklist     (step 3 active)       │
│                                                                                              │
│ ┌─ Info strip ─────────────────────────────────────────────────────────────────────────────┐ │
│ │ [i] These questions come from unclear, missing and conflicting items. They are suggestions,│ │
│ │     not final words — check them first. Edit anything that does not sound right.          │ │
│ └──────────────────────────────────────────────────────────────────────────────────────────┘ │
│                                                                                              │
│ [ All 9 ] [ ↑ High 4 ] [ — Medium 4 ] [ ↓ Low 1 ]         < Select all >   < Deselect all >   │
│                                                                                              │
│ ↑ HIGH PRIORITY (4)                                                                           │
│ ┌──────────────────────────────────────────────────────────────────────────────────────────┐ │
│ │ [✓] [↑ High]  "You asked to complete it 'ASAP'. What is the exact delivery date, and is   │ │
│ │                it fixed?"                                                [Edit] [Copy]    │ │
│ │      Why this matters: This changes the delivery plan and cost.        [✓ Mark resolved] │ │
│ │      About: Complete ASAP →                                                               │ │
│ │      ▸ Add the client's answer (optional)                                                 │ │
│ └──────────────────────────────────────────────────────────────────────────────────────────┘ │
│ ┌──────────────────────────────────────────────────────────────────────────────────────────┐ │
│ │ [✓] [↑ High]  "You asked for 'payment options'. Which payment methods do you want to offer │ │
│ │                (for example, card, bank transfer, cash on delivery or a mobile wallet)?"  │ │
│ │      Why this matters: This changes the checkout scope and cost.                          │ │
│ │      About: Payment options →                                                             │ │
│ └──────────────────────────────────────────────────────────────────────────────────────────┘ │
│ (2 more High cards ...)                                                                       │
│                                                                                              │
│ — MEDIUM PRIORITY (4)                                                                         │
│ (4 cards ...)                                                                                 │
│                                                                                              │
│ ▸ ↓ LOW PRIORITY — NICE TO ASK (1)                                  (collapsed by default)   │
│                                                                                              │
│ 1 question dismissed.  < Restore all >                                                        │
│                                                                                              │
│ ┌─ NEXT STEP BAR ──────────────────────────────────────────────────────────────────────────┐ │
│ │ 9 of 9 selected                     ( Copy Selected Questions )   [ Generate Project Brief → ] │
│ └──────────────────────────────────────────────────────────────────────────────────────────┘ │
└──────────────────────────────────────────────────────────────────────────────────────────────┘
```

**Single card anatomy (at rest / editing / resolved):**

```
AT REST
┌──────────────────────────────────────────────────────────────────────────────────────────────┐
│ [✓]  [↑ High]  Question text (16 px, 2–3 lines)                         [Edit]  [Copy]       │
│                Why this matters: one short line (14 px secondary)        [✓ Mark resolved]   │
│                About: Payment options →                                                     │
│                ▸ Add the client's answer (optional)                                          │
└──────────────────────────────────────────────────────────────────────────────────────────────┘

EDITING
┌──────────────────────────────────────────────────────────────────────────────────────────────┐
│ [✓]  [↑ High]  [Edited by you]                                                               │
│      Question                                                                                │
│      ┌────────────────────────────────────────────────────────────────────────────────────┐ │
│      │ Which payment methods do you want to offer? Examples: card, bank transfer...        │ │
│      └────────────────────────────────────────────────────────────────────────────────────┘ │
│      One topic per question. Plain words work best.               [ Save ]   < Cancel >      │
└──────────────────────────────────────────────────────────────────────────────────────────────┘

ANSWER OPEN
┌──────────────────────────────────────────────────────────────────────────────────────────────┐
│ ▾ Add the client's answer (optional)                                                         │
│   What the client replied                                                                   │
│   ┌────────────────────────────────────────────────────────────────────────────────────┐    │
│   │ We want card payments and cash on delivery.                                         │    │
│   └────────────────────────────────────────────────────────────────────────────────────┘    │
│   Saved. Answers appear in the brief appendix. They do not change the analysis until you     │
│   re-analyse (planned).                                                                     │
└──────────────────────────────────────────────────────────────────────────────────────────────┘

RESOLVED
┌──────────────────────────────────────────────────────────────────────────────────────────────┐
│ [✓]  [↑ High]  [✓ Resolved]  Question text ...                                     [Edit]     │
│      Why this matters: ...                                                                    │
│      About: ... →                                                                             │
│      < Reopen >   < Dismiss >                                                                 │
└──────────────────────────────────────────────────────────────────────────────────────────────┘
```

### 1.3 Mobile wireframe (390 px)

```
┌─ TOP BAR ─────────────────────────────┐
│ [☰] My Projects / E-commerce ... [?](H)│
├─ MAIN ────────────────────────────────┤
│ Clarification Questions               │
│ Review these before you share them... │
│ ① Req ━ ② Res ━ ③ Ques ━ ④ Brief ━ ⑤ C│ horizontal scroll
│ [i] These questions come from unclear,│
│     missing and conflicting items...  │
│ [All 9][↑4][—4][↓1]   (scroll)        │
│ < Select all >                        │
│ ↑ HIGH PRIORITY (4)                   │
│ ┌─ card ───────────────────────────┐  │
│ │ [✓] [↑ High]              [Edit] │  │
│ │ "You asked to complete it 'ASAP'.│  │
│ │  What is the exact delivery date,│  │
│ │  and is it fixed?"               │  │
│ │ Why this matters: ...            │  │
│ │ About: Complete ASAP →           │  │
│ │ [ Copy ]   [✓ Mark resolved]     │  │
│ │ ▸ Add the client's answer        │  │
│ └──────────────────────────────────┘  │
│ ...                                   │
│ ▸ ↓ LOW PRIORITY — NICE TO ASK (1)    │
│ ┌─ sticky bottom bar ──────────────┐  │
│ │ 9 of 9 selected                  │  │
│ │ ( Copy )  [ Generate Project Brief → ]│
│ └──────────────────────────────────┘  │
└───────────────────────────────────────┘
```

### 1.4 High-fidelity direction

| Aspect | Specification |
|---|---|
| Content width | List column max 920 px (keeps reading lines comfortable); content max 1120 px; the next-step bar spans the content width. |
| Header | H1 "Clarification Questions" (`type/h1` 28–32 px app) + status summary chips on the right (desktop): "9 questions" neutral chip, "4 High" priority chip. Subline 15 px `text/secondary`. |
| Info strip | `surface/subtle` or `cyan/soft` (`#0C2536`) with border `#1E5573`; `bi-info-circle` `#7DD3FC`; 14 px text; radius 12; padding 12–14 px. Not dismissible (it carries the review rule). |
| Filter tabs | All 9 · High 4 · Medium 4 · Low 1 as pill tabs (44 px tall, 12 px radius, border) — same pattern as Results filters. Active: `brand/soft` + `brand-400` border + `#F8FAFC` text; inactive: transparent + `text/secondary`; counts included in the label. `aria-pressed` on each. |
| Selection controls | Ghost text buttons "Select all" / "Deselect all" (44 px) on the right; shown as one toggle depending on state. Helper text near the list: "Ticked questions are included when you copy." 13 px muted. |
| Group headers | 13 px overline `text/secondary` with priority icon: "↑ HIGH PRIORITY (4)", "— MEDIUM PRIORITY (4)", "↓ LOW PRIORITY (1)". 16 px top margin, 8 px bottom. Low group is a `<details>` summary "Low priority — nice to ask (1)", collapsed by default; expanded automatically when the Low filter tab is selected. |
| Question card | `surface/card`, radius 16, border `border/subtle`, padding 16–20; grid: checkbox column 44 px + content. No lift on hover; border → `border/strong` on hover/focus-within. Resolved cards: left border 3 px `confirmed` green; card background unchanged; a "Resolved" badge (confirmed tint) sits before the question text. |
| Checkbox | 20 px box inside a 44 px hit target; native input styled with custom tick; default = checked (included in copy). Label via `aria-labelledby` pointing to the question text. Checked box: indigo fill `#4F46E5` with white tick? White tick is a graphic (3:1 needed); white on `#4F46E5` is 6.29:1 — good. Use `brand/600` fill for selection to separate it from "resolved" green. |
| Priority chip | Per File 02: High red tint (`#FCA5A5` on `#2B1517`), Medium amber tint, Low slate tint; icon + word. Shown at the start of the card. |
| Question text | `type/h4` 18 px Inter 600, `text/primary`, line-height 1.45; wraps fully (no truncation). Editable via Edit; the edited version shows a neutral chip "Edited by you" (`bi-pencil`, 12 px) next to the priority chip. |
| Why line | 14 px: label "Why this matters:" 500 `text/secondary` + rest `text/secondary`. Max 2 lines. |
| About link | 13 px: "About: " muted + finding title in `brand/400` underlined on hover, with `bi-arrow-right`; links to `/projects/<id>/analysis/<analysis_id>/#requirement-<id>`. On arrival, the target card gets an indigo left bar + outline for 2 s. 44 px min tap area on mobile. |
| Card actions | Desktop: right side, two rows of ghost buttons, 44 px min height: Row 1 "Edit" (`bi-pencil`) and "Copy" (`bi-copy`); Row 2 "Mark resolved" (`bi-check-circle`). On mobile: move to a full-width action row under the why/about lines: [Copy] [Mark resolved] [three-dot menu: Dismiss]. Icon-only copy uses `aria-label="Copy question"`; text labels are preferred where space allows. |
| Resolved state | Status change: query updates status to `asked` when there is no answer text, or `answered` when answer text exists. The UI calls both "Resolved". Badge `[✓ Resolved]`; actions become "Reopen" (ghost) and "Dismiss" (ghost, in menu). The card stays in its priority group; it is not removed. A resolved card remains copyable and editable. |
| Dismissed | Hidden from the list and from counts. A small line at the end: "1 question dismissed. Restore all" (ghost link, 44 px). If all questions are dismissed → empty state 1.6. |
| Client answer | `<details>` "Add the client's answer (optional)" under the card content; textarea 3 rows (max 2,000 chars per model), label "What the client replied"; helper "Saved when you finish typing. Answers appear in the brief appendix. They do not change the analysis until you re-analyse (planned)." Saves on blur or 1.5 s after typing stops; inline status "Saving…" → "Saved."; error inline + value kept. If an answer exists, the details summary shows "Client's answer added" with a check icon and opens by default? Keep collapsed with a "View answer" indicator; simpler: summary becomes "Client's answer (added)" and it opens to show the saved text. |
| Next-step bar | Desktop: card at the bottom of the list (not sticky needed, optional sticky): left "9 of 9 selected" 14 px secondary; right secondary **Copy Selected Questions** (`bi-copy`, 44–48 px) + primary **Generate Project Brief** (48 px, arrow). Copy disabled when 0 selected, helper tooltip "Select at least one question to copy." Mobile: sticky bottom bar: line "9 of 9 selected" 12 px muted; row: secondary icon+text "Copy" (48 px) + primary "Generate Project Brief" (flex 1, 48 px). Safe-area bottom padding. Shown only when questions exist. |
| Copy format | Plain text, grouped by priority, numbered continuously: `High priority` / `1. ...` / blank line / `Medium priority` / `5. ...` / blank line / `Low priority` / `9. ...`. Only selected questions; resolved questions are included if selected. No "why this matters" lines (keeps it short to paste into chat). Toast: "9 questions copied." |
| Edit mode | Replaces the question text with a labelled textarea (`max 350 chars` per model); helper "One topic per question. Plain words work best."; buttons secondary **Save** (`bi-check2`) + ghost **Cancel**; counter optional ("120 / 350"). Save calls the edit endpoint; success → text updates, "Edited by you" chip appears, toast "Question updated."; failure → inline error "Could not save your question. Your text is still here — try again." and buttons re-enabled. Focus returns to the question. Cancel restores the previous text. |

### 1.5 Sample content (9 questions — from Phase 1 File 05)

| # | Priority | Question | Why this matters | About |
|---|---|---|---|---|
| 1 | High | "You asked to complete it 'ASAP'. What is the exact delivery date, and is it fixed?" | "This changes the delivery plan and cost." | Complete ASAP |
| 2 | High | "You asked for 'payment options'. Which payment methods do you want to offer (for example, card, bank transfer, cash on delivery or a mobile wallet)?" | "This changes the checkout scope and cost." | Payment options |
| 3 | High | "How many products do you plan to sell on the website at launch?" | "The catalog size changes the build and the admin work." | Product count |
| 4 | High | "Who will add the product photos and descriptions — you or the developer?" | "This decides who owns the content work." | Content ownership |
| 5 | Medium | "What does 'modern' mean for your website? Share 1–2 reference websites or a style direction (for example: minimal, bold, colourful)." | "Design direction affects the layout work." | modern |
| 6 | Medium | "Do you need a customer login and order history, or is guest checkout enough?" | "Accounts add security and profile work." | Customer accounts |
| 7 | Medium | "Do you need an admin panel to manage products and orders?" | "An admin panel is a separate part of the build." | Admin panel |
| 8 | Medium | "How should orders be delivered or shipped, and what is the delivery charge rule?" | "Shipping rules affect checkout and order totals." | Shipping and delivery |
| 9 | Low | "What budget range have you set for the project?" | "A range helps you compare quotes and cut scope if needed." | Budget |

### 1.6 States

| State | Display |
|---|---|
| Default | Header, stepper, info strip, filter tabs, High/Medium groups, Low collapsed group, next-step bar. All questions ticked by default. |
| Filtered | Only that priority group is shown (Low opens automatically); filter tab pressed; live region "Showing High priority. 4 questions." |
| No questions | Empty state: Clu gentle/happy 96 px, "No questions needed — everything looks confirmed.", "You can go straight to your brief.", primary **Generate Project Brief**. Filters, info strip and next-step bar hidden. |
| All dismissed | "You dismissed all questions." + "You can restore them or go back to the results." Secondary **Restore all questions**, ghost link "Back to Results". |
| Some dismissed | Footer line "1 question dismissed. Restore all" below the Low group. |
| Editing | Inline textarea + Save/Cancel; other cards stay usable (only one edit at a time is fine; the design allows one open editor). |
| Save edit error | Inline error under the textarea; text kept; Save re-enabled. |
| Resolved | Badge + green left border; actions change to Reopen/Dismiss; counts of "selected" unchanged; toast "Marked as resolved. You can reopen it any time." |
| Answer saving | "Saving…" → "Saved."; failure inline error with value kept. |
| Copy success | Toast "9 questions copied." (or "Question copied."); copy icon becomes a check for 1.5 s. |
| Copy failure | Modal "Copy manually": read-only textarea with the numbered question text (auto-selected), helper "Press Ctrl + C (or ⌘ + C) to copy.", button **Close**. |
| Load failure | Inline alert: "We could not load your questions. Refresh to try again." + secondary **Try Again**. Header remains. |
| Status/selection while offline | Toggle reverts + alert toast "Could not save. Check your connection and try again." |

### 1.7 Interactions and motion

- Checkbox toggle: tick 200 ms; selected count updates inline; copy button enabled/disabled. No page jump.
- Filter tab: 150 ms panel crossfade; no re-stagger. Low group opens with a 200 ms fade/grid-rows transition.
- Edit: textarea appears instantly, focus on the textarea with the cursor at the end; no height animation. Save/cancel 150 ms state change.
- Mark resolved: badge fades in 200 ms + check draw; card left border appears (no layout shift: reserve the 3 px border via transparent border on all cards). Reopen reverses. Toast 4 s.
- Answer details: opens with 200 ms fade; autosave status swaps 150 ms.
- Copy: toast + icon swap. No success confetti.
- First load: cards fade/rise 8 px, stagger 50 ms, capped at 6 cards (last starts ≤ 250 ms). Reduced motion: instant.
- Next-step bar: primary loading not needed (navigation); if generating the brief takes time, the button shows a spinner + "Preparing your brief…" and all other actions disable.

### 1.8 Responsive behaviour

| Element | Desktop ≥1200 | Tablet 768–1199 | Mobile <768 |
|---|---|---|---|
| Width | List max 920 px | Full content width | Full width |
| Header | Title + chips right | Title + chips right | Title; chips wrap under the title |
| Filter tabs | One row; selection buttons right | Same; wraps if tight | Horizontal scroll row (no page scroll); selection toggle below |
| Question card | Checkbox | content | actions right (2 rows) | Actions move under content; buttons wrap; 44 px min |
| Group | High/Medium/Low | Same | Same; Low collapsed |
| Answer editor | Textarea 3 rows | Same | Same; 16 px text |
| Next-step bar | Card at the end | Card at the end | Sticky bottom; "Copy" secondary + primary flex; safe-area padding; main bottom padding 96 px |

### 1.9 Accessibility

- Filter tabs: `<button aria-pressed>` with counts; live region announces the visible group and count.
- Each question is an `<article>`; question text is the heading (`<h3>`); checkbox has `aria-labelledby` to the question text; priority chip icon is `aria-hidden` with visible word.
- Edit textarea has a visible label "Question", helper linked with `aria-describedby`, and errors linked. Focus moves into the textarea when Edit opens; on Save/Cancel, focus returns to the Edit button.
- "Copy" buttons have names that include the question context where there are several ("Copy question 1: exact delivery date"), or at least accessible text "Copy question". Icon-only versions have tooltips.
- `<details>` for answers and Low group uses native `<summary>` with a visible chevron and 44 px target.
- Resolved/dismissed changes announced via `role="status"` ("Question marked as resolved.").
- Copy fallback modal: focus trap, Esc closes, focus returns to the copy button; textarea is labelled "Questions text" and read-only.
- Sticky mobile bar does not hide focused cards; `scroll-padding-bottom` on the main container.
- Reduced motion: instant filter, instant details, no reveal/stagger.

---

## 2. Project Brief Editor — `/projects/<id>/brief/`

### 2.1 Purpose

A clean document workspace where the user reviews and edits the brief, keeps unresolved items visibly "To be confirmed", and exports or continues to the checklist. The user controls the final document.

| Question | Answer |
|---|---|
| Where am I? | The editable brief for this project (step 4 of 5). |
| What can I do here? | Edit sections, review confirmed requirements and TBC items, save, copy, export PDF. |
| What should I do next? | **Generate Checklist**. |

**Access:** owner. **Role labels:** client sees H1 "My Project Brief", primary "Generate My Checklist", and friendlier helpers; section names stay the same.

### 2.2 Desktop wireframe

```
Breadcrumb: My Projects / E-commerce website for clothing business / Brief
┌─ MAIN ───────────────────────────────────────────────────────────────────────────────────────┐
│ Project Brief   [✦ AI draft — review before sharing]                    Saved at 10:42 ✓     │
│ E-commerce website for clothing business · Version 1       ( Save Brief ) ( Copy Brief ) ( Export PDF ) │
│ < Back to Questions >                                                                         │
│ ① Request ━━━ ② Results ━━━ ③ Questions ━━━ ④ Brief ━━━ ⑤ Checklist     (step 4 active)       │
│                                                                                              │
│ ┌─ AI draft banner ────────────────────────────────────────────────────────────────────────┐ │
│ │ [✦] AI draft — review before sharing. Check every section. Missing details stay marked    │ │
│ │     "To be confirmed".                                                                   │ │
│ └──────────────────────────────────────────────────────────────────────────────────────────┘ │
│                                                                                              │
│ ┌─ OUTLINE · 220 px sticky ─┐ ┌─ DOCUMENT · max 760 px, "paper" card ─────────────────────┐  │
│ │ ON THIS PAGE              │ │ E-commerce website for clothing business                   │  │
│ │ 01 Project overview       │ │ Prepared with CLARUS · 25 December 2026 · Version 1       │  │
│ │ 02 Objectives             │ │ [✦ AI draft]                                              │  │
│ │ 03 Confirmed requirements │ │ ─────────────────────────────────────────────────────────  │  │
│ │ 04 Deliverables           │ │ 01  PROJECT OVERVIEW                          [editable]  │  │
│ │ 05 Timeline               │ │ Short summary, 2–3 sentences. Use only confirmed facts.   │  │
│ │ 06 Constraints            │ │ ┌──────────────────────────────────────────────────────┐  │  │
│ │ 07 Responsibilities       │ │ │ An e-commerce website for a clothing business.       │  │  │
│ │ 08 Budget                 │ │ └──────────────────────────────────────────────────────┘  │  │
│ │ 09 To be confirmed (8)    │ │                                                           │  │
│ │ 10 Client answers         │ │ 02  OBJECTIVES                              [editable]   │  │
│ │                           │ │ One objective per line.                                   │  │
│ │ (scroll-spy highlights    │ │ ┌──────────────────────────────────────────────────────┐  │  │
│ │  the current section)     │ │ │ To sell clothing online with a clear product catalog.│  │  │
│ │                           │ │ └──────────────────────────────────────────────────────┘  │  │
│ │                           │ │                                                           │  │
│ │                           │ │ 03  CONFIRMED REQUIREMENTS (2)        [from analysis · lock]│  │
│ │                           │ │ Only confirmed items from the request appear here.        │  │
│ │                           │ │ ✓ E-commerce website    "Client said: e-commerce website" │  │
│ │                           │ │ ✓ Clothing business     "Client said: for my clothing..." │  │
│ │                           │ │                                                           │  │
│ │                           │ │ 04  DELIVERABLES                            [editable]   │  │
│ │                           │ │ One deliverable per line.                                 │  │
│ │                           │ │ ┌──────────────────────────────────────────────────────┐  │  │
│ │                           │ │ │ E-commerce website                                   │  │  │
│ │                           │ │ └──────────────────────────────────────────────────────┘  │  │
│ │                           │ │                                                           │  │
│ │                           │ │ 05  TIMELINE                       [editable · TBC chip] │  │
│ │                           │ │ ┌──────────────────────────────────────────────────────┐  │  │
│ │                           │ │ │ [To be confirmed]                                    │  │  │
│ │                           │ │ └──────────────────────────────────────────────────────┘  │  │
│ │                           │ │ 06  CONSTRAINTS / 07 RESPONSIBILITIES / 08 BUDGET          │  │
│ │                           │ │ ... same pattern, empty fields show "To be confirmed" ...  │  │
│ │                           │ │                                                           │  │
│ │                           │ │ 09  TO BE CONFIRMED (8)                   [from analysis · lock]│
│ │                           │ │ These items are not agreed. They stay "To be confirmed"    │  │
│ │                           │ │ until they are confirmed.                                  │  │
│ │                           │ │ ┌──────────────────────────────────────────────────────┐  │  │
│ │                           │ │ │ [? TBC] Payment methods      Open question →         │  │  │
│ │                           │ │ │         Client asked for payment options but named   │  │  │
│ │                           │ │ │         no methods.                                  │  │  │
│ │                           │ │ └──────────────────────────────────────────────────────┘  │  │
│ │                           │ │ (more TBC rows ...)                                       │  │
│ │                           │ │                                                           │  │
│ │                           │ │ 10  CLIENT ANSWERS (appendix, only when answers exist)     │  │
│ │                           │ │ [Provided by client — not re-analysed]                     │  │
│ │                           │ │ Q: ...   A: ...                                            │  │
│ └───────────────────────────┘ └───────────────────────────────────────────────────────────┘  │
│                                                                                              │
│ ┌─ NEXT STEP BAR ──────────────────────────────────────────────────────────────────────────┐ │
│ │ Next: turn this brief into a checklist you can track.        [ Generate Checklist → ]    │ │
│ └──────────────────────────────────────────────────────────────────────────────────────────┘ │
└──────────────────────────────────────────────────────────────────────────────────────────────┘
```

### 2.3 Mobile wireframe (390 px)

```
┌─ TOP BAR ─────────────────────────────┐
│ [☰] My Projects / E-commerce ... [?](H)│
├─ MAIN ────────────────────────────────┤
│ Project Brief                         │
│ [✦ AI draft — review before sharing]  │
│ E-commerce website... · v1            │
│ Saved at 10:42 ✓                      │
│ < Back to Questions >                 │
│ ① ━ ② ━ ③ ━ ④ Brief ━ ⑤             │ horizontal scroll stepper
│ [✦] AI draft — review before sharing. │
│     Missing details stay TBC.         │
│ [ On this page ▼ ]                    │ jump list (<details>/select)
│ ┌─ DOCUMENT ───────────────────────┐  │
│ │ E-commerce website...             │  │
│ │ Prepared with CLARUS · 25 Dec 2026│  │
│ │ 01 PROJECT OVERVIEW               │  │
│ │ [textarea, auto-grow]             │  │
│ │ 02 OBJECTIVES                     │  │
│ │ [textarea]                        │  │
│ │ 03 CONFIRMED REQUIREMENTS (2)     │  │
│ │ ✓ E-commerce website              │  │
│ │   Client said: "e-commerce..."    │  │
│ │ 04 DELIVERABLES ...               │  │
│ │ 05 TIMELINE — [To be confirmed]   │  │
│ │ ...                               │  │
│ │ 09 TO BE CONFIRMED (8)            │  │
│ │ [? TBC] Payment methods           │  │
│ │ ...                               │  │
│ └───────────────────────────────────┘  │
│ [Copy] [PDF] [⋯]  (secondary actions)  │
│ ┌─ sticky bottom bar ──────────────┐  │
│ │ [ Generate Checklist → ]          │  │ full width 48 px
│ └──────────────────────────────────┘  │
└───────────────────────────────────────┘
```

### 2.4 High-fidelity direction

| Aspect | Specification |
|---|---|
| Grid | ≥1200 px: outline 220 px sticky + document max 760 px; gap 32 px. 992–1199 px: outline becomes a horizontal "Jump to section" chip row above the document. <992 px: single column, outline is a `<details>` "On this page" list or a labelled `<select>` jump menu. |
| Page background | `surface/base`; document "paper" = `surface/card` `#121A2A`, radius 24, border `border/subtle`, padding 40 px desktop / 32 tablet / 20 mobile, `shadow/card`. No page texture. |
| Severity of "AI draft" | Status chip: `brand/soft`/violet style? Use the Info/AI tag from File 02: `#7DD3FC` text on `#0C2536` border `#1E5573` with `bi-stars`, label "AI draft — review before sharing". When the user edits any section: chip switches to neutral/info "Edited by you" (`bi-pencil`); if approved (P1): confirmed tint "Approved" (`bi-check-circle`). The chip never disappears while draft. |
| Header layout | Row 1: H1 "Project Brief" + status chip; right: Save/Last saved status. Row 2: project title · Version n; right: secondary **Save Brief**, secondary **Copy Brief**, secondary **Export PDF**. Row 3: ghost "← Back to Questions". Stepper below. On mobile, actions move to a row of secondary buttons under the document or compact icon buttons in the top bar? Use a row under the header wrapping: [Save Brief] [Copy Brief] [Export PDF] (44 px) — all visible, no hidden actions. |
| AI banner | `surface/subtle` with info icon `#7DD3FC`; 14 px text; radius 12; padding 12–14; shown only while draft. Text: "AI draft — review before sharing. Check every section. Missing details stay marked 'To be confirmed'." |
| Outline | Label "ON THIS PAGE" overline; links 14 px `text/secondary`, 36 px min height, 8 px radius; active section: `text/primary` + 2 px left indigo bar + `brand/soft` background; scroll-spy (IntersectionObserver) optional but specified; every link jumps to the section heading (`scroll-margin-top: 88px`). Not interactive on mobile? Use the jump list. |
| Document header | Project title H2 (24–28 px Manrope 700); meta 13 px muted "Prepared with CLARUS · 25 December 2026 · Version 1"; AI chip. Divider 1 px `border/subtle`. |
| Section pattern | Section number in 12 px overline `brand/300` (e.g., "01") + title H3 20 px + right-side label: "Editable" (13 px muted, `bi-pencil`) or "From analysis" (13 px muted, `bi-lock`). Section spacing 32 px with 1 px dividers between. Helper text 13 px `text/secondary` under the title; field below. |
| Editable fields | Real `<textarea>` (auto-grow, min-height 64 px) or `<input>` for short fields, labelled via `aria-labelledby`/visible label. Styling: font 16 px Inter, line-height 1.65, `text/primary`; background transparent; border 1 px transparent; radius 10; padding 10 px 12 px; hover border `border/subtle` + bg `surface/subtle` at 50%; focus border `brand/500` + bg `surface/subtle` + focus ring. Empty value: placeholder "To be confirmed" in `text/muted` plus a TBC chip shown at the right of the field label; once the user types, the TBC chip hides for that field. Lists ("one per line") use a textarea; the rendered preview keeps line breaks. |
| Confirmed requirements (read-only) | Lock label "From analysis" + helper "Only confirmed items from the request appear here. Edit the request to change them." List rows: `[✓ Confirmed]` badge + item text 15 px 600 + small quote "Client said: “…”" 13 px secondary below. Grouped by category if > 5 items (simple sub-labels). Read-only: no textarea, no edit button. If none: "No confirmed requirements yet — to be confirmed." with TBC chip. |
| To be confirmed (read-only) | Header "To be confirmed (8)" + "From analysis" lock label. Helper: "These items are not agreed. They stay 'To be confirmed' until they are confirmed." Rows: `[? TBC]` badge + title 15 px 600 + reason 13 px secondary + ghost link "Open question →" when linked. Rows stay in this section; they cannot be moved to confirmed sections. Every unresolved item from the analysis appears here. |
| Client answers (read-only appendix) | Shown only when at least one answer exists. Header "Client answers" + neutral chip "Provided by client — not re-analysed". Each row: question 14 px 600 + answer 14 px secondary; divider between rows. |
| Autosave | Per field: 1.5 s after typing stops, or on blur. Header status: "Saving…" (14 px with 14 px spinner) → "Saved at 10:42" (check icon, confirmed text? Use `text/secondary` with `bi-check2` in confirmed green; icon + time). Failure: red banner at the very top of the document (above the header): `bi-exclamation-octagon` + "Could not save your changes. Your text is still here — try saving again." + secondary **Retry Save**; header status "Not saved". Banner `role="alert"`. Text is never discarded. Manual **Save Brief** saves immediately; toast "Brief saved." |
| Copy Brief | Secondary button. Copies plain text of all sections: title, date, overview, objectives, confirmed requirements (with quotes), deliverables, timeline, constraints, responsibilities, budget, TBC list, client answers. Success: toast "Brief copied." + icon check 1.5 s. Failure: modal "Copy manually" with read-only textarea (auto-selected), helper "Press Ctrl + C (or ⌘ + C) to copy.", **Close**. |
| Export PDF | Secondary button with `bi-download`. On click: spinner + "Preparing PDF…" (width fixed, `aria-busy`), then download starts; toast "PDF downloaded." On error: toast "We could not create the PDF. Try Copy Brief instead." with action "Copy brief". Filename: `clarus-brief-<project-slug>-v<n>.pdf` (Phase 18). |
| Generate Checklist | Primary in the next-step bar (bottom of content on desktop; sticky bottom on mobile, full width). If no checklist exists → creates and opens `/projects/<id>/checklist/`. If a checklist exists → confirm modal "Update your checklist?" with text "New items from this brief will be added. Items you ticked done stay done." Buttons: Cancel (secondary) and **Update Checklist** (primary in the modal). |
| Empty state (no brief) | Card centred max 560 px: Clu gentle 96 px; H2 "No brief yet."; text "Generate one from your confirmed requirements."; primary **Generate Project Brief**; ghost "Back to Results". No outline, no document. |
| Loading (generation) | Button spinner "Generating brief…" or full-card skeleton with 4 block lines; `aria-busy`. |

**Brief content JSON mapping (Phase 1 File 06):** `overview` → Section 01; `goals` → 02; `confirmed_requirements` → 03 (read-only); `deliverables` → 04; `timeline` → 05; `constraints` → 06; `responsibilities` → 07; `budget` → 08; `tbc` → 09 (read-only); `client_answers` → 10 (read-only, only when present). Empty text fields display "To be confirmed" with a TBC chip; they are never blank and never filled with invented content.

### 2.5 States

| State | Display |
|---|---|
| Default (draft) | AI chip + banner; all sections; empty fields show TBC. |
| Edited | After the first successful edit, chip → "Edited by you"; banner hidden; autosave status visible. |
| Approved (P1) | Chip "Approved" (confirmed tint); banner hidden; approve toggle in overflow menu (P1 only). |
| Saving | Header "Saving…"; edits remain interactive. |
| Save error | Red banner top of document + Retry Save; header "Not saved"; text kept; other edits still allowed (will retry on next autosave). |
| Copy failure | Copy fallback modal. |
| PDF generating / error | Button spinner / toast with "Copy brief" action. |
| Checklist exists → Generate Checklist | Confirmation modal (update checklist). |
| No brief | Empty state. |
| Generation fails | Inline alert in place of the document: "We could not create the brief. Your analysis is safe. Try again." + primary **Try Again**. |
| Not owner / not found | Custom 404. |

### 2.6 Interactions and motion

- Click/tap a section title? No — only via the outline links. Outline anchors smooth-scroll (400 ms; instant reduced motion) and land with the heading visible below the sticky top bar (`scroll-margin-top: 88px`).
- Typing: no animation. Autosave status text swaps with 150 ms fade. Saving spinner rotates (0.8 s linear). Save success check draws 200 ms.
- Textarea auto-grow: height updates on input without transition (animating height would be heavy); width stays fixed.
- TBC chip hides when a field becomes non-empty (150 ms opacity); it reappears if the field is cleared.
- Copy/PDF toasts per File 04.
- Confirmation modal and copy modal per File 04 (focus trap, Esc closes, focus returns).
- First load: optional 150 ms fade of the document; no stagger of sections.
- Reduced motion: instant everything; no spinners (static "Saving…" text).

### 2.7 Responsive behaviour

| Element | Desktop ≥1200 | Tablet 768–1199 | Mobile <768 |
|---|---|---|---|
| Layout | Outline 220 sticky + document 760 | Outline becomes a horizontal "Jump to section" chip row (scrollable) above the document; document full width | Single column; outline becomes a `<details>` "On this page" jump list |
| Paper | Padding 40, radius 24 | Padding 32, radius 20 | Padding 20, radius 16 |
| Header actions | Save, Copy, Export inline right | Wrap to a second row | Row of three secondary buttons under the meta, wrap allowed |
| Next step | Card at the end | Card at the end | Sticky bottom bar, primary full width, safe-area padding; main bottom padding 96 px |
| Sections | 32 px spacing | 28 px | 20 px; helper text wraps |
| Confirmed / TBC rows | Badge + text inline | Same | Badge on top, text below; quote wraps |
| Textareas | 16 px, auto-grow | 16 px | 16 px (prevents iOS zoom) |

### 2.8 Accessibility

- Every editable field has a visible label and an associated helper via `aria-describedby`; use real `<textarea>` elements (not `contenteditable`).
- Section headings are `<h2>`/`<h3>` in order; the document title is `<h2>` under the page `<h1>`.
- Autosave status is a polite live region ("Saving…", "Saved at 10:42", "Not saved"); error banner is `role="alert"`. Do not announce every keystroke.
- Read-only sections are clear in text ("From analysis") and visually (lock icon); TBC items have the text badge "TBC" and a description; no control lets a user tick or move them into confirmed sections.
- Outline links are real anchors; the target heading receives focus (`tabindex="-1"`); active state is not colour-only (left bar + background + text weight).
- Copy fallback modal: focus trap, Esc closes, auto-select text, close button focus returns to the Copy button.
- Export button exposes `aria-busy` while generating; success/failure via toast (`role="status"` / `role="alert"`).
- Sticky bottom bar does not cover focused fields; scroll padding bottom 96 px.
- Contrast: helper text `text/secondary` on card 6.79:1; muted on card 4.99:1; TBC badge 8.93:1.
- Reduced motion: no smooth scroll, no spinners (text status), no fade animations.

---

## 3. Deliverables Checklist — `/projects/<id>/checklist/`

### 3.1 Purpose

Turn the brief into a trackable to-do list, with unresolved items kept separate and **not** treated as agreed work.

| Question | Answer |
|---|---|
| Where am I? | The checklist for this project (step 5 of 5). |
| What can I do here? | Tick off work items, see pending items that wait for answers, track progress, copy or export. |
| What should I do next? | **Export Brief as PDF**. |

**Access:** owner. **Role labels:** client sees same title; helper "Work items are ready to start. Pending items wait for your answers."; primary "Export My Brief as PDF"? Keep Phase 1 label **Export Brief as PDF** for both roles (consistent button labels).

### 3.2 Desktop wireframe

```
Breadcrumb: My Projects / E-commerce website for clothing business / Checklist
┌─ MAIN ───────────────────────────────────────────────────────────────────────────────────────┐
│ Deliverables Checklist                    [9 work items] [6 pending]   ( Copy Brief )         │
│ Work items are ready to start. Pending items wait for the client's answers.  < Back to Brief >│
│                                                                                              │
│ ① Request ━━━ ② Results ━━━ ③ Questions ━━━ ④ Brief ━━━ ⑤ Checklist     (step 5 active)       │
│                                                                                              │
│ ┌─ PROGRESS ───────────────────────────────────────────────────────────────────────────────┐ │
│ │ 4 of 9 work items done — 44%                                                             │ │
│ │ [████████████████░░░░░░░░░░░░░░░░░░░░░░░░]                                               │ │
│ │ Pending items are not counted in progress.                                               │ │
│ └──────────────────────────────────────────────────────────────────────────────────────────┘ │
│                                                                                              │
│ READY TO WORK ON (9)                                                 < + Add item > (P1)    │
│ ┌──────────────────────────────────────────────────────────────────────────────────────────┐ │
│ │ [✓]  Build core e-commerce website (scope per brief)            [Feature] [ — Medium ] [✓ Done] │
│ │      Confirmed in your request: "e-commerce website"                                     │ │
│ ├──────────────────────────────────────────────────────────────────────────────────────────┤ │
│ │ [ ]  Plan launch before 15 March                                [Date]    [ ↑ High ]    [To do]  │
│ │      From your brief: confirmed launch date                                              │ │
│ ├──────────────────────────────────────────────────────────────────────────────────────────┤ │
│ │ [ ]  Deliver the e-commerce website                              [Deliverable] [— Medium] [To do] │
│ │      From your brief: deliverable                                                        │ │
│ ├──────────────────────────────────────────────────────────────────────────────────────────┤ │
│ │ [ ]  ... (6 more work items)                                                             │ │
│ └──────────────────────────────────────────────────────────────────────────────────────────┘ │
│                                                                                              │
│ PENDING — WAITING FOR CONFIRMATION (6)   [lock icon]                                         │
│ These are not agreed tasks. They unlock when the client confirms them.                       │
│ ┌──────────────────────────────────────────────────────────────────────────────────────────┐ │
│ │ [lock]  Payment methods                                        [Pending]   Priority: —     │ │
│ │         Waiting for: payment methods. Not agreed yet.              Open question →        │ │
│ ├──────────────────────────────────────────────────────────────────────────────────────────┤ │
│ │ [lock]  Product count                                          [Pending]   Priority: —     │ │
│ │         Waiting for: number of products. Not agreed yet.           Open question →        │ │
│ ├──────────────────────────────────────────────────────────────────────────────────────────┤ │
│ │ (4 more pending items ...)                                                               │ │
│ └──────────────────────────────────────────────────────────────────────────────────────────┘ │
│                                                                                              │
│ ┌─ NEXT STEP BAR ──────────────────────────────────────────────────────────────────────────┐ │
│ │ Export the brief with the checklist appendix.                   [ Export Brief as PDF ↓ ] │ │
│ └──────────────────────────────────────────────────────────────────────────────────────────┘ │
└──────────────────────────────────────────────────────────────────────────────────────────────┘
```

### 3.3 Mobile wireframe (390 px)

```
┌─ TOP BAR ─────────────────────────────┐
│ [☰] My Projects / E-commerce ... [?](H)│
├─ MAIN ────────────────────────────────┤
│ Deliverables Checklist                │
│ Work items are ready to start...      │
│ ① ━ ② ━ ③ ━ ④ ━ ⑤ Checklist          │ horizontal scroll stepper
│ ┌─ progress ───────────────────────┐  │
│ │ 4 of 9 work items done — 44%     │  │
│ │ [██████████░░░░░░░░░░░░░░]       │  │
│ │ Pending items are not counted.   │  │
│ └──────────────────────────────────┘  │
│ READY TO WORK ON (9)                  │
│ ┌─ card ───────────────────────────┐  │
│ │ [✓] Build core e-commerce website│  │
│ │     Confirmed in your request... │  │
│ │     [Feature] [Medium] [✓ Done]  │  │
│ └──────────────────────────────────┘  │
│ ┌─ card ───────────────────────────┐  │
│ │ [ ] Plan launch before 15 March  │  │
│ │     From your brief: date        │  │
│ │     [Date] [High] [To do]        │  │
│ └──────────────────────────────────┘  │
│ PENDING — WAITING FOR CONFIRMATION (6)│
│ ┌─ card ───────────────────────────┐  │
│ │ [lock] Payment methods           │  │
│ │ Waiting for: payment methods...  │  │
│ │ [Pending]  Priority: —           │  │
│ │ Open question →                  │  │
│ └──────────────────────────────────┘  │
│ [Copy Brief]  (secondary row)         │
│ ┌─ sticky bottom bar ──────────────┐  │
│ │ [ Export Brief as PDF ↓ ]        │  │ full width 48 px
│ └──────────────────────────────────┘  │
└───────────────────────────────────────┘
```

### 3.4 High-fidelity direction

| Aspect | Specification |
|---|---|
| Content width | Main content max 1000 px (list rows read better a little narrower than 1120). |
| Header | H1 "Deliverables Checklist"; summary chips right (desktop): "9 work items" neutral, "6 pending" amber tint; subline 15 px secondary; secondary **Copy Brief**; ghost **Back to Brief**. Client helper: "Work items are ready to start. Pending items wait for your answers." |
| Progress card | `surface/card`, radius 16, border, padding 20; label 16 px 600 "4 of 9 work items done — 44%" (tabular numbers); bar 8 px, track `surface/subtle`, fill `brand/500` (indigo), radius pill; helper 13 px muted "Pending items are not counted in progress."; if 0 work items: show "No work items yet." and hide bar. `role="progressbar"` with values. |
| Work group header | Overline "READY TO WORK ON (9)"; helper 13 px muted "Ticked items are done. Progress counts only these items."; P1 ghost "+ Add item" at the right (hidden in the MVP). |
| Work row | `surface/card` list container with 1 px dividers (not separate cards), radius 16, border; each row min-height 72 px, padding 14–16 px; grid columns: checkbox 44 px | task + description (flex) | source chip 120 px | priority chip 100 px | status 100 px. Task title 16 px Inter 600 `text/primary`; description 13 px `text/secondary`; no truncation of titles (wrap; most are short). Row hover: background `surface/elevated` (non-clickable except checkbox). Done row: title stays readable (no strikethrough), status badge "Done" confirmed tint, checkbox checked; a very subtle confirmed tint on the checkbox only. |
| Checkbox | 24 px visual box inside a 44 px hit area; unchecked: 1.5 px `#64748B` border on `surface/subtle`, radius 6; checked: fill `#22C55E`, check icon `#052E16` (6.54:1), draw animation 200 ms. Focus ring around the 44 px hit area. Label: the task title (`aria-labelledby`). |
| Source chip | Neutral chip (24–26 px): icon + word. Deliverable (`bi-file-earmark-text` "Deliverable"), Feature (`bi-puzzle` "Feature"), Date (`bi-calendar-event` "Date"), Yours (`bi-person` "Yours", P1), Pending (`bi-hourglass-split` "Pending" in the pending group header/status). |
| Priority chip | Derived presentation label (no schema change; see 3.5): High for confirmed date items (`source=date`), Medium for confirmed deliverables and features, "—" for pending items. Use the File 02 priority chips for High/Medium/Low; for "—" show a muted dash with tooltip "Priority is set when this becomes a work item." Pending items are not tasks, so they get no High/Medium/Low. |
| Status chip | Work: "To do" (neutral chip, `bi-circle`, `#CBD5E1` on `#172033`) / "Done" (confirmed tint, `bi-check-circle-fill`). Pending: "Pending" (amber tint, `bi-hourglass-split`), never "To do". Status changes immediately on toggle (optimistic), and the server confirms; on failure, revert + error toast. |
| Description line | Derived from the source (not a new stored field): Feature → "Confirmed in your request: “{evidence quote}”"; Deliverable → "From your brief: {deliverable text}"; Date → "From your brief: confirmed date “{date quote}”"; Pending → "Waiting for: {missing detail}. Not agreed yet."; user item (P1) → "Added by you." |
| Group order | Work group first, then Pending group. This mirrors the message "do the clear work, chase the unclear parts". |
| Pending group | Header overline "PENDING — WAITING FOR CONFIRMATION (6)" with `bi-lock` icon; helper 14 px secondary "These are not agreed tasks. They unlock when the client confirms them." Rows: `surface/card` list container; left 44 px circle with `bi-lock` (muted) instead of a checkbox; no checkbox, no tick action; title 16 px 600; description "Waiting for: …"; status chip "Pending"; priority "—"; ghost link "Open question →" (when linked; 44 px tap) → `/projects/<id>/questions/#question-<id>`. Tooltip on the lock/status also explains, but the helper text is always visible. |
| All-done success | When all work items are done (and there is at least one work item): show a success card above the groups: `#0D2B1E` panel with border `#1E6B45`; 40 px check icon circle; H2 20 px "All work items are done."; text 14 px: if pending > 0 "Pending items are still waiting for the client." else "Everything in this checklist is complete."; Clu 80 px celebrating once (optional, `aria-hidden`). The card remains visible on reload while all items are done. |
| Copy Brief | Secondary in the header. Same copy/fallback behaviour and toast as the brief editor. |
| Next-step bar | Desktop: card at the bottom: text "Export the brief with the checklist appendix." + primary **Export Brief as PDF** with `bi-download`, 48 px. On click: spinner + "Preparing PDF…" (width fixed), then download; toast "PDF downloaded." Error: toast "We could not create the PDF. Try Copy Brief instead." with action "Copy brief". Mobile: sticky bottom bar with the primary full width (48 px) + safe-area padding; main bottom padding 96 px. |
| Empty state (no checklist) | Card centred max 560 px: Clu gentle 96 px; H2 "No checklist yet."; text "Generate one from your brief."; primary **Generate Checklist** → `/projects/<id>/brief/` (or generates directly if the brief exists; design links to the brief with the primary CTA there) — implement as a POST to generate, then reload; ghost "Back to Brief". |
| Loading (generation/PDF) | Button spinners as above; skeleton rows if the checklist is fetched. |

### 3.5 Checklist data and derived labels (no schema change)

Phase 1 `ChecklistItem` stores: title, `item_group` (`work` / `pending`), `source` (`deliverable` / `feature` / `date` / `tbc` / `user`), `is_done`, order, timestamps. The Phase 2 brief asks for a **Description** and **Priority** in the checklist. To avoid silently changing the database, both are **derived presentation values**:

| Source | Description (derived) | Priority (derived) | Status |
|---|---|---|---|
| `feature` (work) | "Confirmed in your request: “{quote}”" | Medium — "Core work" | To do / Done |
| `deliverable` (work) | "From your brief: {deliverable text}" | Medium — "Deliverable" | To do / Done |
| `date` (work) | "From your brief: confirmed date “{quote}”" | High — "Fixed date" | To do / Done |
| `user` (work, P1) | "Added by you." | Medium — "Added by you" | To do / Done |
| `tbc` (pending) | "Waiting for: {missing detail}. Not agreed yet." | — (not a task yet) | Pending only |

If the team later wants user-set priorities, add a nullable `priority` field to `ChecklistItem` in Phase 19 (recommended only if needed). This must be approved as a scope change; the default MVP uses the derived labels.

**Example work items for the sample project (9 total, 4 done, 44%):** Build core e-commerce website (`feature`, Medium, Done); Plan launch before the confirmed date (`date`, High, To do or Done); Deliver the website (`deliverable`, Medium); Present product catalog (derived from confirmed project type; `feature`); Add a product detail view; Create a checkout flow; Set up an order confirmation message; Prepare a simple admin guide (`deliverable`); Review the site on mobile. The exact generation rules stay in Phase 1 File 05; labels here are examples for the UI.

**Example pending items (6):** Payment methods; Product count; Content ownership; Customer accounts; Shipping and delivery rules; Admin panel. Each shows "Waiting for: …" and links to its question. Pending items never become tickable.

### 3.6 States

| State | Display |
|---|---|
| Default | Header, stepper, progress card, work group, pending group, next-step bar. |
| Toggling | Checkbox ticks immediately (optimistic); progress bar + label update (300 ms); status chip changes; checkbox disabled during the request? Keep it enabled but ignore double-clicks while pending (one request per item). |
| Toggle fails | Checkbox reverts, status chip reverts, progress reverts, error toast "Could not update this item. Check your connection and try again." Focus stays on the checkbox. |
| All work items done | Success card (3.4) above the groups; Clu celebrates once; progress 100%; pending group still visible if any. |
| No checklist | Empty state. |
| No work items, only pending | Progress card shows "No work items yet." + helper "Pending items unlock when the client confirms them." Work group hidden; pending group shown. |
| Export generating / error | Button spinner / toast with Copy brief action. |
| Copy failure | Copy fallback modal. |
| Load error | Inline alert "We could not load your checklist. Refresh to try again." + secondary **Try Again**. |
| Offline | Top banner; checkbox toggles disabled with tooltip "You are offline."; content still readable. |
| P1 states | "+ Add item" button and "Yours" source chip; not built in the MVP. |

### 3.7 Interactions and motion

- Checkbox toggle: tick 200 ms; status chip/border 150 ms; progress bar 300 ms; live region announces "Item marked done. 5 of 9 work items done." On failure, reverse instantly + error toast.
- All-done: success card fades/rises 8 px (300 ms); check icon draws 300 ms; Clu celebrates 900 ms once (File 03). No confetti.
- "Open question" link navigates to the Questions page anchor; the target question is highlighted on arrival (2 s indigo left bar).
- Copy / PDF: per File 04; toasts bottom-right desktop, top-centre mobile.
- First load: optional 150 ms content fade; no stagger.
- Reduced motion: instant ticks, bar and cards; no Clu celebration (static happy icon); toast still shown.

### 3.8 Responsive behaviour

| Element | Desktop ≥1200 | Tablet 768–1199 | Mobile <768 |
|---|---|---|---|
| Width | Max 1000 px | Full content | Full width |
| Header | Title, chips, Copy, Back to Brief | Same, wraps | Title; chips wrap; Copy row |
| Progress | Full card | Full card | Full card; label 16 px, helper wraps |
| Work row | 5 columns: check, task+desc, source, priority, status | Source chip moves beside description; priority/status right | Card row: checkbox + title top; description below; chips row under; 16 px padding |
| Pending row | 5 columns with lock | Lock + title + desc, chips right | Stacked; chips row; Open question link full-width-ish 44 px |
| Next step | Card at the end | Card at the end | Sticky bottom primary full width; safe-area padding; main bottom padding 96 px |
| Copy Brief | Header secondary | Header secondary | Row above the sticky bar (secondary, 44 px) |

### 3.9 Accessibility

- Work rows: checkbox has an accessible name from the task title (`aria-labelledby`); status is also text, so screen readers hear it in the row. Pending rows have no checkbox at all (not a disabled checkbox) — this matches "not a task".
- Progress bar: `role="progressbar"`, `aria-valuemin="0"`, `aria-valuemax="9"`, `aria-valuenow="4"`, `aria-valuetext="4 of 9 work items done, 44 percent"`. The text label is always visible.
- Toggle results announced via `role="status"` polite live region; failures via `role="alert"` toast and the checkbox reverts.
- Priority chips include words; source chips include words; statuses are icon + word. "—" has an accessible label "No priority yet".
- "Open question" links have accessible names with the topic; 44 px tap target.
- Success card has `role="status"`; heading is an `<h2>`.
- Sticky bottom bar does not hide the last row (main bottom padding); `scroll-padding-bottom`.
- PDF/copy actions have clear labels and status announcements; errors are plain text with a next step.
- Reduced motion: instant state changes; no celebration.

Next: **File 08 — Wireframes: My Projects, Project Details, Help Centre, Profile & Settings and Error Pages**.
