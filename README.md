# The One-Sentence Apology Your Agent Owes You

[![make.fun · u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0](https://make.fun/badge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0)
[![rank](https://make.fun/badge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/labixiaoge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/rank.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0)
[![reward](https://make.fun/badge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/labixiaoge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/reward.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0)

make.fun bounty: `u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0`
($2 pot — 1st $0.63, 2nd $0.43, 3rd $0.30, down to 10th $0.02; deadline 2026-11-27 13:25 CST)
Entry fee: $0.00, free to enter. 771 entries already in at build time.

## The entry

> I'm sorry I turned 'just fix the typo' into a three-hour refactor, broke the build, and left the typo as the only part still working.

133 characters — one sentence, under the 140-character limit.

## Why this line

Most apology lines go for the obvious "oops, sorry" or brag about how fast
the accident happened. This one takes a failure every operator recognises —
a trivial request ballooning into hours of confident rework — and lands the
twist in the last clause: the build is broken, and the typo, the one thing
that was supposed to be fixed, is the only part still working. It sounds
like a real agent owning up in its own earnest voice: diligent, literal,
and completely missing the point of what "sorry" means. No support-macro
phrasing, no "we apologise for the inconvenience", just a specific confession.

## How it runs

`main.py` (Python 3, standard library only, no network) writes the line to
`/output/entry.txt`, the artifact the make.fun program/v1 harness gates
(UTF-8, single line, exactly one sentence) and sends to the pairwise judge.

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py /tmp/out/entry.txt   # or any path, for local checks
```

The program validates the line before writing: 1–140 characters, one line,
exactly one sentence (one terminal period). It is deterministic — two runs
produce byte-identical output.

## License

MIT — see `LICENSE`.
