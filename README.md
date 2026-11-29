# MathLab

**Mathematics, beyond the textbook.** An interactive Streamlit portfolio project for learning data-science mathematics through simulations, visualizations, and scored challenges.

## Games

- Calculus: Gradient Descent Arena; Critical Point Detective
- Linear algebra: Matrix Morph; Image Compression Lab
- Statistics: Regression Master; Bayesian Detective

The interface records score and completions only for the active browser session.

## Curriculum

The light academic interface leads with a recommended first lesson, mathematical illustrations, subject choices, and practice labs. The homepage contour path is illustrative, not a computed optimization run. The lesson index searches the available lessons and lists planned modules separately; the resources page includes a searchable formula library and glossary. Thirteen in-progress lessons provide examples, interactive plots, and knowledge checks; optional details are expandable. Direct prerequisite and previous/next links are available; optional review marks last only for the current session. Most of the wider curriculum remains planned. Existing introductory notes and games remain available in the three worlds. See [the full roadmap](CURRICULUM.md) and [module coverage](CURRICULUM_STATUS.md) for the distinction between existing and planned content.

The metadata and prerequisite checks live in `curriculum/registry.py`; reusable rendering and content live separately from the Streamlit entry point and numerical engine. No screenshots are presented as actual until captured from the running app.

**Live app:** not deployed yet. **Repository:** https://github.com/srinjayisaha/mathlab (currently private; a reader without access cannot view it). No screenshot is included until one is captured from the actual running application.

## Architecture and methods

Each world begins with expandable reading notes in `lessons.py`; the exercises below them let readers investigate selected ideas. The homepage connects regression to projection, optimization, and Gaussian maximum likelihood. The application uses synthetic examples, not real financial or clinical datasets. Further reading links point to MIT OpenCourseWare course materials.

`math_engine/` contains independently tested numerical calculations. `pages/` renders the Streamlit worlds and `ui.py` provides common styling and score bookkeeping. NumPy handles advanced numerical routines (SVD, eigensystems, and stable least squares); fixed-step gradient descent, finite differences, matrix multiplication, determinant, regression gradients, Bayes updates, and simulations are transparent implementations.

Gradient descent uses \(x_{t+1}=x_t-\alpha\nabla f(x_t)\), with explicit instability checks. Critical-point classification first checks stationarity and then uses Hessian eigenvalue signs; a degenerate Hessian remains inconclusive. Matrix determinant is signed area scaling; rank-k SVD approximation retains leading singular directions, relating to PCA. OLS minimizes MSE and uses `lstsq` rather than explicitly inverting \(X^TX\), which requires full rank. Bayesian exercises emphasize base rates, sensitivity, specificity, and conditional assumptions.

## Install and run

The pinned direct dependencies have been tested locally with Python 3.9.6. Transitive dependencies are resolved by pip, so this is not a complete lockfile; verify a fresh installation on your target platform.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m streamlit run app.py
python -m pytest -v
```

## Deployment

After approving a push, use [Streamlit Community Cloud](https://share.streamlit.io/) to create an app from repository `srinjayisaha/mathlab`, branch `main`, and entry point `app.py`. Select a supported Python version compatible with the pinned packages and verify a fresh build. The repository's `requirements.txt` supplies Python dependencies; no application secrets or paid APIs are needed. An app deployed from a private repository is private by default; its sharing settings can be changed separately to make the app public. Do not change either visibility setting until ready. Open the resulting URL in a signed-out browser to verify public access and test each exercise. See the [deployment](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy), [dependencies](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/app-dependencies), and [sharing](https://docs.streamlit.io/deploy/streamlit-community-cloud/share-your-app) documentation.

## Study guide and limitations

For interviews, understand analytical versus numerical gradients, learning-rate instability, Hessian definiteness, determinant/eigenvalues/SVD, stable least-squares solving, MSE gradients, and Bayes/base-rate neglect. The image lab uses grayscale and theoretical factor storage rather than a real file-size guarantee; future work includes RGB support, richer randomized challenges, persistent profiles, and deeper UI tests. The light redesign still needs visual checks at desktop and mobile widths; screenshots and optional dark mode are not yet available.

## Development and attribution

This project was developed with AI assistance for code, explanations, and documentation. The project owner should review and validate changes before relying on or presenting them. See [methodology and references](docs/methodology.md), [project status](PROJECT_STATUS.md), and [changelog](CHANGELOG.md) for scope and limitations.

The project owner supplied the project direction and requirements; AI tools assisted with implementation, content, and revisions. This record does not assert independent authorship of generated code or claim a level of mathematical understanding. The owner should be prepared to explain, test, and critique the methods personally.

## Data and interpretation

Regression data are generated with a fixed pseudorandom seed, with configurable noise. The image lab uses an internally generated grayscale sample or a user-uploaded PNG/JPEG, resized to 220 × 160 pixels and converted to grayscale. The Bayesian example simulates fictional test outcomes; it is not a clinical dataset. A fitted line and simulated posterior illustrate a model, not measured real-world outcomes. See [the audit](docs/audit.md) for prioritized remaining work.
