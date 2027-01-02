---
name: apple-design
description: "Run a native iOS, watchOS, or macOS (Liquid Glass / Apple HIG) visual design and review cycle on any screen, flow, or component: inspect code and screenshots, consult Opus and Astra in parallel, show visual either-or choices, implement, and verify."
---

# Apple Design

Bring a screen, flow, or app up to genuine native iOS, watchOS, or macOS craft (Liquid Glass / Apple HIG) — **default in a good way**: crisp, calm, native, never flat and never overdone.

You stay the **driver** throughout. Bring in Opus and Astra in parallel for visual design ideas and critiques, synthesize their takes with your own eye, and verify every change visually on a real simulator or app build.

## Core taste

- **Let the system supply Liquid Glass.** Put glass in navigation chrome, toolbars, Back/Close buttons, menus, popovers, sidebars, and scroll edge effects (`.scrollEdgeEffectStyle(.soft, for: .top)` where content scrolls under a bar). Keep content surfaces solid, legible, and calm — never stack glass on form rows, cards, or decorative chrome.
- **Match the container to the job.**
  - *Push* destinations you browse or change live (instant-save settings, detail views, lists): on iOS this unlocks true-black dark mode, a floating glass Back button, edge-swipe return, and a collapsing `.large` title when appropriate.
  - *Sheets and popovers* for self-contained Save/Cancel tasks, interruptions over full-bleed canvases (web views, cameras, media), or cross-cutting shortcuts in multi-column split views. Always give sheets clear dismissal chrome (native glass Close `xmark` when there's no Cancel/Done pair) rather than leaving a bare inline title and grabber.
  - *macOS:* respect native window chrome, `Settings` scenes, unified toolbars, inspector/sidebar splits, keyboard shortcuts, and pointer hover/click ergonomics rather than porting iOS sheets to the Mac.
- **Stock components before custom UI.** Prefer standard grouped `Form`/`List` rows, aligned monochrome SF Symbols, crisp section headers and quiet footers, `ContentUnavailableView` for empty/no-match states, and semantic tints (keep brand accents for signature actions and red strictly for destructive confirmation/deletion). Avoid colored Settings-app icon squares, custom card chrome, or explanatory narration when labels already speak for themselves.
- **Respect the repo's rules and targets.** Read `DESIGN.md`, `NOTES.md`, and `AGENTS.md` first. Gate newer OS APIs with `#available` when the deployment target is older, and never weaken accessibility, Dynamic Type, light/dark contrast, or keyboard/VoiceOver navigation.

## The review cycle

1. **Ground in reality.**
   Read the target view(s), every caller/entry point, navigation containers, and repo design docs. When safe (never launching builds that touch live user iCloud/production data), capture current **before** screenshots in light and dark mode (using `ios-simulators` / T3 device tools on iOS).

2. **Parallel design consultation (Opus + Astra).**
   Read the `teammates` skill, then launch read-only design consultations in parallel with **Opus** and **Astra** (if you are one of them, do your own pass and consult the other teammate). Give each the full context — user goal, file paths, before-screenshot paths, platform/deployment target, and navigation constraints — and tell them **not to edit files** and **not to force a single template** if this app's architecture wants something else. Ask each for:
   - What specifically feels flat, cluttered, or un-native right now.
   - Container/presentation verdict tailored to every entry point (phone, iPad split, macOS window, shortcuts).
   - Concrete native proposal (chrome, title display, scroll edge, section structure, icon alignment, typography, empty/error states, sub-screens).
   - Lifecycle, state, and edge-case gotchas (lock-on-disappear, overlays/primers, scroll restoration, Dynamic Type, resizing).

3. **Synthesize and show visual either-or choices.**
   Combine Opus's, Astra's, and your own judgment. Roll unanimous improvements straight into the recommended plan. Whenever genuine visual or UX forks remain, **show them visually side by side** (an interactive light/dark mockup via `html_preview` → `html_render`, or real screenshots) rather than debating abstractly. State your pick clearly and get sign-off before editing.

4. **Implement and visually verify.**
   - Apply the agreed design cleanly, deleting obsolete custom wrappers and dead views.
   - Verify live on the simulator or Mac build across **light mode, dark mode, accessibility text sizes (or narrow/wide window sizes on macOS), empty + populated states, alerts/overlays, and gestures/shortcuts**.
   - Run the repo's lint, formatting, and test checks.
   - For larger or subtle visual changes, capture after-screenshots and optionally send them (with the diff) back to Opus and Astra for a quick visual polish check.
   - Share before/after screenshots with your summary, reporting automated checks, simulator/local checks, and real-hardware checks separately.
