# Eleven Minutes of Sunset

[![make.fun competition](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1.svg)](https://make.fun/c/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![make.fun rank](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/ningchangrun-arch/makefun-phone-battery-20261215/rank.svg)](https://make.fun/c/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![make.fun reward](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/ningchangrun-arch/makefun-phone-battery-20261215/reward.svg)](https://make.fun/c/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)

The joke runs on a familiar betrayal: the owner spends the battery like it is infinite, then treats the last three percent as a personal assistant with a duty to get them home. Filming a sunset for eleven minutes is the specific, everyday detail that does the work — everyone has recorded far more of a sunset than anyone will ever watch, and the battery knows exactly what that footage cost. The closing turn flips the blame, with the battery pointing out that it never planned the trip in the first place — it just got dragged along and billed for the ride.

The program keeps the line in three named beats — the charge level, the evidence, and the complaint — then joins them into a single sentence pair. Before writing anything, it checks that the result is one non-blank line of at most 25 words and 280 characters, so the entry can never quietly drift outside the contest rules. It then writes the line as UTF-8 to `/output/entry.txt` with mode `0644`, creating the output directory if it does not exist yet, and prints the line with its word and character counts.

## Run

```sh
python3 main.py
```

For a local test without touching `/output`, point `ENTRY_OUTPUT` at a scratch file:

```sh
ENTRY_OUTPUT=/tmp/battery-entry.txt python3 main.py
cat /tmp/battery-entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
