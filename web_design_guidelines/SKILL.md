# Review UI Code Against the Web Interface Guidelines

Adapted for Muse from Vercel's web-design-guidelines skill (source: vercel-labs/agent-skills, skill version 1.1.0). The rule set is bundled in `references/command.md`, pinned to vercel-labs/web-interface-guidelines commit 434b7f91364665f2f733b310ec54809bf8f37937, SHA-256 `d246b026f4f29b5823a9cc857f9edf3d2507002e055e32040cadeaf3b38e0234` (verified on intake, 2026-11-23). Do not fetch rules from the network; use the bundled snapshot. To update it, download the newer upstream command.md, review the diff, and update the pinned commit and hash above.

## When to use

- When the user asks to review a UI, check accessibility, audit a design, review UX, or check a site or page against best practices.
- As the QA gate after building a page, Space, widget, or site change with the `frontend_design` skill: generate with that skill, verify with this one.

## How to review

1. Read `references/command.md` in this skill folder first, in full, before each review.
2. Read the files the user named. If no files were named, ask which files or pattern to review instead of guessing.
3. Check the files against every rule in the bundled guidelines: accessibility, focus states, forms, animation, typography, images, performance, navigation, dark mode, touch interaction, i18n, and the rest as written there.
4. Output findings in the terse `file:line` format the guidelines specify: concise but comprehensive, high signal-to-noise, sacrifice grammar for brevity.
5. Where `$ARGUMENTS` appears in the bundled file, it means the files or pattern the user asked to review.

## Boundaries

- This skill reviews and reports; it does not silently rewrite the code. Offer fixes after the findings, and apply them only when the user asks.
- Rules written for React/Next.js apply in spirit to plain HTML/CSS/JS and Muse widgets: translate the intent (visible focus, labelled controls, reduced motion) rather than discarding the rule because the syntax differs.
