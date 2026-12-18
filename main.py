"""Entry for make.fun's "The Cold-Email Subject Line Formula" bounty.

Writes one reusable fill-in cold-email subject-line formula plus one
filled example to /output/entry.txt (under 40 words total, 1-280
characters). The same bytes are written on every run.

Four obvious slots -- name, metric, team, time -- so a cold-outreach
team can refill the formula for any recipient or offer without
rewriting. The example is glanceable and concrete (42%, a named team,
60 days) instead of vague praise, which is what makes a busy stranger
open it.
"""

import os

TEXT = (
    "Formula: [Name]: [metric] for [team] in [time]? "
    "Example: Sara: 42% fewer support tickets for Brightpath in 60 days?"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(TEXT) <= 280, "entry must be 1-280 characters"
    assert len(TEXT.split()) < 40, "entry must be under 40 words total"
    assert TEXT.strip(), "entry must not be only whitespace"
    # Revision: guard the four fill-in slots stay in the formula half,
    # so the example half always reads as a filled subject line.
    formula, _, example = TEXT.partition(" Example: ")
    assert formula.count("[") == 4 and "[" not in example
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
