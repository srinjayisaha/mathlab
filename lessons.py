"""Short prerequisite lessons, independent of the game implementations."""
import streamlit as st

REFERENCES = {
    "calculus": ("MIT 18.02: Multivariable Calculus", "https://ocw.mit.edu/courses/18-02-multivariable-calculus-fall-2007/"),
    "linear": ("MIT 18.06: Linear Algebra", "https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/"),
    "statistics": ("MIT 18.05: Probability and Statistics", "https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/"),
}

# Each lesson builds on the preceding entry. Examples describe models, not observed datasets.
LESSONS = {
"calculus": [
    ("functions", "1. Functions and rates of change", "Essential", r"""
**Definition.** A function assigns an output to each allowed input. Its domain is the set of allowed inputs; its range is the set of outputs attained.

**Intuition.** Think of $f(x)$ as a cost at production level $x$. Its derivative measures the instantaneous rate at which cost changes.

**Notation and example.** If $f(x)=x^2$ and $x\geq0$, then $f'(x)=2x$. At $x=3$, the cost is $9$ and its local rate of change is $6$ units of cost per unit of $x$.

**Watch out.** A derivative is a local rate, not generally the change over a whole unit. The domain can restrict the range.

**Next.** Partial derivatives extend this idea to models with several inputs, such as a loss depending on many model parameters.
""", "What is the derivative of x² at x = 3?", ["6", "9", "3"], "The derivative is 2x, so at x = 3 it is 6."),
    ("gradient", "2. Partial derivatives and gradients", "Essential", r"""
**Definition.** A partial derivative changes one input while the others are held fixed. The gradient collects these rates in a vector.

**Intuition.** On a contour map, the gradient points toward the steepest local rise when distance is measured with the Euclidean norm.

**Example.** For $f(x,y)=x^2+2y^2$, $\nabla f=(2x,4y)$. At $(1,2)$ it is $(2,8)$: the local rate in the positive $y$ direction is 8.

**Watch out.** The gradient describes local behavior, not a guaranteed route to the global minimum. A contour connects inputs with the same function value.

**Next.** Gradient descent uses the negative gradient to adjust model parameters and reduce a loss.
""", "What is the gradient at (1, 2) in the example?", ["(2, 8)", "(1, 4)", "(2, 4)"], "Differentiate first: (2x, 4y), then substitute (1, 2)."),
    ("hessian", "3. Stationary points and curvature", "Essential", r"""
**Definition.** A stationary point satisfies $\nabla f=0$. The Hessian is the matrix of second partial derivatives; it describes local curvature.

**Example.** For $f=x^2-y^2$, the origin is stationary and $H=\begin{bmatrix}2&0\\0&-2\end{bmatrix}$. Moving along $x$ raises $f$; moving along $y$ lowers it. The origin is a saddle.

**Watch out.** A stationary point need not be a minimum. A Hessian with a zero eigenvalue makes the second derivative test inconclusive.

**Next.** Curvature helps explain why optimization can zigzag on a narrow loss surface. It also helps classify parameter estimates in models.
""", "What is the origin for x² − y²?", ["A saddle", "A local minimum", "A local maximum"], "The Hessian has both positive and negative eigenvalues."),
    ("optimization", "4. Taylor approximation and optimization", "Optional advanced", r"""
For small $h$, differentiability gives $f(x+h)\approx f(x)+\nabla f(x)^Th$. By Cauchy–Schwarz, the negative gradient gives the greatest predicted decrease among unit Euclidean directions. Gradient descent chooses $h=-\alpha\nabla f$.

For $f(x)=x^2$, $x_{t+1}=(1-2\alpha)x_t$: convergence requires $0<\alpha<1$. At $\alpha=1$ the iterates oscillate. A different surface can require a different step size.

**Application.** Training a model minimizes a loss, often approximately. Constrained portfolio optimization also restricts feasible weights; unconstrained gradient descent alone does not enforce those constraints.
""", "For x², what happens at learning rate 1?", ["The iterates oscillate", "They always reach zero in one step", "They always converge"], "The update becomes xₜ₊₁ = −xₜ, so a nonzero start alternates sign."),
],
"linear": [
    ("vectors", "1. Vectors and basis directions", "Essential", r"""
**Definition.** A vector is an ordered list of numbers; a scalar scales it. A linear combination adds scaled vectors.

**Intuition.** The standard basis vectors are coordinate directions. Their coefficients tell us how far to move in each direction.

**Example.** $(2,3)=2(1,0)+3(0,1)$. A dataset row can similarly represent two features, such as floor area and age.

**Watch out.** A list is not automatically a basis: a basis must be linearly independent and span the space.

**Next.** A matrix is determined by what it does to basis vectors.
""", "What is 2(1,0) + 3(0,1)?", ["(2, 3)", "(3, 2)", "(5, 5)"], "Add corresponding components: (2,0) + (0,3) = (2,3)."),
    ("matrices", "2. Matrices and determinants", "Essential", r"""
**Definition.** A matrix maps an input vector to a linear combination of its columns: $Ax=x_1a_1+x_2a_2$.

**Example.** For $A=\operatorname{diag}(2,3)$, $A(1,1)=(2,3)$ and $\det A=6$. A unit square becomes a rectangle of area 6.

**Watch out.** The determinant is *signed* area scaling; a negative sign reverses orientation. Zero determinant means the transformation collapses a dimension and has no inverse.

**Next.** Transformations are used in feature representations; their rank tells us how many independent output directions remain.
""", "What is the area scaling for diag(2, 3)?", ["6", "5", "1"], "The determinant is 2 × 3 = 6."),
    ("projection", "3. Dot products and projections", "Essential", r"""
**Definition.** The dot product measures alignment: $u^Tv=\sum_i u_iv_i$. Orthogonal vectors have dot product zero.

**Example.** Project $v=(2,0)$ onto $u=(1,1)$: $(u^Tv/u^Tu)u=(2/2)(1,1)=(1,1)$. The residual $(1,-1)$ is orthogonal to $u$.

**Watch out.** The projection formula requires $u\ne0$. Orthogonality does not by itself imply statistical independence.

**Next.** Least-squares regression projects observations onto a space of possible predictions.
""", "What is the residual in the example?", ["(1, −1)", "(1, 1)", "(2, 0)"], "Subtract the projection: (2,0) − (1,1) = (1,−1)."),
    ("svd", "4. Rank and singular values", "Optional advanced", r"""
**Definition.** Rank counts independent columns. The SVD $A=U\Sigma V^T$ describes orthogonal input and output directions and their nonnegative stretch factors.

**Example.** $A=\operatorname{diag}(3,1)$ has singular values 3 and 1. Retaining only the first gives $\operatorname{diag}(3,0)$, a rank-one approximation with squared Frobenius error $1$.

**Watch out.** Singular values are not generally eigenvalues. Retaining more squared singular-value energy does not guarantee that task-relevant information is preserved.

**Next.** Low-rank approximation compresses images; centered-data SVD also underlies PCA.
""", "What is the rank after retaining only the first nonzero singular value?", ["1", "2", "0"], "One retained nonzero singular value gives a rank-one approximation."),
],
"statistics": [
    ("variation", "1. Samples, means and variance", "Essential", r"""
**Definition.** A population is the group of interest; a sample is the observed subset. The sample mean is $\bar x=\sum_{i=1}^n x_i/n$.

**Example.** For observations 2, 4 and 6, $\bar x=4$. Their squared deviations sum to 8, so the sample variance is $8/(3-1)=4$ and sample standard deviation is 2.

**Watch out.** A sample mean can differ from its population counterpart. A small or biased sample may be unrepresentative.

**Next.** Variability in samples matters when interpreting regression residuals and estimates.
""", "What is the sample mean of 2, 4 and 6?", ["4", "3", "6"], "The sum is 12; dividing by the three observations gives 4."),
    ("probability", "2. Events and conditional probability", "Essential", r"""
**Definition.** An event is a set of outcomes. Conditional probability is $P(A\mid B)=P(A\cap B)/P(B)$ when $P(B)>0$.

**Example.** In a fictional group of 100 people, 20 have a condition and 15 of those test positive. The sensitivity $P(+\mid H)=15/20=75\%$.

**Watch out.** $P(+\mid H)$ and $P(H\mid +)$ answer different questions. Independent events satisfy $P(A\cap B)=P(A)P(B)$; independence is a model assumption.

**Next.** Bayes' theorem reverses the conditioning using a prior and the total probability of the evidence.
""", "What is P(positive | condition) in the example?", ["75%", "15%", "20%"], "Of the 20 people with the condition, 15 test positive: 15/20 = 75%."),
    ("bayes", "3. Bayes and base rates", "Essential", r"""
**Definition.** Bayes' theorem updates a prior: $P(H\mid +)=P(+\mid H)P(H)/P(+)$. The likelihood is $P(+\mid H)$; the posterior is $P(H\mid +)$.

**Example.** In a fictional population of 10,000, prevalence 1%, sensitivity 90%, and specificity 95% imply 90 true positives and 495 false positives. The posterior is $90/(90+495)\approx15.4\%$.

**Watch out.** These are expected counts under the model, not actual observations. A high sensitivity alone does not determine the posterior.

**Next.** Bayesian classification combines prior probabilities with evidence; repeated evidence requires a joint model or justified conditional independence.
""", "Approximately what fraction of positive results are true positives?", ["15.4%", "90%", "95%"], "There are 90 expected true positives among 585 expected positives: 90/585 ≈ 15.4%."),
    ("inference", "4. Sampling and inference", "Optional advanced", r"""
An estimator varies across repeated samples. Its standard error describes that sampling variability. A 95% confidence procedure covers the fixed parameter in 95% of repeated samples under its assumptions.

**Example.** If a sample mean has standard error 2 and a normal approximation is justified, an approximate 95% interval is $\bar x\pm1.96(2)$, or $\bar x\pm3.92$.

**Watch out.** A p-value is computed under a null model; it is not the probability that the null hypothesis is true. Correlation does not establish causation.

**Next.** In regression, inference requires assumptions about sampling and errors beyond computing a least-squares fit.
""", "What is the approximate 95% margin when the standard error is 2?", ["3.92", "2", "1.96"], "Multiply the standard error by 1.96: 2 × 1.96 = 3.92."),
],
}

