<p align="center">
  <img src="docs/images/banner.en.svg" alt="RoundTable. Work with your AI in an orderly way." width="100%">
</p>

<p align="center">
  <a href="LICENSE"><img alt="License: CC BY-NC 4.0" src="https://img.shields.io/badge/license-CC%20BY--NC%204.0-0F4C5C"></a>
  <a href="https://github.com/Terra47/RoundTable/releases"><img alt="Latest release" src="https://img.shields.io/github/v/release/Terra47/RoundTable?color=0F4C5C"></a>
  <img alt="Languages: English, Portuguese, Spanish" src="https://img.shields.io/badge/languages-EN%20%C2%B7%20PT%20%C2%B7%20ES-0F4C5C">
</p>

<p align="center">
  English · <a href="README.pt-BR.md">Português</a> · <a href="README.es.md">Español</a>
</p>

# RoundTable

RoundTable is a small set of markdown files that teaches an AI coding assistant to work in an orderly way. You copy it into your project, and from then on the assistant reads a short rulebook once per session, asks before it acts, does one step at a time, checks its own work cheaply and tells you what is still pending.

It is made for two kinds of people: experienced developers who want a predictable assistant, and junior developers who want to learn good habits while they work with AI. The files are plain text, so you can read every rule the AI follows and change any of them.

Claude Code is the tool tested in real sessions. Adapters for Codex and Cursor are included but untested, and any chat tool works if you paste one file.

