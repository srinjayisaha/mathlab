# Portfolio readiness audit

## Priorities

1. **Correctness and safety:** handle undefined simulation estimates, invalid input and unreadable image uploads; preserve existing experiments. Investigate the reproducible NumPy matmul warnings in the image page before public release.
2. **Validation:** test numerical boundary cases and smoke-test the actual pages. Extend tests to user interactions, uploaded files, rendering, and larger numerical ranges.
3. **Clarity:** explain synthetic data and assumptions, distinguish original code from numerical libraries, label plots, and make the scope and known gaps visible.
4. **Reproducibility:** test a clean environment and target deployment Python; pin transitive dependencies if exact builds are needed.
5. **Presentation:** capture real screenshots and verify a public deployment after the owner explicitly approves publication.

## Current scope and caveats

The six activities are compact teaching experiments, not complete courses or research tools. Several challenges have fixed targets, limited feedback, and no difficulty ladder. The regression sandbox uses synthetic data; Bayesian screening is fictional. The image sample is generated locally; uploads are processed in memory. Financial and energy examples are conceptual, not datasets or forecasting systems. Some plots lack labels, prerequisites are short, and code readability and input validation can be improved. Session state is temporary.

The dependencies include SciPy, SymPy and pandas although current application and engine imports do not use them; removing them and retesting on a fresh environment is a future cleanup. Direct dependencies are pinned but their transitive dependencies are not. The image lab produces NumPy runtime warnings in the current local environment, despite the smoke test completing; their cause has not been established. Do not assert that every numerical boundary is covered by the tests.
