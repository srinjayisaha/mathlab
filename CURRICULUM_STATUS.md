# Curriculum implementation status

The table records **structured curriculum modules**, not every introductory note already present in the legacy worlds. “In progress” means a partial lesson exists; no module is complete. The registry is the source of truth for available lesson IDs.

| Track | Modules and status |
|---|---|
| Mathematical Foundations | Functions and Graphs; Algebra — **in progress** (introductory lessons with examples, labs and checks). Mathematical Language and Notation; Geometry and Trigonometry; Foundations of Counting — **not started** |
| Calculus and Multivariable Calculus | Differentiation; Integration; Partial Differentiation; Multivariable Optimization — **in progress** (short derivative, integration, partial derivative, gradient and convexity lessons). Single-Variable Calculus Foundations; Single-Variable Optimization; Sequences and Series; Introduction to Multivariable Functions; Constrained Optimization; Multiple Integration; Vector Calculus; Advanced Calculus for Machine Learning — **not started** |
| Linear Algebra | Vector Foundations and Matrices — **in progress** (one introductory lesson each). Systems of Linear Equations; Determinants and Transformations; Vector Spaces; Orthogonality and Least Squares; Eigenvalues and Eigenvectors; Advanced Matrix Properties; Singular Value Decomposition; Linear Algebra for Data Science — **not started** |
| Probability and Statistics | Probability Foundations, Random Variables, Sampling and Limit Theorems, and Bayesian Statistics — **in progress** (introductory lessons and simulations). Descriptive Statistics; Probability Distributions; Statistical Estimation; Hypothesis Testing; Regression and Statistical Modeling; Resampling and Simulation; Experimental Design and Causal Inference; Time Series and Stochastic Processes; Multivariate Statistics and Information Theory — **not started** |
| Computational and Numerical Mathematics | Numerical Computing — **not started**. Numerical Methods — **in progress** (numerical differentiation). Optimization Algorithms — **in progress** (gradient descent: theory, examples, lab, exercises, prerequisite links and numerical checks implemented; full assessment and independent review pending). |
| Mathematical Foundations of Data Science | Linear Regression from Three Perspectives — **in progress** (introductory least-squares lesson). Mathematical Foundations of Machine Learning; Mathematical Foundations of Unsupervised Learning; Mathematical Foundations of Neural Networks — **not started** |

## Next batches

1. Expand the foundational lessons with deeper assessments, verify every example independently, and implement remaining prerequisite paths.
2. Extend assessment and navigation, and decide whether durable progress is needed; review marks currently live only in Streamlit session state.
3. Expand and validate existing game content and link it to registry lessons.
4. Capture real screenshots, address the existing image-compression numerical warnings, and test a clean deployment environment.
