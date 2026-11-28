# Measurement protocol

RoundTable claims it helps spend less context and redo less work. This protocol exists to check that with numbers, by comparing the same task done with and without it.

## Setup
Choose a small, well defined task that is easy to verify, for example "add a contact page with a validated form". Define in writing, beforehand, the criterion for considering the task done. Prepare a base repository at a fixed commit, which will be the starting point of every run.

Keep the tool, the model, the base repository and the text of the initial request the same in every run. The only difference between the two conditions is this one.

- Condition A is without RoundTable.
- Condition B is with RoundTable, using the `CLAUDE.md` adapter (or the single-read message for `CORE.md`, if your tool has no adapter).

## Running
Each run starts in a new session, at the same commit of the base repository. Do at least three runs of each condition, because an AI's output varies from one execution to the next, and alternate which one goes first so the order does not skew the result.

Do not help the AI beyond what the initial request and the answers to its questions require. If it asks something, answer the same way in both conditions.

## What to record in each run
- Input, output, cache read and cache write tokens, and the total cost, according to the usage panel of the tool or the provider (in Claude Code, the `/usage` command).
- How many messages you had to send until the task was done.
- How many times the AI repeated a fix after it had already failed.
- How many out-of-scope changes it made, such as files touched or features nobody asked for.
- How many times it reread a file it had already read in the same session.
- Whether the task met the criterion defined beforehand.

Record everything in `results.csv`, one row per run.

## Cost until correct
Check the acceptance criteria yourself by opening the result, instead of trusting what the AI says. If a criterion fails, send a correction request and add up the cost until it passes, because the number that matters is the cost until the work is correct, which can go well beyond the first delivery. An AI that delivers without testing can look cheaper and end up costing more later.

## Cautions
RoundTable itself uses tokens when it is read, and that cost counts toward condition B with no discount. A few runs prove nothing, so treat the result as a hint and report how many runs were made. The numbers hold for that model, that tool and that task.

## How to report
Show the mean and the spread of each condition, together with the model, the tool, the date and the number of runs. Also publish the results that show no savings. If RoundTable does not help in some case, that is useful information for improving it.
