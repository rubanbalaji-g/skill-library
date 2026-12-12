---
name: mcq-website-design
description: >-
  Design and build high-craft MCQ question banks, focus practice modules,
  CBT exam simulators, and split-pane review interfaces with mobile-safe
  fixed viewports, light/dark theming, and uncluttered controls. Use when
  creating or redesigning an MCQ, quiz, or test-prep web application.
---

# MCQ Website Design & Engineering Runbook

Use this workflow when building or redesigning an MCQ, quiz, or exam-prep web application.

## 0. Pre-Build Configuration (Ask Before Coding)

Before scaffolding or editing UI code, present the **Default Configuration** below and ask the user whether they want to keep the defaults or customize any **Optional Choices**:

- **Default Configuration**:
  1. **Theme**: Dual-theme switcher (`[data-theme="dark"]` & `[data-theme="light"]`) with flat `1px` border-defined surfaces (`box-shadow: none`, `8px–10px` radius) and geometric sans typography (`Plus Jakarta Sans` / `Inter`, `15px–16px`, `1.6` line-height).
  2. **Access**: Auth-gated entry (Email + Password + OAuth).
  3. **Shell**: Persistent left sidebar (`240px–248px`) + collapsible study/utilities drawer; collapses to mobile header/drawer on narrow screens; hidden in full-screen Practice/CBT modes.
  4. **Dashboard & Discovery**: 4-card KPI strip + Subject Grid + module lists (`All | Completed | Unattempted | Free` filters, `Resume` state, `Timed CBT Setup`).
  5. **Practice Mode**: Single-row non-wrapping dot strip, instant-on-click reveal, vertical option stack, option strike-through (`×`), persistent stem highlighter, collapsible personal note, and corner emoji-collapsed Calculator & Lab Values widget.
  6. **CBT Simulator**: `100dvh` fixed split-pane, 5-state soft-fill Question Palette + star/flag badges, `I am guessing this` checkbox, Lucide-icon `Questions` modal, `Instructions` modal, `Suspend / Pause`, and `Submit Exam?` confirmation.
  7. **Results & Review**: Segmented `Correct | Incorrect | Skipped` bar, `Confident vs. Guessed` cards, `Topic-Wise Performance` table, `Retake Incorrect Qs` CTA, and Split-Pane Review (`Show answers` toggle + truncated stem navigator).
- **Optional Choices to Confirm**:
  - **Color Palette**: Dark-first (`#0b0d13`), Warm Paper Light (`#fcfbf8`), or custom brand colors?
  - **Access Model**: Keep Auth-gated entry, or allow Guest Local Mode with optional `Sign in to Sync`?
  - **Practice Answer Reveal**: Keep instant-on-click, or require an explicit `Submit` button?
  - **Multi-User Telemetry**: Include peer `%` distributions and peer time-spent benchmarks?
  - **Shareable Module Codes**: Include peer-shareable custom module codes?

---

## 1. Visual Identity & Theming Tokens

- **Dual-Theme Switcher**: Define complete `[data-theme="dark"]` and `[data-theme="light"]` semantic CSS variable sets (`--bg-canvas`, `--bg-sidebar`, `--bg-surface`, `--bg-surface-hover`, `--border-subtle`, `--accent`, `--text-primary`, `--text-secondary`, `--emerald`, `--coral`, `--violet`, `--amber`). Inject a tiny pre-paint `<script>` in `<head>` reading `localStorage` so there is zero theme flash.
- **Flat Border-Defined Surfaces**: Use `1px solid var(--border-subtle)`, `8px–10px` border radius, and `box-shadow: none` so cards stay crisp in both Light and Dark modes.
- **Typography**: `Plus Jakarta Sans` or `Inter` (`15px–16px` base, `1.6` line-height for clinical/long vignettes) with one high-contrast primary accent and strict semantic status colors.

---

## 2. Authentication & Global App Shell

- **Authentication**: Centered card supporting Email + Password and one-click OAuth (no mandatory phone OTP or multi-step onboarding walls).
- **Navigation Chrome**: Persistent desktop left sidebar (`240px–248px`) with brand header, account/sync status, track switcher, and primary links (`QBank`, `Bookmarks`, `Custom Module`, `History & Review`, `Test Series`), paired with a collapsible study/utilities drawer.
- **Uncluttered Shell**: Never add floating "Tips" popups, commercial trial/upgrade banners, AI chat panels, or flashcard sidebars to the core QBank shell.
- **Corner Utilities**: Keep a **Calculator & Lab Values** widget collapsed under a compact corner emoji icon across screens so it is always reachable without visual clutter.

---

## 3. QBank Home, Subject Modules & Custom Builder

- **Home Dashboard**: Compact 4-card KPI strip (`Total Bank`, `Attempted`, `Overall Accuracy`, `Saved / Notes`) above a filterable Subject Grid (`Track` filter pills + `History & Review Tracker` link).
- **Subject Detail & Module List**: Header with `‹ Back to QBank` and `Timed CBT Setup` CTA, status filter tabs (`All | Completed | Unattempted | Free`), topic-grouped module cards (25–50 MCQs) with progress `%`, completion date, and `Start Practice` / `Resume` / `Review` states.
- **Custom Module / Test Builder**:
  - Collapsible `Subject → Topic` checkbox tree + `Question Pool` pills (`All | Unattempted | Incorrect | Saved | With Notes`) + `#tag` filter chips.
  - Preset configurator: `Tutor` vs. `Exam` mode, question count presets (`10 | 25 | 50 | 100 | Custom`), timer presets (`1 / 1.5 / 2 min/Q | Untimed`), marking scheme (`+4 / -1` vs. `+1 / 0`), and `Shuffle`.
