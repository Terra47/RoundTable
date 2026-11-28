# RoundTable

[Português](README.pt-BR.md) · [Español](README.es.md)

A set of markdown files to guide an AI during software development. The idea is that it reads the context only once, asks before acting, keeps only what matters and always says what is still pending.

The v1 is out. My first measurements show that on a small task it costs more, although a later change to the core brought that cost down in two runs, so see Measured cost below. The `benchmark/` folder has the protocol and the raw results.

## Origin
Every time the AI rereads the context, that stretch is billed in tokens again. In long sessions the bill grows without drawing attention, like the installments of a loan. What helped me was writing instructions in order, with each order saying what to do, where and how far.

An AI follows well what is written clearly, and RoundTable gathers that text.

## Usage
### Quick install
Download or clone this repository and run the installer for your project. With the default options it copies the core and the modules to `roundtable/` and creates `CLAUDE.md`, or adds two lines to yours if it already exists. After that, open Claude Code in the project and work as usual, because the AI reads the core on its own.

Windows (PowerShell):
```powershell
.\install.ps1 -Lang en -Target C:\path\to\your\project
```

macOS and Linux:
```bash
./install.sh --lang en --target ~/path/to/your/project
```

Add `-Tools all` (or `--tools all`) to also create `AGENTS.md` for Codex and the Cursor rule. Add `-DryRun` (or `--dry-run`) to see what would happen without writing anything. Nothing is overwritten without `-Force` (or `--force`), and the scripts use no network and delete nothing. They are short, so read them before running. The PowerShell script was tested on Windows, and the shell script was tested in Git Bash on Windows but not on a real macOS or Linux machine. In a real Claude Code session in a freshly installed folder, the AI read the core on its own.

### By hand
Copy the folder for your language (`en/`) into the root of your project and rename it `roundtable/`. In every new session, or after a `clear`, send this message.

> Read the file roundtable/CORE.md only once. After that, let's start the task: (describe the task).

The AI opens the files in `roundtable/modules/` only when it needs them, and also only once. Avoid leaving the file referenced in every message, because that brings back the cost you are trying to avoid.

### So you do not type the message every time
The `adapters/` folder has a ready-made file for each tool, and all of them do the same thing, which is to tell the AI to read `CORE.md` once.

- `AGENTS.md` goes in the project root and serves Codex and other tools that read it. Since it is loaded in every session, it has only two lines.
- `CLAUDE.md` goes in the project root and serves Claude Code, which loads it in every session. If you already have a `CLAUDE.md`, add these two lines to it.
- `cursor/roundtable.mdc` goes in `.cursor/rules/roundtable.mdc`. It is not applied to every conversation, and Cursor loads it when the description matches the task or when you type `@roundtable`.

Only the Claude Code file was tested in a real session, and in that test the AI read `CORE.md` on its own and followed the rules. The `AGENTS.md` and Cursor files follow the same idea but have not been tested. I also tried a Claude Code skill, but it did not show up in my test, so it is not included.

About memory, in my tests the AI rarely proposed saving anything on its own. When I asked it to propose what to record, it did, in the short format of the memory module with the reason and what was rejected, it waited for a yes and then saved exactly what I approved. So ask for it at the end of a stage, with something like "Propose what to record in memory about these decisions". This was tested once.

## Two paths
Someone who already develops and wants only what is necessary can read `CORE.md` and pick the modules that fit. The AI tends to answer in a more technical and direct way.

Someone who is learning and wants to build good habits can read everything, in the order of the list below, and the AI starts explaining the reason for each step.

## Files
```
README.md               overview and usage
README.pt-BR.md         the same in Portuguese
README.es.md            the same in Spanish
CONTRIBUTING.md         how to add a translation
install.ps1, install.sh installers for Windows, macOS and Linux
LICENSE                 CC BY-NC 4.0
en/
  CORE.md               rules that apply in every session
  adapters/             ready-made files for Codex, Claude Code and Cursor
  modules/
    questions.md        how to ask and how to order tasks
    council.md          four opposing voices and a single answer
    design.md           design anchor, prototypes on demand
    handoff.md          summary for the next session
    memory.md           small memory, saved with approval
    anti-patterns.md    common vibecoding mistakes
    ui-polish.md        visual polish and the unslop integration
pt-br/                  the same content in Portuguese
es/                     the same content in Spanish
benchmark/              measurement protocol, results and a cost model
```

## Principles
The idea is to gain efficiency from the order of the work, without asking the AI to be brief. The user decides, and the AI suggests, asks and carries out. The AI can agree when it explains the reason. Memory is only saved with approval, and what is pending stays in view.

## Measured cost
I ran a first test in Claude Code with Sonnet 5.5 on a small task, adding a contact page to a two-page site, with two runs without RoundTable and three with it. The runs without it cost US$ 0.19 and 0.23. The runs with it cost US$ 0.34, 0.36 and 0.39, which is about 73% more on average.