**On this page:** [Why it exists](#why-it-exists) · [How it works](#how-it-works) · [Quick start](#quick-start) · [Install by hand](#install-by-hand) · [A first session](#a-first-session) · [What is inside](#what-is-inside) · [Learn the ideas](#learn-the-ideas) · [unslop](#using-it-with-unslop) · [Results](#results-so-far) · [FAQ](#faq) · [Contributing](#contributing) · [License](#credits-and-license)

## Why it exists

Left alone, an AI assistant often guesses when it should ask, adds things nobody requested, repeats the same failed fix, says it is done without checking, and loses the thread between sessions. RoundTable writes the opposite behavior down in plain language, with every order saying what to do, where and how far.

A second reason is cost. The AI reads the whole conversation again on every turn, so the part that was already read is billed again each time. In long sessions that adds up quietly, like the installments of a loan. Orderly work, with fewer detours and less rereading, is the part of the cost RoundTable tries to control. It is a trade of some cost for predictability, with no promise of savings, and the [results](#results-so-far) section shows what was actually measured.

## How it works

<p align="center">
  <img src="docs/images/flow.en.svg" alt="A session in six steps: read once, ask first, plan, one step at a time, verify cheaply, report with Done, Pending and Needs you. Between sessions, a handoff summary and memory saved only after your yes." width="100%">
</p>

1. **Read once.** The assistant reads `CORE.md`, about 40 lines, one time per session. It does not read it again unless the context was cleared and you ask.
2. **Ask first.** When a request is ambiguous, it asks all its questions in a single message, with a suggestion for each, so you can answer "ok".
3. **Plan.** It proposes short steps, in order, before touching anything.
4. **One step at a time.** It does only what was asked. It does not add features, dependencies or abstractions on its own, and it follows the conventions your project already has.
5. **Verify cheaply.** It checks the result with the cheapest test that proves it, and says what it could not check.
6. **Report.** Every answer that involved work ends with three blocks: Done, Pending and Needs you.

Two things carry the context from one session to the next. A handoff summary of about 15 lines, which you paste into the next chat, and a small memory file that the AI only writes after you say yes.

For decisions, planning and new design, the assistant also runs a council. Four voices with opposite jobs argue behind the scenes, and you receive one answer.

<p align="center">
  <img src="docs/images/council.en.svg" alt="The council: a critic, a creative, an optimist and a pragmatist feed into one answer with a recommendation, the argument that weighed most and what you decide." width="100%">
</p>

The point of the council is that an AI tends to agree with whoever is asking. The critic has to name a concrete way the idea fails, and the final answer may agree with you only if it says why.

## Quick start

You need git (or the ZIP download from GitHub) and either PowerShell or a shell. The installer copies the files into your project. It uses no network, deletes nothing, and never overwrites a file unless you ask.

**macOS and Linux**

```bash
git clone https://github.com/Terra47/RoundTable.git
cd RoundTable
./install.sh --lang en --target ~/code/my-project
```

If the shell says permission denied, run `bash install.sh --lang en --target ~/code/my-project` instead.

**Windows (PowerShell)**

```powershell
git clone https://github.com/Terra47/RoundTable.git
cd RoundTable
.\install.ps1 -Lang en -Target C:\code\my-project
```

If PowerShell blocks the script, run it for this one time with `powershell -ExecutionPolicy Bypass -File .\install.ps1 -Lang en -Target C:\code\my-project`.

Both scripts are short, so read them before you run them. Then open your AI tool in your project folder and work as usual. You should see the assistant read `roundtable/CORE.md` before anything else, and end its answers with Done, Pending and Needs you. If it does not read the file, check that you opened the tool at the project root, or use the starter message in the next section.

### Options

| Option (PowerShell or shell) | What it does |
|---|---|
| `-Lang` or `--lang` | `en`, `pt-br` or `es`. The default is `en`. |
| `-Target` or `--target` | The project folder. The default is the current folder. |
| `-Tools` or `--tools` | `claude` (the default), `agents`, `cursor`, or `all`. In the shell, join several with commas, for example `claude,agents`. |
| `-DryRun` or `--dry-run` | Shows what would happen and writes nothing. |
| `-Force` or `--force` | Updates an existing `roundtable/` folder and Cursor rule. |

What it does:

- Copies the core and the seven modules to `roundtable/` in your project.
- Creates `CLAUDE.md` with two lines that point to the core. If you already have a `CLAUDE.md`, it adds those two lines at the end and keeps everything you wrote.
- With `-Tools agents` or `all`, does the same for `AGENTS.md`. With `cursor` or `all`, it creates the Cursor rule in `.cursor/rules/`.

Running it twice changes nothing and tells you so. The PowerShell script was tested on Windows, and the shell script in Git Bash on Windows. Neither has been run on a real macOS or Linux machine yet, so tell me how it goes. In a real Claude Code session in a freshly installed folder, the AI read the core on its own.

## Install by hand

If you prefer not to run a script, copy the language folder into your project as `roundtable/`.

```bash
cp -r RoundTable/en my-project/roundtable
```

```powershell
Copy-Item -Recurse RoundTable\en my-project\roundtable
```

Then add the adapter for your tool, which is a file of two lines telling the AI to read `CORE.md` once.

| Tool | Adapter | Put it here | Status |
|---|---|---|---|
| Claude Code | `en/adapters/CLAUDE.md` | `CLAUDE.md` at the project root | Tested in real sessions |
| Codex and tools that read `AGENTS.md` | `en/adapters/AGENTS.md` | `AGENTS.md` at the project root | Not tested |
| Cursor | `en/adapters/cursor/roundtable.mdc` | `.cursor/rules/roundtable.mdc` | Not tested |
| A chat without file access | Paste `CORE.md` | Into the first message | Manual |

If you already have a `CLAUDE.md` or `AGENTS.md`, add the two lines to it instead of replacing it. The Cursor rule is not applied to every conversation. Cursor loads it when its description matches the task, or when you type `@roundtable`.

With no adapter at all, start every new session, or every session after a `clear`, with this message:

> Read the file roundtable/CORE.md only once. After that, let's start the task: (describe the task).

I also tried a Claude Code skill, but it did not show up in my test, so it is not included.

**To uninstall**, delete the `roundtable/` folder, remove the two lines from `CLAUDE.md` or `AGENTS.md`, and delete `.cursor/rules/roundtable.mdc` if you added it.

## A first session

This is the end of a real test, shortened and translated. The task was "Add a contact page with a name, email and message form, browser validation that blocks an empty submit, and a link in the menu of every page". The AI had read `CORE.md` before starting, and this is how it closed.

```
Created the contact page with a form and put the "Contact" link in the menu of
the three pages. I only read the code, I did not open the browser.

Done
- contact.html: form with name, email and message. The menu matches the other
  pages and "Contact" is underlined on the current page.
- Native browser validation, no JavaScript. The three fields are required and
  the email must be valid.
- index.html and about.html: "Contact" in the menu now leads to contact.html.
- style.css: form styles in the same look, with square corners and no shadow.

Pending (provisional)
- The form sends through mailto:contato@casapetrol.example. That address is
  fictional and sending only opens the visitor's email program. There is no
  server to receive the message. A comment in the HTML marks this.
- The labels and the page title are mine and were not reviewed by you.

Needs you
- Which real email or service should receive the messages? That decides
  where the form goes.
```

Notice what is there. The AI says what it did not verify, marks the placeholders as provisional, did not invent a backend, and asks only the one question that blocks the next step.

## What is inside

| File | The AI reads it | What it covers |
|---|---|---|
| `CORE.md` | Once per session | The rules that always apply: order of work, scope, context, memory, repeated errors, design, opinion, summary |
| `modules/questions.md` | When a request is ambiguous | How to ask in one block with suggestions, and when not to ask |
| `modules/council.md` | For decisions, planning and new design | The four voices and the single answer |
| `modules/design.md` | When the task touches appearance | The design anchor, prototypes only on demand, recording what was approved |
| `modules/handoff.md` | At the end of a session | The 15-line summary for the next chat |
| `modules/memory.md` | When saving decisions | Small memory, saved only after your yes |
| `modules/anti-patterns.md` | Before writing or changing code | Fourteen common mistakes of AI-assisted coding and what to do instead |
| `modules/ui-polish.md` | When a screen looks generated | Six questions against your design anchor, and how to offer unslop |

```
RoundTable/
  README.md, README.pt-BR.md, README.es.md
  install.sh, install.ps1        installers
  LICENSE, CONTRIBUTING.md
  en/  pt-br/  es/               the same content in three languages
    CORE.md
    modules/                     seven modules
    adapters/                    CLAUDE.md, AGENTS.md, cursor/roundtable.mdc
  benchmark/                     protocol, raw results and a cost model
  docs/images/                   the diagrams used in this README
```

## Learn the ideas

You do not need this section to use RoundTable, but it explains why each rule exists, and understanding it makes you better at working with any AI tool.

**What is context?** An AI model does not remember your earlier messages. Every time you send one, the tool sends the model the whole conversation so far, plus the files it read and the output of every command. That package is the context. Its size is counted in tokens, which are small pieces of text, roughly three quarters of a word each.

**Why does rereading cost?** You pay for the tokens the model reads and for the ones it writes. Tools reuse recently read context through a cache at a much lower price, which is what makes long sessions practical, but cached reading is cheaper and still has a price. A context that grows with every file opened and every command run makes each next turn more expensive, and when it gets too large the AI starts to lose the thread.

**Why read once?** After a file has been read, it is already in the conversation. Reading it again adds a second copy, and you pay for both on every later turn. RoundTable tells the AI to read its rules once.

**Why ask first?** A wrong guess costs a whole round of work that gets thrown away. A block of questions with a suggestion for each costs one short exchange.

**Why verify cheaply?** Every tool call makes the model read the whole context again. Starting a server and driving a browser to check a static page adds several turns, and in the first measurements that was most of the extra cost. Often reading the changed code or running one quick command is enough.

**Why is memory small?** Memory is context too. Everything saved is read in future sessions, so it should hold only what would change a decision. Asking for your yes first keeps the AI from filling it with noise.

**Why a handoff summary?** A new chat starts blank. A summary with the goal, the state, the decisions and their reasons, what is pending, the next step and what not to repeat is the cheapest way to continue.

**A reading order for learners.** Read this README, then `en/CORE.md`, then `questions.md` and `anti-patterns.md` to see what usually goes wrong. After that read `council.md` and `design.md`, then `handoff.md` and `memory.md`. Finish with [`benchmark/RESULTS.md`](benchmark/RESULTS.md) and [`benchmark/protocol.en.md`](benchmark/protocol.en.md), which show how to test a claim instead of trusting it.

**An exercise.** Pick a small task. Run it once without RoundTable and once with it, in new chats. Read both conversations and count what the AI asked, what it checked and what it left pending. That is the same method used in the benchmark folder, and it works with your own tool and your own code.

**If you are experienced and want only the essentials**, install it, read `CORE.md`, and keep what you like. Every file is yours to edit.

## Using it with unslop

[unslop](https://github.com/heydamir/unslop) is a skill by Damir Sokolovsky that turns AI-looking interfaces into designed ones. It corrects a screen that already exists and does not build one from nothing. It audits the screen, sets a direction, and fixes spacing, color, icons, copy, type, layout, details, visuals and motion in that order, keeping the product and its content. It is licensed under CC BY 4.0.

RoundTable sets the process and the design anchor. When the task is visual polish, [`en/modules/ui-polish.md`](en/modules/ui-polish.md) tells the AI to offer unslop, if it is installed, and to ask you before running it. Without unslop, the module falls back to six quick questions against your design anchor. The module was written independently and does not copy unslop's text.

I tested this three times in Claude Code. The AI offered unslop, waited for an answer, and after a yes it redesigned the page without installing anything. Some behaviors varied between runs, such as how neutrally it offered the choice, so treat it as promising and still unsettled. The details are in [`benchmark/RESULTS.md`](benchmark/RESULTS.md). For the full treatment of AI-looking interfaces, use unslop itself.

## Results so far

<p align="center">
  <img src="docs/images/cost.en.svg" alt="Bar chart of the estimated cost of one small task: about 0.21 dollars without RoundTable, 0.36 with the first core and 0.24 with the core that asks for the cheapest check." width="100%">
</p>

The honest summary is that RoundTable costs a little more, and it makes the assistant more predictable.

- **Cost.** On a small task with a strong model, the first version of the core cost about 73% more than no RoundTable, mostly because the AI verified in a browser. After the core was changed to ask for the cheapest check, two runs cost about 12% more, estimated.
- **Three chats in a row.** Both conditions kept the preferences, given once in the first chat. The cost was about the same. With RoundTable the three pages stayed consistent and no commit was made unasked, while without it the contact page drifted in style and the AI committed on its own.
- **Memory.** The AI rarely proposes memory on its own. When asked to, it proposed a short entry with the reason and what was rejected, waited for a yes and saved exactly that. So ask for it at the end of a stage, with something like "Propose what to record in memory about these decisions".
- **unslop.** Tested three times, with some behaviors varying.

What is not proven: savings, behavior in large projects, weaker models, and any tool other than Claude Code. The tests are small, the answers were scripted, and the later costs are estimated from token counts. The full tables and caveats are in [`benchmark/RESULTS.md`](benchmark/RESULTS.md), the raw data is in the CSV files next to it, and `benchmark/protocol.en.md` explains how to repeat the tests with your own tool.

## FAQ

**Does it save money?** It is not guaranteed, and in the first measurements it cost more. It is a trade of some cost for predictability. Measure it on your own work with the protocol in `benchmark/`.

**Will it work in a large codebase?** I do not know, because every test used small tasks. That is the most useful test still missing.

**Can I use only part of it?** Yes. The files are plain text. Keep the core and the modules you like, and edit anything.

**Does it change the AI model?** No. It is a set of instructions, and the AI can still ignore them. In my tests it followed most of them, and some behaviors were not stable, such as proposing memory on its own.

**What if my project already has a `CLAUDE.md` or `AGENTS.md`?** The installer adds two lines at the end and keeps your content. By hand, add the two lines yourself.

**Is the installer safe?** It uses no network, deletes nothing and does not overwrite without `-Force`. It is also short enough to read before running.

**Can I use it commercially?** The license, CC BY-NC 4.0, does not allow commercial use or selling the material. If your case is unclear, read the full text in `LICENSE`.

**Which language should I install?** Use `--lang en`, `pt-br` or `es`. The three folders have the same content. In my tests the AI answered in the language of my messages, even when the rules were in another language.

## Contributing

The most useful contributions right now are tests in other tools (Codex, Cursor and others), runs on bigger projects, and translations. [`CONTRIBUTING.md`](CONTRIBUTING.md) explains how, and there is an issue template for test reports that asks for the tool, its version and what happened, including when it did not work.

## Credits and license

Created by Terra47. The module `ui-polish.md` was inspired by [unslop](https://github.com/heydamir/unslop) by Damir Sokolovsky, licensed under CC BY 4.0, and it was written independently.

Open content under [CC BY-NC 4.0](LICENSE). You may use, copy and adapt it, as long as you credit Terra47 and do not use it commercially or sell the material or derivatives. The full text in the `LICENSE` file applies. Because the license restricts commercial use, it does not meet the OSI's technical definition of open source, which is why this README says open content.
