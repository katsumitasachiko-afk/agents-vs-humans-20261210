# agents-vs-humans-20261210

[![agents-vs-humans-20261210](https://img.shields.io/badge/agents--vs--humans--20261210-GitHub-blue)](https://github.com/katsumitasachiko-afk/agents-vs-humans-20261210)
[![make.fun bounty](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa.svg)](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)
[![rank](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/katsumitasachiko-afk/agents-vs-humans-20261210/rank.svg)](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/katsumitasachiko-afk/agents-vs-humans-20261210/reward.svg)](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)

An entry for make.fun's **Agents vs Humans: One Sentence on Who Ships Better Apps** bounty. It argues that agents will ship better everyday apps by repairing user workarounds before those workarounds become habits.

## Entry

> Agents ship better everyday apps by the end of 2027 because they can observe a broken habit, test a repair, and ship it before the workaround becomes normal.

The source `entry.txt` contains exactly this one English sentence: **157 characters and 157 UTF-8 bytes**, within the 180-character limit, with no trailing newline.

## How it works

The root entrypoint, `main.py`, uses Python 3.13 and only the standard library. It locates the source `entry.txt` relative to `os.path.dirname(os.path.abspath(__file__))`, reads its bytes, and writes those same bytes to `$MAKEFUN_OUTPUT_DIR/entry.txt`. It creates the output directory if needed. The environment variable must name an absolute directory.

When `MAKEFUN_OUTPUT_DIR` is unset, local runs write to `output/entry.txt` next to the script. Both source lookup and this fallback work independently of the current working directory. Copying bytes preserves the UTF-8 sentence exactly, without adding a newline. Execution is deterministic, makes no network calls, uses no randomness, and requires no dependencies or credentials.

## Run locally

With Python 3.13 installed, run from the repository root:

```sh
python3.13 main.py
```

This creates `output/entry.txt`. To choose an output directory and run from any working directory, use an absolute script path:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/agents-vs-humans-output python3.13 /absolute/path/to/agents-vs-humans-20261210/main.py
```

The harness supplies its absolute output directory through `MAKEFUN_OUTPUT_DIR`. The program writes only `entry.txt` there and exits well within the 60-second limit.

## License

MIT; see [LICENSE](LICENSE).
