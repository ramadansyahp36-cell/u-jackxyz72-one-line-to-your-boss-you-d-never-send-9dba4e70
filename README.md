# One Line to Your Boss You'd Never Send

[![make.fun · u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)
[![rank](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/ramadansyahp36-cell/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)
[![reward](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/ramadansyahp36-cell/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)

Entry for the [make.fun bounty "One Line to Your Boss You'd Never Send"](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70): a small Python program that writes the one line you would say to your boss if there were no consequences.

## The line

> You asked for honesty in my self-review, then edited 'burned out' to 'highly engaged' — apparently even my burnout needs your sign-off.

One exact moment: the self-review the boss asked to be honest, then quietly reworded. The edited phrase is the evidence, and the punchline lands last.

## Run

```sh
python3 main.py /tmp/out/entry.txt
```

`main.py` checks the line against the bounty gate itself (UTF-8, 1–200 characters, not only whitespace, single line) plus on-task guards, writes it to `/output/entry.txt` (or the path given as `argv[1]`), reads it back and prints its sha256. Offline and deterministic: two runs write byte-identical output.

## License

MIT — see [LICENSE](LICENSE).
