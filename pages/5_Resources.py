"""A concise reference for concepts implemented elsewhere in MathLab."""
import streamlit as st
from ui import setup

setup("MathLab · Resources")
st.caption("MathLab / Resources")
st.title("Formula library & glossary")
st.write("A quick reference for selected ideas used in the lessons and labs. Use the curriculum for the definitions and assumptions behind each formula.")
query=st.text_input("Search formulas and terms",placeholder="For example: gradient, determinant, Bayes")
items=[("Gradient descent",r"\theta_{t+1}=\theta_t-\alpha\nabla J(\theta_t)","The gradient gives local change; α is the learning rate."),
       ("2×2 determinant",r"\det A=ad-bc", "For A = [[a,b],[c,d]], this is the signed area scaling factor."),
       ("Mean squared error",r"\mathrm{MSE}=\frac{1}{n}\sum_{i=1}^{n}(y_i-\hat y_i)^2", "The mean of squared differences between observed and predicted values."),
       ("Bayes' theorem",r"P(H\mid E)=\frac{P(E\mid H)P(H)}{P(E)}", "Updates a prior P(H) when evidence E has positive probability."),
       ("Rank-k SVD",r"A_k=U_k\Sigma_k V_k^T", "A low-rank approximation built from the leading singular components.")]
shown=0
for title,formula,description in items:
    if query.lower() not in (title+" "+description).lower(): continue
    shown+=1
    st.markdown(f"### {title}"); st.latex(formula); st.write(description); st.divider()
if not shown: st.info("No matching terms. Try a broader search.")
st.markdown("## References")
st.markdown("[MIT 18.01: Single Variable Calculus](https://ocw.mit.edu/courses/18-01-single-variable-calculus-fall-2006/) · [MIT 18.02: Multivariable Calculus](https://ocw.mit.edu/courses/18-02-multivariable-calculus-fall-2007/) · [MIT 18.06: Linear Algebra](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/) · [MIT 18.05: Probability and Statistics](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/)")
