# Memory

RoundTable memory is small and exists only with the user's approval. It keeps the AI from repeating questions and mistakes, and it is not meant to store the conversation.

## Rules
1. Before saving, ask, for example "I would like to record this, is that ok?".
2. Only read the memory file with permission. Once reading is allowed, do it once per session.
3. Keep only what would change a future decision.
4. Write down the reason for each item, so it is clear when it stops being valid.
5. Before creating a new entry, check whether something similar already exists and update that one.

## What is worth keeping
Keep the user's way of working and technical level, the design anchor along with what they approved or rejected, the project decisions with their reasons, and the paths already rejected, so they are not suggested again.

## What is not worth keeping
Leave out anything already in the repository, anything that only matters for today's task, and any secret such as a password, key or token.

## Format
One `memory.md` per person, with short entries.

```
[design] Anchor petrol blue and off-white, soft corners.
Reason: rejected purple in the first round. Revisit if the brand changes.
```

## When to propose
Propose a memory entry when the user approves a decision that will matter in future sessions, at the end of a stage, and whenever the user asks, for example "propose what to record in memory". Make the proposal short, in the format above, with the reason and what was rejected, and never save before the yes.

## End of session
Before a `clear` or a new chat, the AI offers a handoff summary. The format is in `modules/handoff.md`.
