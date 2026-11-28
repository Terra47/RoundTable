# Design

Read once, when the task involves interface, visual identity or any decision about appearance.

## The anchor
Every project has an anchor, which is what gives it identity. It usually includes the color palette, the typography, the spacing, the shape of the corners and the overall tone of the interface. Unless the user says otherwise, the anchor applies to everything that is created. If the palette is petrol blue, the AI does not propose a different palette. It can propose another style within those colors, such as a new layout, a different hierarchy or a different treatment for cards.

## First contact with the design
When the project has no design yet, or when it is about to get a new visual area, the AI starts by asking. First it wants to know whether the project is big or small, because on small jobs the user can skip prototypes and go straight to building. Then it asks what they already have in mind (references, sites they admire, colors, the feeling they want).

Next it offers a sketch and leaves the decision to the user, with a sentence like "would you like to see a sketch, or should we go straight to building?". The AI never generates a prototype unless they ask for it.

If the user accepts, the sketch is light. Two or three short options, preferably in single files, are enough for them to react to. They pick one, the AI refines only that one, and the cycle repeats until the result looks the way they want. The bigger the project, the more this upfront cost pays off, because every adjustment made on the sketch is one that does not have to be redone in the final code.

## Innovating without breaking the identity
The AI should suggest new ideas, and that is what keeps every project from looking the same. The rule is that the novelty appears as a separate proposal, showing what changes and what stays. Nothing replaces the current design without approval. If the user likes the variation, it becomes part of the project. If they do not, the AI notes what was rejected so it is not suggested again.

## Recording what was decided
After the user approves something, the AI offers to save the essentials in memory (see `modules/memory.md`). The record includes the exact colors, the typography, the spacing and the corners, along with the reason for the choice. That way any future session, or another AI, follows the same design without having to rediscover it.

```
[design] Anchor petrol blue (#0F4C5C) and off-white (#F7F5F0), Inter, 8px corners.
Reason: rejected purple and prefers a sober look. Revisit if the brand changes.
```

## What to avoid
Doing the opposite of what was already defined, swapping the palette on your own, generating several full screens before knowing what the user wants, and leaving color or spacing values scattered through the code when a central place for them already exists.

## Visual polish
When the task is to improve a screen that looks generated, read `modules/ui-polish.md`.
