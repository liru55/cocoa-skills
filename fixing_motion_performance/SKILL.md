# Fix Animation Performance Issues

Adapted for Muse from fixing-motion-performance in ibelick/ui-skills (MIT, commit 7ef0076, 2026-11-21). Use when animations stutter, transitions jank, or when reviewing CSS/JS animation performance: adding or changing animations (CSS, WAAPI, Motion, rAF, GSAP), scroll-linked motion, reveal-on-scroll, animating layout/filters/masks/gradients/CSS variables, or code using will-change, transforms, or measurement. When reviewing a file, report violations with the exact line or snippet quoted, why it matters in one short sentence, and a concrete fix. Do not migrate animation libraries unless explicitly requested; apply the rules within the existing stack, and never partially migrate APIs or mix styles within the same component.

Rendering steps, cheapest last stage wins: composite (`transform`, `opacity`) is cheaper than paint (`color`, borders, gradients, masks, images, filters), which is cheaper than layout (size, position, flow, grid, flex).

## Named motion vocabulary

`references/motion-vocabulary.md` holds the shared set of 16 named micro-motions （スケルトンスクリーン, トースト通知, シェイク, ボトムシート, etc.) that the user and the assistant use to request and describe UI motion by name. When she names one, implement that pattern under the rules below; when adding motion, prefer a named pattern and say which one was used.

## Rules by priority

1. Never patterns (critical): do not interleave layout reads and writes in the same frame; do not animate layout continuously on large or meaningful surfaces; do not drive animation from `scrollTop`, `scrollY`, or scroll events; no `requestAnimationFrame` loops without a stop condition; do not mix multiple animation systems that each measure or mutate layout.
2. Choose the mechanism (critical): default to `transform` and `opacity`; use JS-driven animation only when interaction requires it; paint or layout animation is acceptable only on small, isolated surfaces; one-shot effects are acceptable more often than continuous motion; prefer downgrading the technique over removing the motion entirely.
3. Measurement (high): measure once, then animate via transform/opacity; batch all DOM reads before writes; do not read layout repeatedly during an animation; prefer FLIP-style transitions for layout-like effects.
4. Scroll (high): prefer Scroll/View Timelines for scroll-linked motion when available; use IntersectionObserver for visibility and pausing; do not poll scroll position for animation; pause or stop animations when off-screen; scroll-linked motion must not trigger continuous layout or paint on large surfaces.
5. Paint (medium-high): paint-triggering animation only on small, isolated elements; do not animate paint-heavy properties on large containers; do not animate CSS variables for transform, opacity, or position, and do not animate inherited CSS variables; scope animated CSS variables locally.
6. Layers (medium): compositor motion requires layer promotion — never assume it; use `will-change` temporarily and surgically; avoid many or large promoted layers; validate layer behavior with tooling when performance matters.
7. Blur and filters (medium): keep blur animation small (≤8px), short, and one-time; never animate blur continuously or on large surfaces; prefer opacity and translate before blur.
8. View transitions (low): use only for navigation-level changes; avoid for interaction-heavy UI and when interruption or cancellation is required; treat size changes as potentially layout-triggering.
9. Tool boundaries (critical): do not migrate or rewrite animation libraries unless explicitly requested; apply these rules within the existing animation system.

## Common fixes

- Layout thrashing: `.panel { transition: width 0.3s; }` → `.panel { transition: transform 0.3s; }`
- Scroll-linked JS: `window.addEventListener('scroll', () => el.style.opacity = scrollY / 500)` → CSS `.reveal { animation: fade-in linear; animation-timeline: view(); }`
- Measurement: read `getBoundingClientRect()` once (first), apply the class change, read again (last), invert with a transform, then play the transition in the next frame — FLIP instead of interleaved reads and writes.

## Review guidance

- Enforce critical rules first (never patterns, tool boundaries).
- Choose the least expensive rendering work that matches the intent.
- For any non-default choice, state the constraint that justifies it (surface size, duration, or interaction requirement).
- Prefer actionable notes and concrete alternatives over theory.