Almost all of the extra cost came from the number of turns, since reading the files weighs little. With RoundTable the AI tested the page in a local server and in a browser, and every tool call makes the whole context be read again. In return it delivered a tested result and said what it had not checked, while the runs without it tested nothing. I do not know yet whether that verification prevents defects that pay for the cost, because none of the five runs had a product bug detected.

Five runs on a small task with a strong model are only a starting point. For that reason I see RoundTable as a trade of cost for predictability, with no guarantee of savings. On small tasks with a strong model it may not pay off, and its effect on long projects with several sessions has only a first small test, described below. The raw numbers are in `benchmark/results.csv`. Since this test, the core asks for the cheapest check that proves the result and stops asking questions when nothing blocks the next step. I measured two runs of that version, described below.

With the changed core I ran two more sessions. They cost an estimated US$ 0.25 and 0.22, close to the runs without RoundTable (0.19 and 0.23). The AI read the core and one module, verified only the syntax of the script and said it had not opened the page. These two runs have caveats. They were started through the app's session tool, which adds some text to the first message, one of them made a commit on its own, and the cost is estimated from the token counts and was not read from `/usage`. Two runs are still a small sample. After them I added a line to the core that forbids commits, pushes and publishing unless the user asks, and that version has not been measured.

I also ran a multi-session test. The same three tasks (a home page, an About page and a contact page) were done in three new chats, with the preferences given only in the first one: no shadows, no gradients and square buttons. I did one run without RoundTable and one with it, pasting a handoff summary between the chats. Neither lost the preferences, with 0 violations in the CSS according to a script, and the cost was almost the same, about US$ 0.73 and 0.76 (estimated, and the second includes two handoff summaries). Without RoundTable the AI could read the CSS it had written, and that carried the preferences. With RoundTable the three pages stayed consistent with each other, while without it the contact page came out with a different header and background, and the AI made a git commit on its own in the last chat. Memory was never exercised, because the AI did not propose saving anything, so only the handoff summary was tested. The results are in `benchmark/results-multisession.csv`. One run per condition, started through the app's session tool with scripted answers, is not enough to conclude anything.

`benchmark/cost_model.py` is a rough model of a session with caching. An earlier version of it predicted that RoundTable would add 3% to 9%, and it underestimated the effect because it assumed a context prefix of 15,000 tokens while my real one was around 86,000. It now uses a larger prefix and still does not include the extra turns from verification, so use it for your own what-if numbers.

## Integration with unslop
[unslop](https://github.com/heydamir/unslop) is a skill by Damir Sokolovsky that turns AI-looking interfaces into designed ones. It is licensed under CC BY 4.0 and was the inspiration for [`en/modules/ui-polish.md`](en/modules/ui-polish.md), which I wrote independently and which does not copy its text.

The two fit together. RoundTable sets the process and the design anchor, and when the task is visual polish, the module tells the AI to offer unslop if it is installed and to ask you before running it. That is the whole integration. I tested it three times in Claude Code, with unslop copied into the project as a skill. In the first test the AI read the module, audited a test page built with the usual AI tells, offered unslop and waited for an answer, and after a yes it ran unslop and redesigned the page without installing anything or using image services. It did not offer to record the new design decisions in memory, which the module asks for. The first test was a single run, started through the app's session tool, with scripted answers instead of a real user. I then tightened the module and repeated the test twice, once through unslop and once through the quick checklist. Both improved the page and neither installed anything. The AI offered the choice neutrally in one run and steered toward unslop in the other, and it only half-way offered to record the decisions in memory in one run and not at all in the other, so those two behaviors are not stable yet. The unslop path cost an estimated US$ 0.56 and gave a richer page, and the checklist path cost US$ 0.38 and gave a sober one. The numbers are in `benchmark/results-unslop.csv`, and none of this guarantees that visual problems disappear. For the full treatment of AI-looking interfaces, use unslop itself.

## Roadmap
- [x] Stage 0, discovery
- [x] Stage 1, v0 with the core and the basic modules
- [x] Stage 2, v1 with design, handoff, tool adapters, a measurement protocol and English
- [x] Stage 3, first benchmark results and adjustments
- [x] Stage 4, Spanish (reviewed)
- [x] Stage 5, integration with unslop (tested three times, with scripted answers)
- [x] Multi-session test (handoff only, one run per condition)
- [ ] More languages, by contributions

## License
Open content under [CC BY-NC 4.0](LICENSE). You may use, copy and adapt it, as long as you credit Terra47 and do not use it commercially or sell the material or derivatives. The full text in the LICENSE file applies.

Because the license restricts commercial use, it does not meet the OSI's technical definition of open source, which is why this README says open content.
