"""Content and renderer for the first curriculum lesson."""
import numpy as np
import plotly.graph_objects as go
import streamlit as st
from math_engine.calculus import gradient_descent, quadratic, quadratic_grad
from charts import style_chart

def reset_lab():
    st.session_state.lesson_gd_lr = 0.15
    st.session_state.lesson_gd_start = 4.0
    st.session_state.lesson_gd_steps = 8

def render():
    st.markdown("### The idea")
    st.write("Start with a guess. Look at the slope of the loss, then take a small step downhill. Repeat until you are close to a minimum.")
    st.latex(r"\theta_{t+1}=\theta_t-\alpha\nabla J(\theta_t)")
    st.write("Here θ is the parameter vector, J is the objective, ∇J is its gradient, t is the iteration, and α > 0 is the learning rate. In one dimension the gradient is the ordinary derivative.")
    with st.expander("Derivation: from local slope to an update"):
        st.markdown(r"For a differentiable objective, $J(\theta+h)\approx J(\theta)+\nabla J(\theta)^T h$ for small $h$. Under the Euclidean norm, the unit direction opposite the gradient makes this linear approximation decrease fastest. Taking $h=-\alpha\nabla J(\theta)$ gives the update above. This is a local argument; a finite step can increase the actual objective.")
    with st.expander("See worked examples"):
        st.markdown(r"**One step.** For $J(x)=x^2$, $J'(x)=2x$. Starting at $x_0=4$ with $\alpha=0.15$ gives $x_1=4-0.15(8)=2.8$ and $J(x_1)=7.84$.")
        st.markdown(r"**Eight steps.** The update is $x_{t+1}=0.7x_t$. Thus $x_8=4(0.7)^8\approx0.2306$ and $J(x_8)\approx0.0532$.")
        st.markdown(r"**Too large a step.** If $\alpha=1.1$, the multiplier is $-1.2$: the sign alternates and the magnitude grows. For this quadratic, convergence from every starting point requires $0<\alpha<1$.")
    st.markdown("### Try it")
    st.write("Minimize J(x) = x². Change the learning rate to compare steady progress, oscillation, and divergence.")
    st.button("Reset parameters",key="reset_gd_lesson",on_click=reset_lab)
    a,b,c=st.columns(3)
    lr=a.slider("Learning rate (α)",0.01,1.25,0.15,0.01,key="lesson_gd_lr")
    start=b.slider("Starting position",-5.0,5.0,4.0,0.1,key="lesson_gd_start")
    steps=c.slider("Iterations",1,25,8,key="lesson_gd_steps")
    # Use the shared engine and a zero second coordinate, retaining a consistent implementation.
    result=gradient_descent(quadratic,quadratic_grad,np.array([start,0.]),lr,steps,1e-12)
    xs=result.path[:,0]
    m1,m2=st.columns(2); m1.metric("Final parameter",f"{xs[-1]:.4f}"); m2.metric("Final loss",f"{result.values[-1]:.4f}")
    domain=np.linspace(-max(5,abs(start)),max(5,abs(start)),250)
    fig=go.Figure([go.Scatter(x=domain,y=domain**2,name="J(x) = x²",line=dict(color="#8065AC")),go.Scatter(x=xs,y=result.values,mode="lines+markers",name="Iterations",line=dict(color="#315DBA"),marker=dict(size=8))])
    style_chart(fig,"Parameter x","Objective J(x)",height=360)
    st.plotly_chart(fig,use_container_width=True)
    st.caption("Figure: the curve is the objective; connected markers show successive parameter values. Large steps may leave the displayed curve range.")
    st.write(f"After {len(xs)-1} updates, the engine reports: **{result.status}**. A maximum-iteration status does not mean the sequence is divergent.")
    with st.expander("See the Python code"):
        st.code('def gradient_descent_1d(x, learning_rate, steps):\n    history = [x]\n    for _ in range(steps):\n        gradient = 2 * x\n        x = x - learning_rate * gradient\n        history.append(x)\n    return history',language="python")
        st.write("The plot uses MathLab’s multidimensional engine with a zero second coordinate. Floating-point values are approximate.")
    st.markdown("### Check your understanding")
    answer=st.radio("Why subtract the gradient?",["Choose an answer","The gradient is always negative.","It points toward steepest local increase.","It equals the loss function."],key="lesson_gd_check")
    if answer=="It points toward steepest local increase.": st.success("Correct. Its opposite is the steepest local descent direction in the Euclidean norm.")
    elif answer!="Choose an answer": st.info("The gradient describes the direction and rate of local increase. Moving opposite it gives the steepest local decrease under the Euclidean norm.")
    with st.expander("Practice: predict the next step"):
        st.markdown(r"If $x_0=2$ and $\alpha=0.25$, calculate $x_1$. **Hint:** first compute $J'(2)$.")
        if st.button("Show solution",key="lesson_gd_solution"): st.write("J′(2) = 4, so x₁ = 2 − 0.25 × 4 = 1.")
    with st.expander("Applications and limitations"):
        st.write("Gradient-based methods appear in regression and neural networks. A gradient describes local behavior, so a non-convex objective may have multiple stationary points. Constrained problems need a method that enforces their constraints.")
    st.markdown("**Further reading:** [MIT OpenCourseWare: Multivariable Calculus](https://ocw.mit.edu/courses/18-02-multivariable-calculus-fall-2007/). For hands-on multivariable surfaces, use Gradient Descent Arena in the Calculus world.")
    if st.button("Open Gradient Descent Arena",key="lesson_gd_arena"): st.switch_page("pages/1_Calculus.py")
