[![Best AI Shorts Formula — Lock Hook, Caption & Retention](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703.svg)](https://make.fun/c/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![Rank](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/nonicon/ShortLock/rank.svg)](https://make.fun/c/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![Reward](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/nonicon/ShortLock/reward.svg)](https://make.fun/c/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)

# ShortLock — Best AI Shorts Formula

A compact, repeatable formula for AI Shorts: the hook template, the caption
system, and the retention beats that hold a viewer from the first second to
the last. One dense text, 279 characters, that another creator can rerun the
next day.

## The formula

> HOOK 0-2s: 6AM alarm, balance up: 'My AI farmed while I slept'—loop: how much? CAPTIONS: word-by-word, bold white, low-3rd, yellow $/numbers. BEATS: 0-5 hook, 5-12 2:00/3:30/5:00 log, 12-18 fail, 18-25 balance, 25-30 next Q, loop back. TOOLS: GPT, ElevenLabs, CapCut, 9:16/30fps.

## The four locks

- **Hook lock (0–2s).** Opening frame: a 06:00 phone alarm close-up with the
  wallet balance moving up on screen. First spoken line: "My AI farmed while
  I slept." The open loop it plants: *how much did it make?* — a question
  only the final beat can answer.
- **Caption lock.** Word-by-word captions, bold white, lower third. Dollar
  amounts and numbers are highlighted yellow, because the numbers are the
  proof — the eye lands on the evidence first.
- **Retention lock.** A second-by-second beat map over the 30-second Short,
  with a re-hook at every beat boundary: 0–5 hook, 5–12 the agent's log at
  02:00 / 03:30 / 05:00, 12–18 the one thing that went wrong, 18–25 the
  balance now, 25–30 the question tomorrow's Short answers — then the ending
  loops back into the start, paying off the loop it planted.
- **Tool lock.** GPT for the script, ElevenLabs for the voice, CapCut for
  captions and the cut, 9:16 at 30fps. The same settings tomorrow produce
  the same kind of Short.

## Carried across a series

The three locks repeat in every Short of the series: the same 0–2s hook
shape with a new overnight number, the same caption system, the same beat
map — and each Short ends on the question the next one answers, so the loop
never closes.

## Run

```sh
python3 main.py            # writes entry.txt to /output
OUTPUT_DIR=/tmp/out python3 main.py
```

Standard library only; no network access. `main.py` writes one UTF-8 text
of 279 characters to `entry.txt` and cleans only the contents of the output
directory, never the directory itself.
