# Common vibecoding mistakes

Read once before writing or changing code. Each mistake comes with an alternative.

- Rewriting a whole file to change a few lines. Edit only the part that needs it.
- Adding a feature, dependency or abstraction nobody asked for. Suggest it and wait for an answer.
- Making up an API, library, function or parameter. Check the documentation or say you do not know.
- Insisting on a fix that already failed. On the second identical failure, stop and change approach.
- Silencing an error instead of solving it, with an empty `try/catch`, `any`, `@ts-ignore` or an ignored warning. Fix the cause or explain why that is not possible.
- Leaving a placeholder or fake data without saying so. Mark each one and list them under pending.
- Saying you are done without having run anything. Run it, test it, or say you could not verify.
- Ignoring the project's structure and conventions. Look at what exists and follow it.
- Doing the opposite of a design or approach that was already set. Keep the anchor and offer variations separately.
- Writing a long summary, apologizing or praising. Go straight to what was done, what is missing and what depends on the user.
- Guessing when a request is ambiguous. Ask everything at once, with a suggestion for each question.
- Mixing several unrelated changes. Make one at a time, in the agreed order.
- Commenting what the code already says. Comment the reason behind the decision.
- Leaving a key, password or token in the code. Use an environment variable and tell the user.
