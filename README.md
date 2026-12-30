# Masar (مسار) — a career path from the skills you already have

Pick the skills you have, and the page ranks fourteen roles against them and names
the two or three things each role still wants. No account, no model download, no
packages: a curated knowledge base and a cosine score. English by default, with an
العربية switch that mirrors the page to RTL.

## What it does

* Thirty-three skills as chips you toggle, with English and Arabic labels.
* Fourteen roles, each with weights from 1 (helps) to 3 (the skill the role is hired for).
* A score per role: 0.65 × cosine similarity plus 0.35 × how much of the role's core
  (weight-3) skills you already have, so a broad skill set cannot outrank a precise one.
* The top three missing skills per role, in the role's own priority order.

## How to run

```bash
python3 rank.py               # scores the hand-written evaluation set, writes results.json
python3 server.py             # the page on http://127.0.0.1:8050
python3 -m unittest test_rank -q
```

Standard library only (see requirements.txt).

## Measured result

`results.json`: on 24 profiles written by hand, each with the role a person would
expect first, the ranking puts the expected role first for **23 of 24 (95.8%)** and
inside the top three for **24 of 24 (100%)**.

That number has to be read with its caveat, which is the honest part of this project:
the same person wrote the knowledge base, the scoring rule and the test profiles, so
95.8% measures whether the rules do what I meant them to do. It does not measure
whether the advice is right for a stranger. A real evaluation needs profiles from
people who never saw the weights.

## Limitations

* The weights are my judgement, not fitted to data: no job postings, no salary, no
  hiring outcomes behind them.
* Fourteen roles is a shortlist, not a labour market. Plenty of real jobs have no row here.
* Skills are treated as independent; in reality React implies JavaScript, and the
  score does not know that.
* One skill set, one answer: no consideration of what the person wants to do, only
  what they can already do.

## In plain language, for an interview

The question a junior asks is "with these skills, what am I actually close to?" A
lookup table cannot answer it because the person's set never matches a role exactly.
So each role is a weighted list, the person's set is compared to it with cosine
similarity, and I added a second term for how many of the role's core skills they
already hold, because otherwise a person with fifteen shallow skills outranks a person
with the three the job needs.

I wrote twenty-four profiles with an expected answer and checked the ranking against
them. Twenty-three land first. I also wrote the caveat into the README rather than
hiding it: I wrote the test set too, so this is a check that the rules behave, not
proof that they work for someone else.
