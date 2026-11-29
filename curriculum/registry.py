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
    Lesson("gradient-descent", "Computational and Numerical Mathematics", "Optimization Algorithms", "Gradient Descent", "Intermediate", (), ("Derive the update from local slope", "Predict the effect of learning rate", "Interpret convergence and divergence"), "25–35 min", "In progress", "gradient_descent"),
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
