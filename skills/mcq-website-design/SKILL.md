---
name: mcq-website-design
description: >-
  Design and build high-craft MCQ question banks, focus practice modules,
  CBT exam simulators, and split-pane review interfaces with mobile-safe
  fixed viewports, light/dark theming, and uncluttered controls. Use when
  creating or redesigning an MCQ, quiz, or test-prep web application.
---

# MCQ Website Design & Engineering Runbook

Use this workflow when building or redesigning an MCQ / exam-prep web application.

## 1. Core Architecture (3 Distinct Surfaces)
1. **QBank Shell**: Persistent sidebar (desktop) + mobile header for Dashboard, Subject Timeline, Bookmarks, Custom Module Builder, History & Review Tracker, and Test Series. Avoid unsolicited floating "Tips" popups that obstruct navigation.
2. **Focus Practice Mode**: Distraction-free single-question canvas with immediate answer feedback, explanation box, bookmark toggle, top single-row dot strip, and fixed bottom `Previous` / `Next` controls.
3. **CBT Exam Simulator + Post-Exam Flow**:
   - **Simulator**: Timed split-pane view (Question Pane + Question Palette), **Questions** list modal, **Instructions** modal, and **Submit** confirmation.
   - **Results Summary**: Segmented Correct/Incorrect/Skipped bar, Confident vs. Guessed accuracy analytics, and direct link to Review.
   - **Split-Pane Review**: Question + explanation pane on the left, Question Navigator sidebar on the right (`Show answers` toggle + status filter).

## 2. Mobile-Safe Split-Pane & Fixed Control Invariants
- **Pin Full-Screen Views to Viewport**: Use `position: fixed; inset: 0; width: 100%; height: 100vh; height: 100dvh; overflow: hidden; overscroll-behavior: none;` on exam and review roots. Never rely on unpinned `100vh` (mobile bottom browser bars hide bottom buttons and outer scroll pushes the top bar off-screen).
- **Separate Scrollable Panes**: Give both the Question Pane and Navigator/Palette Pane `height: 100%; min-height: 0; overflow: hidden;` with `flex: 1; min-height: 0; overflow-y: auto; -webkit-overflow-scrolling: touch; overscroll-behavior-y: contain;` on their inner scroll containers.
- **Reset Scroll on Question Change**: Maintain a `ref` on the question body container and set `scrollTop = 0` whenever `currentIndex` changes.
- **Fixed Bottom Bars**: Keep `Previous` / `Next` and CBT action bars (`flex-shrink: 0`) pinned with `padding-bottom: calc(10px + env(safe-area-inset-bottom))`.
- **Mobile Slide-Over Palette Drawer**: On narrow screens (`<= 900px` / `<= 960px`), render the Question Palette / Navigator as a fixed right drawer with `top: 0; right: 0; bottom: 0; height: auto; max-height: 100dvh;` (never `top: 46px; height: 100%;`, which pushes the `Submit` button off-screen) and include a drawer close (`✕`) button.

## 3. Uncluttered Headers, Labels & Dot Strips
- **Single-Row Question Dot Strip**: Style dot progress strips with `display: flex; flex-wrap: nowrap; overflow-x: auto; scrollbar-width: none;` and `flex-shrink: 0` on dots so 50–100+ questions never wrap into multiple rows.
- **Compact Top Bar Controls**:
  - Practice Mode: Show only the topic/module name (truncated cleanly), icon-only theme toggle, `Finish`, and `✕` exit.
  - CBT Simulator: Show concise mobile title (`CBT • <CODE>`), 3-bar icon for mobile palette, icon-only theme toggle, `📄 Questions`, and a circled `i` icon for Instructions.
- **Concise Bottom CBT Actions** (with auto-saved selection): `Mark 🚩& Next`, `Clear`, and `Next` (`Done` on final question). Keep the Instructions modal text synchronized with these exact labels.

## 4. CBT Palette Status Semantics
Represent question states consistently in both the palette grid and legend:
- **Answered**: Green fill
- **Not Answered**: Red fill
- **Not Visited**: Neutral muted fill
- **Marked for Review**: Violet pill + corner `🚩` badge
- **Answered & Marked for Review**: Diagonal green-violet stripes (`repeating-linear-gradient(135deg, #16a34a 0 8px, #7c3aed 8px 16px)`) + corner `🚩` badge

## 5. Light & Dark Mode + Data Integrity
- **Semantic CSS Tokens**: Define complete `[data-theme="dark"]` and `[data-theme="light"]` variable sets covering QBank, Focus Practice, CBT, Results, Review, and Auth surfaces. Inject a tiny pre-paint `<script>` in `<head>` reading `localStorage` so there is no theme flash.
- **Progress & Deduplication**: Deduplicate imported MCQ banks before publishing, and hydrate solved counts + attempt history from both persistent backend storage and local fallback so prior attempts are always reviewable.
- **Verification**: Run a production build (`npm run build`) and verify mobile viewport behavior (`<= 900px`) with long questions and 50+ question palettes before shipping.
