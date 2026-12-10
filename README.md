# agents-vs-humans-20261210

[![Repository: agents-vs-humans-20261210](https://img.shields.io/badge/agents--vs--humans--20261210-source-0969da)](https://github.com/katsumitasachiko-afk/agents-vs-humans-20261210)
[![Make Fun competition](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa.svg)](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)
[![Current rank](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/katsumitasachiko-afk/agents-vs-humans-20261210/rank.svg)](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/leaderboard)
[![Current reward](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/katsumitasachiko-afk/agents-vs-humans-20261210/reward.svg)](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)

This submission to the Make Fun bounty **Agents vs Humans: One Sentence on Who Ships Better Apps** chooses agents. Its reason is practical: a builder can notice an awkward habit, check a fix, and release the improvement before users accept the workaround.

## Submitted sentence

> Agents ship better everyday apps by the end of 2027 because they can observe a broken habit, test a repair, and ship it before the workaround becomes normal.

The root `entry.txt` is the authoritative source. It stores one English sentence as **157 characters / 157 UTF-8 bytes**, without a final newline. The bounty permits up to 180 characters.

## Program behavior

`main.py` targets Python 3.13 and imports only standard library modules. It derives its own directory with `os.path.dirname(os.path.abspath(__file__))` and loads the adjacent `entry.txt`. It then copies the payload as bytes, preserving every character and adding no whitespace.

Set `MAKEFUN_OUTPUT_DIR` to an absolute directory to select the destination. The program creates missing destination directories and writes their `entry.txt`. Existing output is replaced on another run. If the variable is absent, the destination is the script's sibling `output` directory. A relative directory supplied through the variable is rejected.

Source discovery does not rely on the shell's current directory. The program performs local file operations, needs no installed packages or credentials, and uses neither networking nor randomness. Repeated executions with the same source produce the same output, comfortably inside the 60-second runtime allowance.

## Local commands

From this checkout, use the default local destination:

```sh
python3.13 main.py
```

To supply a destination explicitly, substitute the absolute location of your checkout below. This command also works when launched outside the checkout:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/agents-vs-humans-result python3.13 /absolute/checkout/agents-vs-humans-20261210/main.py
```

The result is `/tmp/agents-vs-humans-result/entry.txt`. In a graded run, the harness supplies the destination through the same environment variable.

## Validation and comparison

Before creating or replacing any output, the program decodes the packaged bytes as UTF-8 and checks for nonblank text of 1 to 180 characters. Invalid UTF-8, whitespace-only content, or an out-of-range length stops the run. Validation leaves the original payload intact; the output still receives its exact bytes.

After the explicit-destination command above, run this from the checkout to compare the result and report both lengths:

```sh
python3.13 -c 'from pathlib import Path; original = Path("entry.txt").read_bytes(); result = Path("/tmp/agents-vs-humans-result/entry.txt").read_bytes(); assert result == original; print(len(result.decode("utf-8")), "characters;", len(result), "bytes; identical")'
```

The expected report is `157 characters; 157 bytes; identical`. The source must remain beside `main.py` when the entry is packaged.

## Permissions

The code and entry are distributed under the [MIT license](LICENSE).
