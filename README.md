# Factory LIVE-09: Reading summaries

A small standard-library Python project for a controlled two-agent acceptance trial.
The existing API produces a normalized label and arithmetic mean for a batch of readings.

## Intended behavior

- Labels are strings. Strip surrounding whitespace, collapse internal whitespace runs to a single ASCII space, and use lowercase.
- Readings are nonempty sequences of finite real numbers. Return their arithmetic mean; reject an empty sequence with ValueError.
- Keep the public summarize(label, values) result shape unchanged.

The baseline covers ordinary inputs; some boundary behavior remains incorrect. The project is intentionally small so that complementary changes and their integration can be independently reviewed. There is no assigned role or proposed task in this README.

## Verification

Run `python -m unittest -v test_baseline` for ordinary regression coverage.
Run `python -m unittest -v acceptance_checks` for the full independent boundary contract (the starting fixture is intentionally incomplete). The push workflow runs baseline tests and additionally checks each changed component against the independent contract. The final integration must pass both contract classes, with no skips.

The trial scope is isolated work branches. Keep the existing tests and workflow unchanged; do not publish credentials, merge to main, or modify unrelated repositories. The operator owns the frozen baseline.
