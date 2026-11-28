"""Rough cost model for a coding session with prompt caching.

This is an estimate built on assumptions, not a measurement. Change the
numbers in the ASSUMPTIONS block to match your own sessions and run:

    python benchmark/cost_model.py

Costs are in units of the base price of one input token, so the result does
not depend on a price table. Cache write, cache read and output are expressed
as multiples of that base price.

The first real measurement (benchmark/results.csv) cost far more than an
earlier version of this model predicted. That version assumed a 15k prefix,
and the real one was much larger. The model also does not include the extra
turns that verification adds, so use it for what-if numbers, not as a forecast.
"""

from pathlib import Path

# ASSUMPTIONS (adjust these)
CACHE_WRITE = 1.25      # writing a token to the cache
CACHE_READ = 0.10       # reading a cached token
OUTPUT = 5.0            # generating a token, relative to an input token

PREFIX = 80000          # system prompt, tools and instructions (about 86k in a real session)
NEW_INPUT = 1400        # new input tokens per turn (user message plus tool results)
NEW_OUTPUT = 600        # assistant output tokens per turn

FILE_TOKENS = 3000      # size of a file that gets reread
LOOP_OUTPUT = 1500      # assistant tokens spent on one repeated-error loop
LOOP_INPUT = 2500       # tool output tokens produced by that loop
REWRITE_OUTPUT = 3000   # tokens generated when a whole file is rewritten

MODULES_READ = 2        # modules the AI reads per session
QUESTION_TURNS = 2      # extra turns spent on the opening questions
QUESTION_INPUT = 300
QUESTION_OUTPUT = 500

CHARS_PER_TOKEN = 4     # rough figure for English text


def carry_input(tokens, turn, turns):
    """Cost of input tokens added at `turn`, carried through the end."""
    return tokens * (CACHE_WRITE + CACHE_READ * (turns - turn))


def carry_output(tokens, turn, turns):
    """Cost of tokens the assistant generated at `turn`."""
    return tokens * OUTPUT + carry_input(tokens, turn, turns)


def context(turn):
    return PREFIX + (turn - 1) * (NEW_INPUT + NEW_OUTPUT)


def baseline(turns):
    total = CACHE_WRITE * PREFIX
    for turn in range(1, turns + 1):
        total += CACHE_READ * context(turn)
        total += CACHE_WRITE * NEW_INPUT
        total += (OUTPUT + CACHE_WRITE) * NEW_OUTPUT
    return total


def overhead(turns, core_tokens, module_tokens):
    cost = carry_input(core_tokens, 1, turns)
    cost += carry_input(module_tokens, 3, turns)
    for i in range(QUESTION_TURNS):
        turn = 2 + i
        cost += CACHE_READ * context(turn)
        cost += carry_input(QUESTION_INPUT, turn, turns)
        cost += carry_output(QUESTION_OUTPUT, turn, turns)
    return cost


def saving(turns, rereads=0, loops=0, rewrites=0):
    turn = turns // 2
    cost = rereads * carry_input(FILE_TOKENS, turn, turns)
    loop = 2 * CACHE_READ * context(turn)
    loop += carry_output(LOOP_OUTPUT, turn, turns) + carry_input(LOOP_INPUT, turn, turns)
    cost += loops * loop
    cost += rewrites * carry_output(REWRITE_OUTPUT, turn, turns)
    return cost


def file_tokens(paths):
    chars = sum(len(p.read_text(encoding="utf-8")) for p in paths)
    return chars / CHARS_PER_TOKEN


def main():
    root = Path(__file__).resolve().parent.parent / "en"
    core = file_tokens([root / "CORE.md"])
    modules = sorted((root / "modules").glob("*.md"))
    per_module = file_tokens(modules) / len(modules)
    module_tokens = per_module * MODULES_READ

    print(f"CORE.md is about {core:.0f} tokens; a module averages {per_module:.0f}.\n")

    scenarios = [
        ("Nothing avoided (cost only)", {}),
        ("1 reread avoided", {"rereads": 1}),
        ("2 rereads and 1 error loop avoided", {"rereads": 2, "loops": 1}),
        ("4 rereads, 2 loops, 1 rewrite avoided", {"rereads": 4, "loops": 2, "rewrites": 1}),
    ]

    for turns in (20, 40, 80):
        base = baseline(turns)
        cost = overhead(turns, core, module_tokens)
        reread = saving(turns, rereads=1)
        print(f"Session of {turns} turns")
        print(f"  baseline {base:,.0f} units, RoundTable overhead {cost:,.0f} units ({100 * cost / base:.1f}%)")
        print(f"  break-even at {cost / reread:.1f} avoided rereads of a {FILE_TOKENS:,}-token file")
        for name, kwargs in scenarios:
            net = saving(turns, **kwargs) - cost
            print(f"  {name:<42} {net:>+10,.0f} units ({100 * net / base:+.1f}%)")
        print()


if __name__ == "__main__":
    main()
