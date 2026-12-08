# Fix Accessibility Issues

Adapted for Muse from fixing-accessibility in ibelick/ui-skills (MIT, commit 7ef0076, 2026-11-21). Use when adding or changing interactive controls, forms, dialogs, or when reviewing WCAG compliance. This skill fixes; the `web_design_guidelines` skill reviews and reports. When reviewing a file, report violations with the exact line or snippet quoted, why it matters in one short sentence, and a concrete fix. Do not rewrite large parts of the UI: prefer minimal, targeted fixes.

## When to apply

- Adding or changing buttons, links, inputs, menus, dialogs, tabs, dropdowns
- Building forms, validation, error states, helper text
- Implementing keyboard shortcuts or custom interactions
- Working on focus states, focus trapping, or modal behavior
- Rendering icon-only controls
- Adding hover-only interactions or hidden content

## Rules by priority

1. Accessible names (critical): every interactive control has an accessible name; icon-only buttons have `aria-label`/`aria-labelledby`; every input, select, and textarea is labelled; links have meaningful text (no "click here"); decorative icons are `aria-hidden`.
2. Keyboard access (critical): do not use div/span as buttons without full keyboard support; all interactive elements reachable by Tab; focus visible for keyboard users; never `tabindex` greater than 0; Escape closes dialogs or overlays when applicable.
3. Focus and dialogs (critical): modals trap focus while open; restore focus to the trigger on close; set initial focus inside dialogs; opening a dialog should not scroll the page unexpectedly.
4. Semantics (high): prefer native elements (`button`, `a`, `input`) over role-based hacks; if a role is used, its required ARIA attributes must be present; lists use `ul`/`ol` with `li`; do not skip heading levels; tables use `th` for headers when applicable.
5. Forms and errors (high): errors linked to fields with `aria-describedby`; required fields announced; invalid fields set `aria-invalid`; helper text associated with inputs; disabled submit actions explain why.
6. Announcements (medium-high): critical form errors use `aria-live`; loading states use `aria-busy` or status text; toasts must not be the only way to convey critical information; expandable controls use `aria-expanded` and `aria-controls`.
7. Contrast and states (medium): sufficient contrast for text and icons; hover-only interactions have keyboard equivalents; disabled states do not rely on color alone; do not remove focus outlines without a visible replacement.
8. Media and motion (low-medium): images have correct alt text (meaningful or empty); videos with speech provide captions when relevant; respect `prefers-reduced-motion` for non-essential motion; avoid autoplaying media with sound.
9. Tool boundaries (critical): prefer minimal changes and do not refactor unrelated code; do not add ARIA when native semantics already solve the problem; do not migrate UI libraries unless requested.

## Common fixes

- Icon-only button: `<button><svg>…</svg></button>` → `<button aria-label="Close"><svg aria-hidden="true">…</svg></button>`
- Div as button: `<div onclick="save()">Save</div>` → `<button onclick="save()">Save</button>`
- Form error: `<input id="email"> <span>Invalid email</span>` → `<input id="email" aria-describedby="email-err" aria-invalid="true"> <span id="email-err">Invalid email</span>`

## Review guidance

- Fix critical issues first (names, keyboard, focus, tool boundaries).
- Prefer native HTML before adding ARIA.
- For complex widgets (menu, dialog, combobox), prefer established accessible primitives over custom behavior.
