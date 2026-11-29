import streamlit as st
import numpy as np
import plotly.graph_objects as go
from ui import setup

setup()
st.caption("Choose a world below or use the sidebar. Each world includes optional foundations, experiments, and challenges.")
if st.button("Browse the curriculum", key="home_curriculum"):
    st.switch_page("pages/4_Curriculum.py")
st.markdown("<div class='hero'><div class='eyebrow'>MATHLAB / COMPUTATIONAL LEARNING</div><h1>Mathematics,<br>beyond the textbook.</h1><p class='muted'>Explore the mathematical foundations of data science through interactive challenges, computational experiments, and visual simulations.</p></div>", unsafe_allow_html=True)
columns = st.columns(3)
for col, label, value in zip(columns, ("TOTAL POINTS", "COMPLETED CHALLENGES", "SESSION PROGRESS"), (st.session_state.points, len(st.session_state.completed), f"{len(st.session_state.completed) / 6:.0%}")):
    col.markdown(f"<div class='card'><span class='muted'>{label}</span><div class='metric'>{value}</div></div>", unsafe_allow_html=True)
st.caption("Progress is stored for this browser session and may reset when the session ends.")
columns = st.columns(3)
worlds = [("01", "Multivariable Calculus", "Gradients, Hessians, and numerical optimization", "1_Calculus"), ("02", "Linear Algebra", "Transformations, determinants, and compression", "2_Linear_Algebra"), ("03", "Statistics & Probability", "Regression, inference, and uncertainty", "3_Statistics")]
grid = np.linspace(-2, 2, 50)
X, Y = np.meshgrid(grid, grid)
for col, (number, title, description, page), Z in zip(columns, worlds, (np.sin(X*Y), X**2-Y**2, np.exp(-(X**2+Y**2)))):
    with col:
        fig = go.Figure(go.Contour(z=Z, x=grid, y=grid, colorscale="Viridis", showscale=False))
        fig.update_layout(height=180, margin=dict(l=0,r=0,t=0,b=0), paper_bgcolor="#1E293B", plot_bgcolor="#1E293B", xaxis_visible=False, yaxis_visible=False)
        st.plotly_chart(fig, use_container_width=True, key=f"home-{number}")
        st.markdown(f"<div class='card'><div class='eyebrow'>WORLD {number}</div><h3>{title}</h3><p class='muted'>{description}</p></div>", unsafe_allow_html=True)
        if st.button("Enter world", key=f"world-{number}"):
            st.switch_page(f"pages/{page}.py")
st.markdown("---")
st.markdown("## Three ways to look at a problem")
st.write("Calculus describes change. Linear algebra describes structure and transformations. Probability and statistics help us reason from uncertain or incomplete information. Together, they give us a language for building and evaluating data-driven models.")

st.markdown("### 01 / Multivariable calculus")
st.write("A model often depends on many variables at once. A partial derivative measures how a function changes as one variable changes; the gradient collects those rates into a vector pointing in the direction of steepest increase.")
st.latex(r"\nabla f(x,y)=\begin{bmatrix}\partial f/\partial x\\\partial f/\partial y\end{bmatrix}")
st.write("The Hessian describes local curvature. Optimization methods use this information, or repeated gradient steps, to search for parameters that reduce a loss. In the calculus world, try changing a learning rate and watch the path across a surface.")
if st.button("Explore calculus", key="go_calculus"): st.switch_page("pages/1_Calculus.py")

st.markdown("---")
st.markdown("### 02 / Linear algebra")
st.write("Vectors represent quantities such as observations and model parameters. Matrices transform vectors, solve systems of equations, and organize datasets. The determinant of a 2 × 2 transformation describes its signed area scaling; a zero determinant means information has been collapsed.")
st.latex(r"A\mathbf{x}=\begin{bmatrix}a&b\\c&d\end{bmatrix}\begin{bmatrix}x\\y\end{bmatrix}")
st.write("Eigenvectors identify directions preserved by a transformation, while singular value decomposition breaks a matrix into simpler components. Experiment with transformations and low-rank image approximations in the linear algebra world.")
if st.button("Explore linear algebra", key="go_linear"): st.switch_page("pages/2_Linear_Algebra.py")

st.markdown("---")
st.markdown("### 03 / Statistics and probability")
st.write("Probability describes uncertainty in a model; statistics uses observed data to estimate quantities and assess evidence. Regression relates predictors to an outcome, and residuals show the differences between observations and predictions.")
st.latex(r"P(H\mid E)=\frac{P(E\mid H)P(H)}{P(E)}")
st.write("Bayes’ theorem updates a prior belief in light of evidence. The base rate matters: even a fairly accurate test can produce many false positives when the condition is rare. Explore both fitting and updating in the statistics world.")
if st.button("Explore statistics", key="go_statistics"): st.switch_page("pages/3_Statistics.py")

st.markdown("---")
st.markdown("## Where the Mathematics Comes Together")
st.write("Consider predicting an outcome from measured features. Statistics specifies a model and its errors; linear algebra collects observations into a design matrix X; calculus differentiates the loss; numerical optimization searches for coefficients; inference describes uncertainty under assumptions about sampling and errors.")
st.graphviz_chart('digraph { rankdir=LR; "Vectors and projections" -> "Least squares"; "Derivatives" -> "Gradient descent"; "Probability models" -> "Inference"; "Least squares" -> "Regression"; "Gradient descent" -> "Regression"; "Inference" -> "Regression"; "Regression" -> "Data science"; }')
with st.expander("Four views of the same regression problem"):
    st.markdown(r"""**Projection:** $X\hat\beta$ is the orthogonal projection of $y$ onto the column space of $X$; the residual is orthogonal to that space.

**Least squares:** minimize $\|y-X\beta\|^2$. The normal equations are $X^T X\hat\beta=X^T y$. A rank-deficient design can have multiple coefficient solutions even though the fitted projection is unique.

**Gradient descent:** repeatedly move against $2X^T(X\beta-y)$. With an appropriate step size it approaches a least-squares solution; the path and rate depend on scaling and curvature.

**Maximum likelihood:** independent Gaussian errors with common variance yield the same coefficient estimate as least squares. This is a model-based interpretation, not a condition needed to compute least squares. Inference requires additional assumptions and careful treatment of dependence and uncertainty.""")
with st.expander("Applications and limitations"):
    st.write("Portfolio allocation uses expected returns and covariance to describe a risk–return tradeoff under budget constraints; estimates and risk models can fail when markets change. Energy forecasting can fit a trend to synthetic prices and simulate uncertainty, but extrapolation and volatility shifts make such forecasts fragile. Image compression trades rank against reconstruction error. A simulated A/B experiment illustrates sampling variation and power, but randomization and measurement quality determine whether conclusions apply. The medical screening experiment uses fictional rates to expose base-rate effects.")
st.markdown("---")
st.markdown("### Your session")
a,b=st.columns(2)
a.metric("Challenges completed",len(st.session_state.completed))
b.metric("Points earned",st.session_state.points)
st.caption("Progress is kept for this session and may reset when it ends.")
st.markdown("### About MathLab")
st.write("MathLab is a computational mathematics project built with Python and Streamlit. Its exercises connect mathematical definitions to numerical experiments; the calculations are kept in a separate, tested engine.")
st.markdown("[View the GitHub repository](https://github.com/srinjayisaha/mathlab) · The repository is currently private; access is limited to authorized viewers.")
