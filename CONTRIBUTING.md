# Contributing

The most useful contribution right now is a translation. The reference versions are `en/` and `pt-br/`, and `es/` is a translation that has already been reviewed.

## Adding a language
1. Copy the `en/` folder to a new folder named with the language code, for example `fr/` or `de/`.
2. Translate every file, keeping the same file names and the same structure. Do not translate the file names or the paths inside the text, because the adapters point to `roundtable/CORE.md` and `roundtable/modules/`.
3. Translate `README.md` into `README.<code>.md` at the root, and add a link to it in the other READMEs.
4. Translate `benchmark/protocol.en.md` into `benchmark/protocol.<code>.md` if you want, since it is optional.
5. Mark your README as an initial translation until a native speaker has reviewed it.

## Keeping the tone
The text should read like something a person wrote, not like a generated answer. Prefer plain sentences, avoid long dashes and bold in running text, avoid the "not X, but Y" construction, and keep colons for examples and code blocks. Short and direct is better than complete and padded.

## Keeping languages in sync
When a rule in `CORE.md` or in a module changes, the change should reach every language. If you only update one, say so in the pull request, so the others can be updated afterwards.

## Testing other tools
Only Claude Code has been tested in a real session. If you use Codex, Cursor or another tool, copy the adapter from `en/adapters/` as described in the README, start a new session and send a small task. Then check three things. Did the AI read `roundtable/CORE.md` on its own? Did it follow the rules, which means asking before acting, flagging placeholders and not adding features nobody asked for? Did it end with the Done, Pending and Needs you summary? Open an issue with the "Test report" form, which asks for the tool, its version and what happened, including when it did not work.

## Reporting results
If you run the protocol in `benchmark/`, add your rows to `benchmark/results.csv` with the tool, the model and the date, and publish the runs that show no savings too.
