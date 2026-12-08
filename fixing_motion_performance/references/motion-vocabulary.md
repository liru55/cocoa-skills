# Motion vocabulary — 小さな動きの名前16選

Shared vocabulary between the user and the assistant for UI micro-motion. Origin: @UT_Codex post 「アプリの小さな動き 16選」 (2026-11-29); adopted 2026-11-30.

How to use:
- When the user names one of these (e.g. 「シェイク入れて」), implement that pattern without needing a longer explanation.
- When the assistant adds or suggests motion, prefer these named patterns and say which one was used, by name.
- Implementation always obeys the performance rules in the parent skill and `baseline_ui`: compositor properties only (`transform`, `opacity`), interaction feedback ≤200ms, `ease-out` on entrance, respect `prefers-reduced-motion`, never animate layout properties.
- Applies to web UI, Muse widgets/Spaces, and native/desktop UI (e.g. a native desktop player) with the platform equivalent of each pattern.

## The 16

1. **ボタンプレス** (button press) — The pressed button sinks slightly (scale 0.97–0.98 or translateY 1px) only while pressed. Use for primary action buttons so a tap visibly registers.
2. **トグルスイッチ** (toggle switch) — On/off settings shown as a sliding switch, knob moves with transform. Use instead of checkboxes for binary settings.
3. **いいねアニメ** (like burst) — On like/favorite, small particles burst from the icon. One-shot, small surface only; skip entirely under reduced-motion.
4. **プログレスリング** (progress ring) — Circular progress (SVG stroke or conic indicator) for downloads and determinate waits. Prefer over a bar when space is tight or the target is a round button.
5. **チェックアニメ** (check sequence) — Completed items get a check mark drawn in, one after another in order. Use for task lists and multi-step completion.
6. **スワイプ確定** (swipe to confirm) — Destructive or costly actions confirm by sliding a handle to the end, preventing mis-taps. Use instead of a dialog when the action is frequent but must stay deliberate.
7. **送信アニメ** (send animation) — On send, the button's icon (paper plane) flies off. One-shot feedback that the message left; pair with a state change, not a spinner alone.
8. **スケルトンスクリーン** (skeleton screen) — While loading, show the layout's骨組み (gray blocks in the shape of the content) instead of a blank screen or a lone spinner. The default loading pattern; see also `baseline_ui` ("Prefer structural skeletons").
9. **トースト通知** (toast) — Brief non-modal notification sliding in from the top (or bottom on mobile) for results the user doesn't need to act on, e.g. 「保存しました」. Auto-dismiss; never the only channel for errors that need action.
10. **リップル** (ripple) — A wave spreads from the exact tap point. Confirms where the touch landed; keep it on the tapped element only, small and short.
11. **ローディング完了** (loading-to-done morph) — When loading finishes, the spinner morphs into a check mark in place. Use for inline async actions (save, upload) so completion reads without extra text.
12. **シェイク** (shake) — On input error, the field shakes left-right briefly (translateX keyframes, ~300ms) and the error text sits next to the field. The standard "that's wrong" signal; never shake without also saying why in text.
13. **通知バッジ** (notification badge) — A count/dot badge on an icon (bell, tab) when something new arrives. Clear it when the user has seen the list, not on app start.
14. **プルトゥリフレッシュ** (pull to refresh) — Lists refresh by pulling down. Web: only where the container is a real scroll view and the gesture doesn't fight page scroll; native: standard pattern.
15. **ボトムシート** (bottom sheet) — Choice lists and short forms slide up from the bottom as a sheet instead of a centered modal, mainly on mobile/narrow layouts. Dismiss by drag-down or backdrop tap.
16. **フローティングラベル** (floating label) — When a field gains input, its label floats up and shrinks above the field, so the label never disappears when the placeholder does. Use on forms with several text fields.

## Notes

- Names are the contract: if the user asks for one by name, don't substitute a different pattern silently; if a named pattern conflicts with the performance rules on a given surface, say so and offer the downgrade (per parent skill rule 2, prefer downgrading the technique over removing the motion).
- This list is ours to extend: when a new named motion proves useful in a project, add it here with the same shape (name, what, when).
