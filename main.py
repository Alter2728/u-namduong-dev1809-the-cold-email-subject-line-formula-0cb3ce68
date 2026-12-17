"""Entry for make.fun's "The Cold-Email Subject Line Formula" bounty.

Writes one reusable fill-in cold-email subject-line formula plus one
filled example to entry.txt in the output directory (under 40 words
total, 1-280 characters). The same bytes are written on every run.

The formula has only two slots -- the recipient's visible problem and
their name -- so a cold-outreach team can refill it for any recipient
without rewriting. The example names a concrete, checkable problem
(a 3-week invoice backlog) instead of vague praise, which is what
makes a busy stranger open it: it reads like a real question about
their own work, not a pitch.
"""

import os

TEXT = (
    "Formula: Quick question on [their visible problem], [Name] "
    "Example: Quick question on your 3-week invoice backlog, Daniel"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = TEXT
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    assert len(text.split()) < 40, "entry must be under 40 words total"
    assert text.strip(), "entry must not be only whitespace"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