- **Test Series**: Clean category tabs (`Grand Tests | Mini Tests | Subject Tests`) with year/category-grouped cards (`Custom Setup` + `Start Exam →`), avoiding empty-month timeline placeholders.

---

## 4. Focus Practice Mode (Learning Canvas)

- **Compact Top Bar**: Show only the truncated module/topic name, icon-only theme toggle, `Finish`, and `✕` exit.
- **Single-Row Question Dot Strip**: Style dot progress strips with `display: flex; flex-wrap: nowrap; overflow-x: auto; scrollbar-width: none;` and `flex-shrink: 0` on dots so 50–100+ questions never wrap.
- **Vertical Option Stack**: Always stack options (`A`–`D`/`E`) vertically for uniform readability across desktop and mobile.
- **In-Question Micro-Tools**:
  - **Keyboard Shortcuts**: `A–E` / `1–5` select options (**`B` is reserved for Option B**), `←/→` navigate, `M` marks/bookmarks, `F` flags.
  - **Option Strike-Through (`×`)**: Dedicated cross-out button on each option row to eliminate distractors.
  - **Persistent Stem Highlighter**: Drag-to-highlight text in stems, persisted across sessions.
  - **Collapsible Personal Note**: Compact `My Personal Note` textarea per question.
- **Unified Explanation Card**: Status banner (`✓ Correct` / `✕ Incorrect`), optional peer `%` per option, comparison tables/images, choice-by-choice rationale, `Educational Objective` callout, `MCQ ID`, and `Reference` citation.
- **Fixed Bottom Controls**: Pinned `← Previous` | `X / Y` | `Next →` bar.

---

## 5. CBT Exam Simulator & Mobile-Safe Invariants

- **Pin Full-Screen Views to Viewport**: Use `position: fixed; inset: 0; width: 100%; height: 100vh; height: 100dvh; overflow: hidden; overscroll-behavior: none;` on exam and review roots. Never rely on unpinned `100vh`.
- **Separate Scrollable Panes**: Give both the Question Pane and Navigator/Palette Pane `height: 100%; min-height: 0; overflow: hidden;` with `flex: 1; min-height: 0; overflow-y: auto; -webkit-overflow-scrolling: touch; overscroll-behavior-y: contain;` on their inner scroll containers.
- **Reset Scroll on Question Change**: Maintain a `ref` on the question body container and set `scrollTop = 0` whenever `currentIndex` changes.
- **Fixed Bottom Bars**: Keep CBT action bars (`flex-shrink: 0`) pinned with `padding-bottom: calc(10px + env(safe-area-inset-bottom))`.
- **Mobile Slide-Over Palette Drawer**: On narrow screens (`<= 900px` / `<= 960px`), render the Question Palette / Navigator as a fixed right drawer with `top: 0; right: 0; bottom: 0; height: auto; max-height: 100dvh;` (never `top: 46px; height: 100%;`, which pushes `Submit` off-screen) and include a drawer close (`✕`) button.
- **Compact CBT Top Bar**: Concise title (`CBT • <CODE>`), 3-bar mobile palette toggle, icon-only theme toggle, `Suspend / Pause`, **Lucide icon** `Questions` stem-preview modal trigger (avoid emojis in CBT header), and circled `i` `Instructions` modal.
- **Metacognitive Tracking & Bottom Actions**: Include an `I am guessing this` checkbox below options. Keep bottom actions concise with auto-saved selection: `Mark 🚩& Next`, `Clear`, and `Next` (`Done` on final question), synchronized with the Instructions modal.
- **CBT Palette Semantics (5-State + Soft Pastel & Star/Flag Style)**:
  - **Current**: Distinct primary-accent border/fill highlight
  - **Answered**: Soft green fill
  - **Not Answered** (visited & skipped): Soft red fill
  - **Not Visited**: Neutral muted fill
  - **Marked for Review**: Soft violet fill + corner star/flag badge
  - **Answered & Marked for Review**: Diagonal green-violet stripes + corner star/flag badge

---

## 6. Results Summary, Split-Pane Review & Tracker

- **Results Summary**: Segmented `Correct | Incorrect | Skipped` bar, `Confident vs. Guessed` accuracy cards, optional `Pass Mark` / `Peer Avg` benchmark, `Topic-Wise Performance` table, per-question `Time Spent`, **`Retake Incorrect Qs`** CTA, and `Review` button.
- **Split-Pane Review**: Question + locked options + explanation on the left; Question Navigator sidebar on the right (`Show answers` toggle, `Answer type` filter including `Guessed`, `Subject` filter, and scrollable truncated question stem list with status badges).
- **History, Bookmarks & Data Integrity**: Dedicated `History & Review` (`By Attempt` & `By Topic`), `Subject Mastery` table, `Bookmarks` hub, and `Export Backup (.json)` / `Import Backup` / `Reset Progress`. Deduplicate imported MCQ banks before publishing, hydrate solved counts/history from both backend and local fallback, and verify with `npm run build` plus mobile (`<= 900px`) testing on long questions and 50+ question palettes.
