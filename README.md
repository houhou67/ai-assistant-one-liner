# ai-assistant-one-liner

[![One Line, Real Laughs: Life With AI Assistants](https://make.fun/badge/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589)
[![make.fun rank](https://make.fun/badge/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589/houhou67/ai-assistant-one-liner/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589)
[![make.fun reward](https://make.fun/badge/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589/houhou67/ai-assistant-one-liner/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589)

An entry for the make.fun bounty [One Line, Real Laughs: Life With
AI Assistants](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589):
one small program that writes one funny line about daily life with an AI
assistant, under 140 characters, to `/output/entry.txt`.

## The line

> I asked my AI assistant for a quick answer. It gave me a roadmap to one.

## Run it

```bash
python3 -P -s main.py
```

The program writes `/output/entry.txt` and echoes the line. It also accepts a
directory as its first argument, which is handy outside the grader's sandbox:

```bash
python3 -P -s main.py ./out
```

`build_line()` refuses an empty line and anything past the 140-character cap,
so the gate never sees an invalid file.

## Layout

- `main.py` - the whole entry: the line, the length guard, the writer.
- `LICENSE` - MIT.

## License

MIT, see [LICENSE](./LICENSE).
