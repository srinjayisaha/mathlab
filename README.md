# MathLab

**Mathematics, beyond the textbook.** An interactive Streamlit portfolio project for learning data-science mathematics through simulations, visualizations, and scored challenges.

## Games

- Calculus: Gradient Descent Arena; Critical Point Detective
- Linear algebra: Matrix Morph; Image Compression Lab
- Statistics: Regression Master; Bayesian Detective

The interface records score and completions only for the active browser session.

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

Push to GitHub, create a Streamlit Community Cloud app targeting `app.py`, and use `requirements.txt`. No credentials, paid APIs, or absolute local paths are needed.

## Study guide and limitations

For interviews, understand analytical versus numerical gradients, learning-rate instability, Hessian definiteness, determinant/eigenvalues/SVD, stable least-squares solving, MSE gradients, and Bayes/base-rate neglect. The image lab uses grayscale and theoretical factor storage rather than a real file-size guarantee; future work includes RGB support, richer randomized challenges, persistent profiles, and UI tests.

## Development and attribution

This project was developed with AI assistance for code, explanations, and documentation. The project owner should review and validate changes before relying on or presenting them. See [methodology and references](docs/methodology.md), [project status](PROJECT_STATUS.md), and [changelog](CHANGELOG.md) for scope and limitations.
