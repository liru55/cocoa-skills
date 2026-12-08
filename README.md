[English](README.md) | [日本語](README.ja.md) | [Русский](README.ru.md)

# cocoa-skills

A collection of custom skills for the Muse personal AI agent: reusable
playbooks that teach the agent a method once, so it can apply it reliably
every time.

Each skill lives in its own folder with a `SKILL.md` (the playbook) and a
`skill.yaml` (metadata). Some skills bundle reference files, data tables or
helper scripts.

## Usage

Copy the skill folders you want into your Muse custom-skills directory
(`~/workspace/custom-skills/`), keeping each folder's structure as-is. The
agent picks a skill up from its `SKILL.md` description when a task matches,
so no other registration is needed. Skills that bundle helper scripts or
reference data may expect those files to stay inside the skill folder.

## Skills

### Coding discipline

- **lemmaly** — State complexity, data structure and algorithm family before writing code.
- **complexity_cuts** — Lower Big-O on existing code, one verified transformation at a time.
- **invariant_guard** — Write the contract, invariant and termination argument before the loop.
- **delegated_work_verification** — Require written results and filesystem evidence for delegated work.
- **grill-me** / **grilling** — Interview-style grilling sessions that stress-test a plan or design.

### UI and design

- **frontend_design** — Distinctive, intentional frontend design.
- **baseline_ui** — A deslop and polish pass for generated UI.
- **web_design_guidelines** — Review UI code against the Web Interface Guidelines.
- **emil_kowalski** — Design engineering: animation and interaction judgment.
- **fixing_accessibility** — Fix accessibility issues.
- **fixing_motion_performance** — Fix animation performance issues, with a shared named micro-motion vocabulary.
- **impeccable** — Design critique, polish and hardening workflows.
- **taste_skill** — Design taste library: palettes, type, sections, copy and motion references.
- **ui_ux_pro_max** — UI/UX design intelligence database (styles, colors, fonts, UX guidelines, stack guidance).
- **unslop** — Turn AI-looking UI into a designed interface with its own character.

### Writing and research

- **yomiyasu** — Proofread Japanese text while preserving meaning, facts and the writer's voice.
- **grok_x_search** — Search public X posts and reactions through the Grok Build CLI.
- **x_post_fetch** — Read an X post's full text, thread, replies and quotes over plain HTTPS.
- **browser_account_access** — Reach a web account that has no connector by signing in through the browser with the saved or user-confirmed login.
- **paid_service_preflight_check** — Verify price, billing period, lock-in and payment methods at the provider before recommending a paid or free-tier service.

### Domain playbooks

- **ff14_term_check** — Check a local FF14 English–Japanese terminology database before rendering any FF14 term.
- **game_plugin_csv_localization** — Localize a game plugin CSV by learning the blank and terminology rules from reference files.
- **grounded_doc_bot_preflight** — Retrieval, grounding and duplicate-event preflight for document-grounded Q&A bots (Japanese-aware).
- **japan_rail_reference_check** — Use local Wikipedia-based Japan rail references, and count every not-yet-arrived stop.
- **makefun_entry** — Playbook for entering make.fun competitions with a passing transcript bundle.
- **makefun_submission_reporting** — Confirm submissions in the session the checker reads, report status honestly, keep claim codes out of chat.
- **nocturne_end_state_verification** — Define the observable end state before acting, and verify it instead of trusting intermediate signals.

## Notes

- Several skills are adaptations of third-party open-source skills; each
  adapted skill names its source and license at the top of its `SKILL.md`,
  and bundled `LICENSE` files are kept as-is.
- Personal skills (an individual writing voice, private self-check lists)
  are not part of this public set.
- The Tor onion access skill is published separately as
  `liru55/tor-onion-skill`.
