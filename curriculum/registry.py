"""Curriculum catalog: planned modules are explicitly distinct from lessons."""
from dataclasses import dataclass
from typing import Tuple

@dataclass(frozen=True)
class Lesson:
    id: str
    subject: str
    module: str
    title: str
    difficulty: str
    prerequisites: Tuple[str, ...]
    objectives: Tuple[str, ...]
    minutes: str
    status: str
    content_id: str

TRACKS = {
    "Mathematical Foundations": ("Mathematical Language and Notation", "Algebra", "Functions and Graphs", "Geometry and Trigonometry", "Foundations of Counting"),
    "Calculus and Multivariable Calculus": ("Single-Variable Calculus Foundations", "Differentiation", "Single-Variable Optimization", "Integration", "Sequences and Series", "Introduction to Multivariable Functions", "Partial Differentiation", "Multivariable Optimization", "Constrained Optimization", "Multiple Integration", "Vector Calculus", "Advanced Calculus for Machine Learning"),
    "Linear Algebra": ("Vector Foundations", "Matrices", "Systems of Linear Equations", "Determinants and Transformations", "Vector Spaces", "Orthogonality and Least Squares", "Eigenvalues and Eigenvectors", "Advanced Matrix Properties", "Singular Value Decomposition", "Linear Algebra for Data Science"),
    "Probability and Statistics": ("Descriptive Statistics", "Probability Foundations", "Random Variables", "Probability Distributions", "Sampling and Limit Theorems", "Statistical Estimation", "Hypothesis Testing", "Regression and Statistical Modeling", "Bayesian Statistics", "Resampling and Simulation", "Experimental Design and Causal Inference", "Time Series and Stochastic Processes", "Multivariate Statistics and Information Theory"),
    "Computational and Numerical Mathematics": ("Numerical Computing", "Numerical Methods", "Optimization Algorithms"),
    "Mathematical Foundations of Data Science": ("Linear Regression from Three Perspectives", "Mathematical Foundations of Machine Learning", "Mathematical Foundations of Unsupervised Learning", "Mathematical Foundations of Neural Networks"),
}

LESSONS = (
    Lesson("functions", "Mathematical Foundations", "Functions and Graphs", "Functions and Graphs", "Beginner", (), ("Interpret inputs, outputs, domains, and ranges",), "10–15 min", "In progress", "functions"),
    Lesson("derivatives", "Calculus and Multivariable Calculus", "Differentiation", "Derivatives and Local Change", "Beginner", ("functions",), ("Interpret a derivative as a local rate",), "10–15 min", "In progress", "derivatives"),
    Lesson("partial-derivatives", "Calculus and Multivariable Calculus", "Partial Differentiation", "Partial Derivatives", "Beginner", ("derivatives",), ("Calculate a partial derivative while holding other inputs fixed",), "10–15 min", "In progress", "partial-derivatives"),
    Lesson("gradients", "Calculus and Multivariable Calculus", "Partial Differentiation", "Gradients and Directional Change", "Intermediate", ("partial-derivatives",), ("Interpret the gradient and directional derivatives",), "15–20 min", "In progress", "gradients"),
    Lesson("convexity", "Calculus and Multivariable Calculus", "Multivariable Optimization", "Convexity and Minima", "Intermediate", ("derivatives",), ("Distinguish local and global minima",), "10–15 min", "In progress", "convexity"),
    Lesson("gradient-descent", "Computational and Numerical Mathematics", "Optimization Algorithms", "Gradient Descent", "Intermediate", ("functions", "derivatives", "partial-derivatives", "gradients", "convexity"), ("Derive the update from local slope", "Predict the effect of learning rate", "Interpret convergence and divergence"), "25–35 min", "In progress", "gradient_descent"),
    Lesson("vectors", "Linear Algebra", "Vector Foundations", "Vectors and Linear Combinations", "Beginner", (), ("Express a vector as a combination of basis vectors",), "10–15 min", "In progress", "vectors"),
    Lesson("matrices", "Linear Algebra", "Matrices", "Matrices as Transformations", "Beginner", ("vectors",), ("Interpret matrix columns as transformed basis vectors",), "15–20 min", "In progress", "matrices"),
    Lesson("conditional-probability", "Probability and Statistics", "Probability Foundations", "Conditional Probability", "Beginner", (), ("Compute a probability conditioned on observed evidence",), "10–15 min", "In progress", "conditional-probability"),
    Lesson("bayes", "Probability and Statistics", "Bayesian Statistics", "Bayes and Base Rates", "Intermediate", ("conditional-probability",), ("Update a prior using likelihoods and evidence",), "15–20 min", "In progress", "bayes"),
    Lesson("random-variables", "Probability and Statistics", "Random Variables", "Random Variables and Expectation", "Beginner", ("conditional-probability",), ("Calculate the expectation and variance of a Bernoulli variable",), "15–20 min", "In progress", "random-variables"),
    Lesson("sampling", "Probability and Statistics", "Sampling and Limit Theorems", "Sampling Distributions", "Intermediate", ("random-variables",), ("Distinguish a population distribution from a sampling distribution",), "15–20 min", "In progress", "sampling"),
    Lesson("least-squares", "Mathematical Foundations of Data Science", "Linear Regression from Three Perspectives", "Least Squares and Projection", "Intermediate", ("matrices", "derivatives"), ("Connect residuals, projection and least-squares optimization",), "20–25 min", "In progress", "least-squares"),
    Lesson("linear-equations", "Mathematical Foundations", "Algebra", "Linear Equations", "Beginner", (), ("Solve a linear equation and interpret its solution",), "10–15 min", "In progress", "linear-equations"),
    Lesson("integrals", "Calculus and Multivariable Calculus", "Integration", "Area and Definite Integrals", "Beginner", ("functions",), ("Interpret a definite integral as signed accumulation",), "15–20 min", "In progress", "integrals"),
    Lesson("finite-differences", "Computational and Numerical Mathematics", "Numerical Methods", "Numerical Differentiation", "Intermediate", ("derivatives",), ("Estimate derivatives with central differences and recognize rounding error",), "15–20 min", "In progress", "finite-differences"),
)

def validate_registry(lessons=LESSONS):
    """Reject duplicate IDs, missing prerequisites, invalid modules and cycles."""
    by_id = {lesson.id: lesson for lesson in lessons}
    if len(by_id) != len(lessons): raise ValueError("duplicate lesson ID")
    for lesson in lessons:
        if lesson.subject not in TRACKS or lesson.module not in TRACKS[lesson.subject]: raise ValueError("unknown module")
        if any(p not in by_id for p in lesson.prerequisites): raise ValueError("missing prerequisite")
    visiting, done = set(), set()
    def visit(key):
        if key in visiting: raise ValueError("cyclic prerequisites")
        if key in done: return
        visiting.add(key)
        for dep in by_id[key].prerequisites: visit(dep)
        visiting.remove(key); done.add(key)
    for key in by_id: visit(key)
    return True
