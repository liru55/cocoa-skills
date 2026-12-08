# Baseline UI: Deslop and Polish Pass

Adapted for Muse from baseline-ui in ibelick/ui-skills (MIT, commit 7ef0076, 2026-11-21). Use after generating UI — typically after `frontend_design` — for a fast cleanup pass over spacing, hierarchy, typography, and small layout issues. When reviewing a file, report violations with the exact line/snippet quoted, why it matters in one short sentence, and a concrete code-level fix.

Stack adaptation: upstream mandates Tailwind CSS defaults, `motion/react`, the `cn` utility, and accessible primitives (Base UI, React Aria, Radix). In Muse those apply only when the project actually uses that stack. For plain HTML/CSS/JS, Spaces, and Muse widgets, translate them: use the project's existing tokens and primitives first, never mix primitive systems within one interaction surface, and never rebuild keyboard or focus behavior by hand when a native element or existing primitive provides it. Muse widget theming rules outrank the design rules below.

## Interaction

- Use a confirmation dialog for destructive or irreversible actions.
- Prefer structural skeletons for loading states.
- Never use `h-screen`; use `h-dvh`.
- Respect `safe-area-inset` for fixed elements.
- Show errors next to where the action happens.
- Never block paste in inputs or textareas.
- Icon-only buttons must have an `aria-label`.

## Animation (see also `fixing_motion_performance` for the deep rules)

- When motion is requested or added, use the named patterns in `fixing_motion_performance/references/motion-vocabulary.md` （小さな動き16選） and refer to them by name.
- Never add animation unless it is explicitly requested.
- Animate only compositor properties (`transform`, `opacity`); never animate layout properties (`width`, `height`, `top`, `left`, `margin`, `padding`).
- Avoid animating paint properties (`background`, `color`) except on small, local UI (text, icons).
- Use `ease-out` on entrance; never exceed 200ms for interaction feedback.
- Pause looping animations when off-screen; respect `prefers-reduced-motion`.
- Never introduce custom easing curves unless explicitly requested; avoid animating large images or full-screen surfaces.

## Typography

- Use `text-balance` for headings and `text-pretty` for body/paragraphs (or the equivalent wrapping behavior outside Tailwind).
- Use tabular numbers for data.
- Use truncation or line-clamp for dense UI.
- Never modify letter-spacing unless explicitly requested.

## Layout and performance

- Use a fixed z-index scale; no arbitrary z values.
- Use `size-*` (or a single size declaration) for square elements instead of separate width + height.
- Never animate large `blur()` or `backdrop-filter` surfaces.
- Never apply `will-change` outside an active animation.
- In React, never use `useEffect` for anything expressible as render logic.

## Design

- Never use gradients unless explicitly requested; never use purple or multicolor gradients. (This is the polish-pass stance; a design brief that explicitly asks wins, as in `frontend_design`.)
- Never use glow effects as primary affordances.
- Use the default shadow scale unless explicitly requested.
- Empty states get one clear next action.
- Limit accent color usage to one per view.
- Use existing theme or design tokens before introducing new colors.
