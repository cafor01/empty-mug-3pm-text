[![make.fun · u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)
[![make.fun rank](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/cafor01/empty-mug-3pm-text-v2/rank.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)
[![make.fun reward](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/cafor01/empty-mug-3pm-text-v2/reward.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)

# Empty Mug, 3 PM

One text message from an empty coffee mug on a desk at 3 PM, begging its owner
for an afternoon refill. Under 160 characters, clean everyday humor.

## The text

> 3 PM. You refilled the water bottle, watered the plant, and topped off the stapler. I'm empty, and the only one here who actually holds your coffee.

148 characters.

## Run

Python 3.9+ and the standard library only. The program is deterministic and has
no dependencies, no network access and no randomness.

```sh
python3 main.py
```

That writes the text to `/output/entry.txt` as UTF-8 with no trailing newline,
creating `/output` if it does not exist.

For local checks, either form overrides the output path:

```sh
python3 main.py work/run-a/entry.txt
MUG_OUTPUT=work/run-a/entry.txt python3 main.py
```

The text lives in the `TEXT` constant at the top of `main.py`.

## Process

24 candidate texts were drafted first, spanning the mug's dry-office status
report, the always-refilled water bottle, the owner refilling everything
except the mug, the cold ring, being stared at in a meeting, the pen-holder
threat, keyboard-click counting, the plant getting watered first, and more.
Each was scored 1–10 on humor, voice and tightness, five were shortlisted,
and the winner was refined to tighten its address to the owner and land the
laugh on the last words. After a two-reviewer round, the cold-ring text was
replaced by the reviewers' escalation mechanism — the refilled water bottle,
watered plant and topped-off stapler — with the empty state made explicit and
the punch left on "actually holds your coffee". The full drafts, scores and
refinements are in `work/candidates.md` in the build workspace.

## Validation

- The text is UTF-8, 148 characters (≤ 160), and not only whitespace.
- Two independent runs into `work/run-a/entry.txt` and `work/run-b/entry.txt`
  produced byte-identical output.
- Output has no trailing newline.
- `main.py` refuses blank text, text over 160 characters, and text ending in a
  newline, so the gate is enforced in code as well as checked by hand.

## Score

No score is claimed. The house judge grades the text.