def curriculum(subject):
    st.markdown("## Before you begin")
    st.caption("Follow the numbered lessons in order, or go straight to an experiment. Advanced reading is optional.")
    for slug, title, level, body, question, choices, feedback in LESSONS[subject]:
        st.markdown(f'<span id="lesson-{slug}"></span>', unsafe_allow_html=True)
        with st.expander(f"{title} · {level}"):
            st.markdown(body)
            answer = st.radio(f"Knowledge check: {question}", ["Choose an answer"] + choices, key=f"check-{subject}-{slug}")
            if answer != "Choose an answer":
                if answer == choices[0]: st.success(f"Correct. {feedback}")
                else: st.info(f"Not quite. {feedback}")
            title_ref, url = REFERENCES[subject]
            st.markdown(f"Further reading: [{title_ref}]({url}).")
    with st.expander("Computational foundations · Optional advanced"):
        st.markdown(r"""A numerical answer is an approximation: floating-point arithmetic stores finitely many digits. For example, a central difference $(f(x+h)-f(x-h))/(2h)$ estimates a derivative; making $h$ extremely small can amplify rounding error. An iterative algorithm repeats updates until a stopping rule or iteration limit is met; stopping does not prove global optimality. A random seed makes a simulation reproducible, but it does not make a finite simulation equal its theoretical expectation.

**Knowledge check:** Does a fixed random seed make a Monte Carlo estimate exact? No. It reproduces the same simulated sample, including its sampling error.""")
    st.divider()
