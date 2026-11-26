# Mathematical and computational methodology

## Calculus

For differentiable $f$, the first-order approximation $f(x+h)\approx f(x)+\nabla f(x)^Th$ motivates a step opposite the gradient. The engine implements fixed-step gradient descent and central finite differences directly. A small gradient indicates approximate stationarity, not a global minimum. Numerical Hessians are finite-difference approximations; finite precision and the choice of step affect classification, especially near degeneracy.

## Linear algebra

Matrix multiplication and the 2-by-2 determinant are implemented with explicit arithmetic. NumPy provides eigensystems and singular value decomposition. The rank-$k$ reconstruction retains the first $k$ singular components; factor-storage estimates are theoretical and do not measure a compressed file. The image exercise converts inputs to grayscale.

## Statistics

The regression objective is the mean squared residual. Its gradient is implemented directly; NumPy's `linalg.lstsq` solves the least-squares problem without explicitly forming an inverse and handles rank-deficient designs. The Bayesian update and Bernoulli simulation logic are implemented in the engine, with NumPy generating pseudorandom values. Simulated test outcomes fluctuate and are not a substitute for measured clinical data.

## Validation and limitations

Run `python -m pytest -v` to check the engine against analytical examples and NumPy. The current test suite is a starting point, not exhaustive numerical or UI validation. Simulated examples are labeled in the application. The full pre-reading curriculum, challenge progression, and several case studies remain incomplete; see `PROJECT_STATUS.md`.

## References

- [MIT OpenCourseWare 18.02, Multivariable Calculus](https://ocw.mit.edu/courses/18-02-multivariable-calculus-fall-2007/)
- [MIT OpenCourseWare 18.06, Linear Algebra](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/)
- [MIT OpenCourseWare 18.05, Introduction to Probability and Statistics](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/)
