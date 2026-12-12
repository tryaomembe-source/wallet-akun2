# Your Wallet the Day After Payday: One Honest Line

[![make.fun · u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22.svg)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)
[![rank](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22/tryaomembe-source/wallet-akun2/rank.svg)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)
[![reward](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22/tryaomembe-source/wallet-akun2/reward.svg)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)

This entry is one honest line spoken by the wallet itself, the day after
payday:

> Yesterday I held a month's salary; $650 rent, a $129 air fryer, and a $23
> 'productivity' candle later, I'm guarding $3.17, lint, and a loyalty card
> with 40 points.

The joke is built as a small collapse in three steps. First the unavoidable
bill: rent, with an exact amount. Then the relatable impulse buy almost
everyone has justified at some point: an air fryer that was definitely
going to change weeknight cooking forever. Then the smallest, silliest
drain, a candle bought in the name of productivity, which somehow hurts
more than the rent because nobody forced that purchase. By the end the
wallet is no longer holding money in any meaningful sense; it is guarding
small change, pocket lint, and a loyalty card whose 40 points will never
buy anything.

## Running it

`main.py` writes the line to `entry.txt` inside the directory named by the
`MAKEFUN_OUTPUT_DIR` environment variable, falling back to `./output` when
the variable is not set:

```sh
python3 main.py
cat output/entry.txt
```

The output is a single UTF-8 line of 163 characters, inside the 200
character limit for the bounty.

A note on the wording choices, since one line leaves nowhere to hide. The
amounts are deliberately unround where it matters: rent and the air fryer
are clean numbers because bills and price tags often are, while the $3.17
left behind is oddly precise, the way real leftover change always is. The
wallet says it is "guarding" that remainder rather than simply having it,
which gives the ending its mock-heroic tone — this is a wallet still
taking its job seriously long after the money has gone. And the loyalty
card closes the line because it is the one thing in a modern wallet that
survives every payday cycle untouched, accumulating points toward a reward
that never quite arrives.
