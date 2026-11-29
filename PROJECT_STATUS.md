# MathLab project status

## Completed
- Dark Streamlit foundation, shared UI, session scoring, and landing page.
- Six initial interactive exercises across calculus, linear algebra, and statistics.
- Testable computation engines plus Pytest coverage.
- A six-track curriculum catalog and an in-progress gradient-descent lesson with a plotted one-dimensional experiment.
- Curriculum-first homepage and sidebar order, with games presented as practice and supporting lesson details in expandable sections.
- Light theme and searchable formula reference; responsive layout and legacy labs require further visual review.
- Searchable lesson index, expanded formulas and glossary, and additional curated calculus and matrix challenges.

## Decisions
- Progress is session-only; no account, database, external service, or secret is required.
- NumPy handles SVD, eigensystems, and stable least squares; the teaching algorithms are explicit where practical.

## Known limitations
- Most curriculum modules and persistent completion tracking are planned; five preliminary prerequisite lessons and session-only review marks exist. See `CURRICULUM_STATUS.md`.
- Reading notes provide a foundation, but do not yet cover every topic or deliver a full lesson and interactive case study for each item in the expanded brief. Energy forecasting, portfolio optimization, and A/B testing are conceptual examples rather than dedicated simulations.
- The games remain curated exercises, with limited progression, worked feedback, and chart annotation. The gradient challenge evaluates the learning rate selected in the experiment on a fixed quadratic.
- Image compression is grayscale for interactive performance.
- The image-compression smoke test has emitted NumPy runtime warnings during SVD reconstruction on the local environment; investigate before claiming comprehensive numerical validation.
- Challenges are curated MVP objectives; persistent difficulty ladders and richer randomized banks are future work.
- Application smoke tests cover page rendering, not every interaction; dependency pins do not lock transitive packages.
- Deployment dependency installation and tests passed in a fresh local Python 3.14 environment; the actual Streamlit Community Cloud build is not yet verified.
- Public deployment, public repository visibility, screenshots, and a clean deployment-platform build have not been verified.
- The light redesign has not been inspected with a browser at desktop, tablet, or mobile widths; before/after screenshots are unavailable. Optional dark mode and the full laboratory and assessment redesign are not yet implemented.
