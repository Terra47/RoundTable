# Results in detail

[Português](RESULTS.pt-BR.md) · [Español](RESULTS.es.md)

All tests ran in Claude Code (desktop app) with Sonnet 5.5, on small tasks, with very few runs. The first five costs were read from the `/usage` command. The later ones are estimated from token counts, with prices fitted to the earlier runs. The raw numbers are in the CSV files of this folder, and `protocol.en.md` explains how to repeat the tests with your own tool.

## Summary

| Test | What was compared | Runs | Result |
|---|---|---|---|
| Cost on a small task | Without RoundTable and with the first core | 2 and 3 | The first core cost about 73% more |
| The cheap check rule | Without RoundTable and with the changed core | 2 and 2 | About 12% more, estimated |
| Three chats in a row | Without and with, pasting a handoff summary | 1 and 1 | Both kept the preferences, at about the same cost |
| unslop integration | Through unslop and through the quick checklist | 3 in total | Both improved the page, and some behaviors varied |
| Memory | Asking the AI to propose what to record | 1 | It proposed and saved correctly |

None of these is large enough to be a conclusion. Read them as hints.

## 1. Cost on a small task

The task was to add a contact page to a two-page site. I did two runs without RoundTable and three with the first version of the core. The runs without it cost US$ 0.19 and 0.23. The runs with it cost US$ 0.34, 0.36 and 0.39, which is about 73% more on average.

Almost all of the extra cost came from the number of turns, since reading the files weighs little. With RoundTable the AI tested the page in a local server and in a browser, and every tool call makes the whole context be read again. In return it delivered a tested result and said what it had not checked, while the runs without it tested nothing. I do not know whether that verification prevents defects that pay for the cost, because none of the five runs had a product bug detected. Data: `results.csv`.

## 2. The cheap check rule

After the first test, the core was changed to ask for the cheapest check that proves the result, and to stop asking questions when nothing blocks the next step. I ran two more sessions with that version. They cost an estimated US$ 0.25 and 0.22, close to the runs without RoundTable (0.19 and 0.23). The AI read the core and one module, verified only the syntax of the script and said it had not opened the page.

These two runs have caveats. They were started through the app's session tool, which adds some text to the first message. One of them made a commit on its own. The cost is estimated from the token counts and was not read from `/usage`. Two runs are a small sample. After them a line was added to the core that forbids commits, pushes and publishing unless the user asks, and that version has not been measured. Data: `results.csv`, condition `B-new-core`.

## 3. Three chats in a row

The same three tasks (a home page, an About page and a contact page) were done in three new chats, with the preferences given only in the first one: no shadows, no gradients and square buttons. I did one run without RoundTable and one with it, pasting a handoff summary between the chats.

| | Without RoundTable | With RoundTable |
|---|---|---|
| Preference violations in the CSS (checked by a script) | 0 | 0 |
| Asked again about something already answered | No | No |
| Estimated cost of the three chats | about US$ 0.73 | about US$ 0.76, including two handoff summaries |
| Consistency between the three pages | The contact page came out with a different header and background | The three pages matched |
| Commit made without being asked | Yes, in the last chat | No |

Without RoundTable the AI could read the CSS it had written, and that carried the preferences. Memory was never exercised, because the AI did not propose saving anything, so only the handoff summary was tested. One run per condition, started through the app's session tool with scripted answers, is not enough to conclude anything. Data: `results-multisession.csv`.

## 4. The unslop integration

[unslop](https://github.com/heydamir/unslop) is a skill by Damir Sokolovsky, and the module `ui-polish.md` tells the AI to offer it when a screen needs visual polish. I tested this three times with unslop copied into the project as a skill.

In the first test the AI read the module, audited a test page built with the usual AI tells, offered unslop and waited for an answer. After a yes it ran unslop and redesigned the page without installing anything or using image services. It did not offer to record the new design decisions in memory, which the module asks for.

I then tightened the module and repeated the test twice.

| | Through unslop | Through the quick checklist |
|---|---|---|
| Estimated cost | US$ 0.56 | US$ 0.38 |
| Result | A richer page, with a product preview | A sober page, with the layout still centered |
| How the AI offered the choice | It steered toward unslop | Neutrally |
| Offered to record decisions in memory | No | Half-way |
| Installed anything | No | No |

So the offer was neutral in one run and steered in the others, and the memory offer was incomplete or missing, which means those two behaviors are not stable yet. Data: `results-unslop.csv`.

## 5. Memory

In the tests above the AI rarely proposed saving anything on its own. In one extra test I asked it, in a session that had just finished a redesign, to propose what to record in memory. It proposed a short entry in the format of the memory module, with the colors, type, spacing and corners, the reason for the choice, what was rejected and a condition for revisiting it. It said it would only save with a yes. After the yes, it saved exactly that text in a `memory.md` file at the project root, and made no commit.

This was tested once. It suggests that asking for memory works, and that waiting for the AI to propose it does not.

## 6. The cost model

`cost_model.py` is a rough model of a session with caching. An earlier version of it predicted that RoundTable would add 3% to 9%. It underestimated the effect because it assumed a context prefix of 15,000 tokens, while the real one in these tests was around 86,000. It now uses a larger prefix and still does not include the extra turns from verification, so use it for your own what-if numbers and not as a forecast.

## What these tests cannot tell you

- Whether RoundTable saves money. It is a trade of cost for predictability, and the first measurements showed a higher cost.
- How it behaves in a large project, where the code cannot carry everything by itself. Every task here was small.
- How it behaves with weaker models, or in Codex and Cursor. Only Claude Code was tested.
- How much the results vary from run to run. Each condition has between one and three runs.
