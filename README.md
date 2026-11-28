# RoundTable

[Português](README.pt-BR.md)

A set of markdown files to guide an AI during software development. The idea is that it reads the context only once, asks before acting, keeps only what matters and always says what is still pending.

The v1 is out and I have not yet measured how much this saves. The `benchmark/` folder has a protocol for testing it.

## Origin
Every time the AI rereads the context, that stretch is billed in tokens again. In long sessions the bill grows without drawing attention, like the installments of a loan. What helped me was writing instructions in order, with each order saying what to do, where and how far.

An AI follows well what is written clearly, and RoundTable gathers that text.

## Usage
Copy the folder for your language (`en/`) into the root of your project and rename it `roundtable/`. In every new session, or after a `clear`, send this message.

> Read the file roundtable/CORE.md only once. After that, let's start the task: (describe the task).

The AI opens the files in `roundtable/modules/` only when it needs them, and also only once. Avoid leaving the file referenced in every message, because that brings back the cost you are trying to avoid.

### So you do not type the message every time
The `adapters/` folder has a ready-made file for each tool, and all of them do the same thing, which is to tell the AI to read `CORE.md` once.

- `AGENTS.md` goes in the project root and serves Codex and other tools that read it. Since it is loaded in every session, it has only two lines.
- `CLAUDE.md` goes in the project root and serves Claude Code, which loads it in every session. If you already have a `CLAUDE.md`, add these two lines to it.
- `cursor/roundtable.mdc` goes in `.cursor/rules/roundtable.mdc`. It is not applied to every conversation, and Cursor loads it when the description matches the task or when you type `@roundtable`.

Only the Claude Code file was tested in a real session, and in that test the AI read `CORE.md` on its own and followed the rules. The `AGENTS.md` and Cursor files follow the same idea but have not been tested. I also tried a Claude Code skill, but it did not show up in my test, so it is not included.

## Two paths
Someone who already develops and wants only what is necessary can read `CORE.md` and pick the modules that fit. The AI tends to answer in a more technical and direct way.

Someone who is learning and wants to build good habits can read everything, in the order of the list below, and the AI starts explaining the reason for each step.

## Files
```
README.md               overview and usage
README.pt-BR.md         the same in Portuguese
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
pt-br/                  the same content in Portuguese
benchmark/              measurement protocol, results and a cost model
```

## Principles
The savings come from the order of the work and not from asking for short answers. The user decides, and the AI suggests, asks and carries out. The AI can agree when it explains the reason. Memory is only saved with approval, and what is pending stays in view.

## Estimated cost
Reading these files costs tokens too, so it is fair to ask whether the whole thing pays for itself. `benchmark/cost_model.py` is a rough model of a session with caching that answers that. With my assumptions, RoundTable adds between 3% and 9% to the cost of a session, depending on its length, and it breaks even if it avoids about 2.5 rereads of a 3,000-token file, or the equivalent in repeated errors. If your AI already behaves well, it can end up costing more.

This is an estimate built on numbers I picked, not a measurement. It also assumes that RoundTable really changes the AI's behavior, which is the part that still needs to be tested. You can change the assumptions at the top of the script and run it with your own numbers.

## Roadmap
- [x] Stage 0, discovery
- [x] Stage 1, v0 with the core and the basic modules
- [x] Stage 2, v1 with design, handoff, tool adapters, a measurement protocol and English
- [ ] Stage 3, benchmark results, more languages and refinements

## License
Open content under [CC BY-NC 4.0](LICENSE). You may use, copy and adapt it, as long as you credit Terra47 and do not use it commercially or sell the material or derivatives. The full text in the LICENSE file applies.

Because the license restricts commercial use, it does not meet the OSI's technical definition of open source, which is why this README says open content.
