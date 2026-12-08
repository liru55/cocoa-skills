# Credits and Licensing

This repository is a collection of agent skills. It is **not** covered by a
single license: third-party skills remain under their original licenses, and
each such skill folder carries the corresponding `LICENSE` file. The skills
listed under "Original skills" below are the repository author's own work
and are licensed under the repository's own license at the repository root
(see "Original skills").

## Third-party skills

| Skill | Author | Source | License |
|---|---|---|---|
| `baseline_ui` | Julien Thibeaut (ibelick) | https://github.com/ibelick/ui-skills | MIT |
| `fixing_accessibility` | Julien Thibeaut (ibelick) | https://github.com/ibelick/ui-skills | MIT |
| `fixing_motion_performance` | Julien Thibeaut (ibelick) | https://github.com/ibelick/ui-skills | MIT |
| `emil_kowalski` | Emil Kowalski | https://github.com/emilkowalski/skills | MIT |
| `frontend_design` | Anthropic | https://github.com/anthropics/skills | Apache-2.0 |
| `grill-me` | Matt Pocock | https://github.com/mattpocock/skills | MIT |
| `grilling` | Matt Pocock | https://github.com/mattpocock/skills | MIT |
| `impeccable` | Paul Bakaus (pbakaus) | https://github.com/pbakaus/impeccable | Apache-2.0 |
| `taste_skill` | Leonxlnx | https://github.com/Leonxlnx/taste-skill | MIT |
| `ui_ux_pro_max` | Next Level Builder | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill | MIT |
| `unslop` | Damir Sokolovsky | https://heydamir.design/unslop | CC BY 4.0 |
| `web_design_guidelines` | Vercel | https://github.com/vercel-labs/agent-skills | MIT |
| `yomiyasu` | nanaism | (no canonical source URL recorded in the skill) | MIT |

Notes:

- The third-party skills above were adapted for the Muse runtime; the
  adaptation notes and pinned upstream commits are recorded at the top of
  each `SKILL.md`. The original copyright notices and license texts are
  preserved in each folder's `LICENSE` file.
- `impeccable` additionally ships a `NOTICE.md` covering third-party
  material it itself incorporates (platform design references, fonts).
- `yomiyasu` bundles Unicode data under its own terms; see
  `yomiyasu/UNICODE-LICENSE.txt`.
- `web_design_guidelines`: the upstream repository declares MIT in the
  License section of its README and ships no standalone `LICENSE` file.
  The `LICENSE` file in this folder reproduces the MIT text for
  convenience; the attribution in `SKILL.md` and this file records the
  source.
- `unslop` is licensed CC BY 4.0 rather than a software license; the
  author's credit is preserved in `unslop/SKILL.md` and `unslop/LICENSE`.

## Removed pending license verification

The following skills were previously included here and have been removed
until their licensing can be verified against the original source:

- `lemmaly`, `invariant_guard`, `complexity_cuts` — attributed to
  morsechimwai (source repo: `morsechimwai/lemmaly`) and declared
  Apache-2.0 by the Agentic Awesome Skills catalog
  (https://github.com/sickn33/agentic-awesome-skills), which was the
  import channel. As of 2026-12-09 the original repository is no longer
  publicly accessible (HTTP 404), so the license could not be verified
  against the rights holder's own text. They are kept in the author's
  private collection only.

## Original skills

The remaining skills in this repository are original works of the
repository author, written for this environment:

`browser_account_access`, `delegated_work_verification`, `ff14_term_check`,
`game_plugin_csv_localization`, `grok_x_search`,
`grounded_doc_bot_preflight`, `japan_rail_reference_check`, `makefun_entry`,
`makefun_submission_reporting`, `nocturne_end_state_verification`,
`paid_service_preflight_check`, `x_post_fetch`.

The original skills listed above are licensed under the repository's own
license, provided at the repository root: an MIT-based license with an
additional non-endorsement clause. The Japanese text (`LICENSE.ja.md`) is
the authoritative version. The English (`LICENSE.en.md`), Russian
(`LICENSE.ru.md`), Korean (`LICENSE.ko.md`), German (`LICENSE.de.md`) and
Chinese (`LICENSE.zh.md`) texts are reference translations; in case of any
discrepancy, the Japanese version prevails.
