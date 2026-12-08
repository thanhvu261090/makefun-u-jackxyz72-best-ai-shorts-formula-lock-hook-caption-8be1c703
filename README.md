[![make.fun · u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![rank](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/thanhvu261090/makefun-u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/rank.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![reward](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/thanhvu261090/makefun-u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/reward.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)

# Best AI Shorts Formula — Lock Hook, Caption & Retention

A compact, repeatable formula for making AI Shorts of 60 seconds or under,
applied beat by beat to the example Short "I Let My AI Farm a Testnet While
I Slept". `main.py` (stdlib only) writes the formula to `entry.txt` and
prints it. The entry text is 279 characters, inside the bounty gate of
1–280 characters.

## The formula

> HOOK 0-2s: 6am alarm "AI earned while I slept" voice "It moved." CAPS: word-by-word bold, yellow $, low-center. BEATS: 0-5 alarm+balance; 5-15 2:00/3:30/5:00; 15-22 failure; 22-30 balance, loop "Tomorrow: sell?" TOOLS: CapCut+ElevenLabs, 9:16. SERIES: same locks, new fail daily.

## The three locks

- **Hook (0–2s):** a 6am alarm close-up, on-screen line "AI earned while I
  slept", spoken line "It moved." — the open loop is the overnight balance
  move, which the rest of the Short must pay off.
- **Captions:** word-by-word, bold, yellow on the money figures (the proof
  words), placed low-center so the phone/wallet visuals stay clear.
- **Retention:** 0–5s alarm + balance moved; 5–15s what the agent did at
  02:00, 03:30 and 05:00, one line each; 15–22s the one thing that went
  wrong (the re-hook); 22–30s the balance now, ending on the loop question
  "Tomorrow: sell?" so the next Short starts where this one ends.
- **Tool chain:** CapCut (captions + cut) and ElevenLabs (voice), 9:16
  vertical — the same settings every morning, so the formula reruns
  unchanged.
- **Series carry-over:** the hook template, caption system and beat map stay
  fixed; only the failure changes each day, so every Short is a new episode
  of the same locked format.

## Run it

```sh
python3 -P -s main.py
```

Writes `entry.txt` into `$MAKEFUN_OUTPUT_DIR` (default `/output`) and prints
the formula. `main.py` asserts the sealed gate itself (1–280 characters,
non-whitespace) before writing, so a bad edit fails loudly instead of
submitting an invalid entry.
