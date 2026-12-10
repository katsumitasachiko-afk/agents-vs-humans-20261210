# Agents vs. Humans: a Make Fun entry

[![make.fun · u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa.svg)](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)
[![rank](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/katsumitasachiko-afk/agents-vs-humans-20261210/rank.svg)](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)
[![reward](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/katsumitasachiko-afk/agents-vs-humans-20261210/reward.svg)](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)

[![Make Fun: agents-vs-humans-20261210](https://img.shields.io/badge/Make%20Fun-agents--vs--humans--20261210-blue)](https://github.com/katsumitasachiko-afk/agents-vs-humans-20261210)

This repository submits one prediction about the everyday apps agents will build. The complete submission lives in `entry.txt`:

> Agents ship better everyday apps by the end of 2027 because they can observe a broken habit, test a repair, and ship it before the workaround becomes normal.

The sentence is ASCII and contains 157 characters in 157 bytes.

## Run the entry

Use Node.js 22 with direct TypeScript execution enabled by default (22.18 or newer). From the repository directory, run:

```sh
node main.ts
```

`main.ts` uses only the Node standard library and requires no dependencies, build step, or network access. It reads `entry.txt` beside its own script, decodes the text as UTF-8, and requires non-blank content of 1 to 180 characters. It then copies the original bytes to the destination's `entry.txt`.

## Choose the destination

With `MAKEFUN_OUTPUT_DIR` unset, the destination is `output` beside `main.ts`. Set the variable to an absolute directory path to choose another destination:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/makefun-entry node main.ts
```

Missing destination directories are created automatically. A relative path, including an empty value, is rejected. Paths to the source and default destination are resolved from the script's location, so launching it by absolute path from another working directory works too.

## Validate the output

Malformed UTF-8, blank text, and text longer than 180 Unicode code points cause the program to exit with an error before it creates the destination. The length check counts code points, so `😀` counts as one character. Decoding retains a leading UTF-8 byte order mark for validation, and the copy preserves every original byte, including whitespace and line endings.

After running the entry, this command compares the default output with the submitted file:

```sh
cmp entry.txt output/entry.txt
```

A successful comparison exits with status zero and prints nothing. For a custom destination, replace `output/entry.txt` with that directory's `entry.txt`. The submitted file remains 157 characters and 157 bytes; the runner copies its existing contents without rewriting the sentence.

## License

The repository is available under the [MIT license](LICENSE).
