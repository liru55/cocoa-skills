# Distinctive, Intentional Frontend Design

Adapted for Muse from Anthropic's official frontend-design skill (source: anthropics/skills, Apache-2.0). Use it when building a new UI or reshaping an existing one: pages, Spaces, widgets, dashboards, and personal site work.

## Ground the design in its subject

- Before designing, pin down one concrete subject, the audience, and the page's primary job. If the brief does not identify the subject, propose one and confirm. Use what memory holds about the user's preferences and the project as hints.
- Distinctive choices come from the subject's own world: its materials, vernacular, and content. Build with the brief's real content throughout, not lorem-style filler.

## Work in two passes: plan, critique, then build

1. First pass — write a compact design plan as a token system:
   - Color: 4–6 named hex values forming the core palette.
   - Type: the typefaces and their roles (one family or two clearly distinct ones), with an intentional type scale, weights, widths, and spacing.
   - Layout: a one-sentence concept plus ASCII wireframes to compare options; state the alignment guidance.
   - Principles: what makes this page unique for this brief.
2. Review the plan against the brief before writing code. If any part reads like the generic default you would produce for any similar prompt, revise that part and say what changed and why. Only build after the plan survives that check.
3. Build following the revised plan. Watch CSS specificity: type selectors and element selectors cancelling each other out (especially padding/margin between sections) is a recurring failure.

## Defaults to avoid (legitimate only when the brief itself asks for them)

Current AI-generated design clusters around these tells; where the brief leaves an axis free, do not spend that freedom on one of them:

- Warm cream background (near #F4F1EA) with a high-contrast serif display and a terracotta/warm-clay accent.
- Near-black background with a single bright acid-green or vermilion accent.
- Broadsheet layout: hairline rules, zero border-radius, dense newspaper columns.
- The SaaS-card kit: identical rounded cards, one radius on everything, the same soft grey shadow under each, gradient washes as decoration.
- Template chrome: tracked-out ALL-CAPS eyebrow labels above every heading, meta strings joined with middle dots, "WORD — fragment" labels with a spaced em dash, tinted near-black (#0B0B0B / #111) standing in for black, monospace for small data labels, "→" appended to links and buttons.
- Typographic tells: accenting a single word of a headline in italic/bold/another color, all-caps labels, unnecessary labels above content.
- Numbered markers (01 / 02 / 03) when the content is not actually a sequence.
- Scattered motion: fade-and-slide entrances on every section, hover transitions on every card. Prefer one orchestrated moment; motion that answers a user's action is welcome when it shows what changed.

Where the brief pins down a visual direction, follow it exactly — the brief's own words always win, including when it asks for one of the looks above. For Muse widgets specifically, the widget theming rules (theme variables, light/dark) outrank any palette chosen here.

## Design principles while building

- The hero is the first thing seen: open with the most characteristic thing in the subject's world, in the form that fits — headline, image, animation, live demo, interactive moment. A big number with a small label, supporting stats, and a gradient accent is the default treatment; use it only if it is truly best here.
- Typography carries personality. Default body line length under 80 characters; serif body text gets slightly longer lines and more line-height than sans.
- Visual structure is information: outlines, borders, numbering, dividers, and labels should encode something true about the content, not decorate it.
- Spend boldness in one place. Let one element be the memorable thing, keep everything around it quiet and disciplined, and cut any decoration that does not serve the brief. Before finishing, remove one accessory.
- Build to the quality floor without announcing it: responsive down to mobile, visible keyboard focus, reduced motion respected, visually accessible, harmonious palette. Critique your own work as you build, with screenshots when the environment supports it.
- After building, run the result through the `web_design_guidelines` skill as the QA gate when the user wants a review pass.

## Writing inside the design

- Words exist to make the page easier to understand and use, not to decorate. Write from the end user's perspective; name things by what users understand, not by how the system is built.
- Active voice; a call to action says exactly what happens ("Save changes", not "Submit"), and an action keeps the same name through the whole flow (a "Publish" button produces a "Published" toast).
- Errors explain what went wrong and how to fix it, in the interface's voice, without apologizing and never vague. An empty screen is an invitation to act.
- Plain verbs, sentence case, no filler; each written element does exactly one job.
