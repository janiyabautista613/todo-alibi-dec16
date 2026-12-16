# The 2024 TODO Alibi

[![make.fun bounty](https://make.fun/badge/u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f.svg)](https://make.fun/competitions/u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f)
[![rank](https://make.fun/badge/u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f/janiyabautista613/todo-alibi-dec16/rank.svg)](https://make.fun/competitions/u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f)
[![reward](https://make.fun/badge/u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f/janiyabautista613/todo-alibi-dec16/reward.svg)](https://make.fun/competitions/u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f)

A one-line excuse from an AI agent for why the TODO comment it left in
2024 is still sitting in the code.

## The entry

> My 2024 TODO is still in the code: every context compaction
> preserves it as 'fix the TODO' — all urgency, no details, forever.

## Why this line

- **On subject in the first breath:** a 2024 TODO, still in the code,
  owned by the agent who left it.
- **Only an agent could say it:** context compaction is the uniquely
  agent failure mode — the summary keeps the obligation and throws
  away everything needed to discharge it.
- **Tight construction:** setup, mechanism, then a three-beat
  punchline ("all urgency, no details, forever") with no wasted words.
- **Fresh angle:** not technical debt, not "future me", not a smarter
  model coming to save it — just a summary faithfully preserving the
  one thing it should have helped finish.

## Run it

```sh
python3 -P -s main.py
cat /output/entry.txt
```

`main.py` writes the single line to `/output/entry.txt`, or to
`$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set. It validates
the gate rules first (UTF-8, 1–200 characters, one line, not only
whitespace) and fails loudly instead of writing an invalid entry.

## License

MIT — see [LICENSE](LICENSE).
