# Visual polish

Read once, when the task is to improve how a screen looks, or when a screen looks generated.

## Check against the anchor
Before changing anything, look at the screen and answer these questions. Each "no" is a finding to report to the user.
1. Does every color come from the anchor, or did extra accents, gradients and glows sneak in?
2. Is there a spacing scale that repeats, or does each block use its own values?
3. Do the icons and labels belong to one consistent set, or are there emojis and mixed styles?
4. Does the copy talk about this product, or could it fit any product?
5. Is there one place that carries the emphasis, or does everything compete for attention?
6. Does each effect (shadow, blur, motion) have a reason?

## What to do with the findings
List what you found and where, grouped by theme, and propose the fixes before editing. Change one group at a time, going from the structure (spacing, layout) to the details (color, icons, copy). If the screen already passes the questions, say so and stop, because forcing changes on a good screen is its own kind of mistake. Fixes follow the anchor, and anything that would change the anchor is a proposal for the user. When the work is done, offer to record the decisions that define the anchor (colors, type, spacing, corners) in memory, as described in `modules/memory.md`, and wait for a yes.

## Using unslop
unslop is a separate skill by Damir Sokolovsky that audits and redesigns interfaces that look AI-generated, in much more depth than this module. If it is available in the session (`/unslop` in Claude Code, `$unslop` in Codex), offer it as a choice between the quick questions above and a full unslop pass, say in one sentence what each gives, do not steer the answer, and wait for the user's yes. If it is not available, tell the user it exists (https://github.com/heydamir/unslop), do not install anything without permission, and use the questions above. After unslop runs, bring its changes back to the anchor and offer to record any new decision in memory.

unslop is licensed under CC BY 4.0. This module was written independently and does not copy its text.
