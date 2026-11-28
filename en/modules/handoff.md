# Session handoff

A new session starts without remembering anything. So that work can continue without the user having to explain everything again, the AI prepares a short summary before the session ends. The user pastes that summary at the start of the next session.

## When to offer it
The AI offers the summary when the user says they are about to `clear` or open a new chat, when the conversation gets long enough that the AI starts to lose the thread, and whenever the user asks. The user decides whether the summary is generated.

## What goes in
The summary fits in about fifteen lines and covers the project goal, where we are, what was already decided and why, what is pending, the next step and the files that matter for it. It also includes what should not be repeated, such as approaches that failed or were rejected.

## What stays out
Whole pieces of code, the conversation history, attempts that led nowhere and any secret such as a password, key or token. If the code is in the repository, the summary only points to the file.

## Template
```
Project: t-shirt store in Next.js
We are at: product page done, cart missing.
Decided: payments with Stripe (less code than the alternative); petrol blue design anchor.
Pending: cart, checkout, confirmation email.
Next step: create the cart component in src/components/Cart.tsx.
Do not repeat: the attempt to use global context for the cart, which caused too many re-renders.
```

## In the next session
The user pastes the summary with an order like "Read this summary once and continue from the next step". The AI confirms in one sentence what it understood and gets started. If the summary comes together with `CORE.md`, the AI reads both once and does not go back to them.
