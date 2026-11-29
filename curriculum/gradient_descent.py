"""Content and renderer for the first curriculum lesson."""
import numpy as np
import plotly.graph_objects as go
import streamlit as st
from math_engine.calculus import gradient_descent, quadratic, quadratic_grad

def render():
    st.caption("MathLab / Computational Mathematics / Optimization Algorithms")
    st.title("Gradient Descent")
    st.caption("Intermediate · 25–35 min · Prerequisites: functions, derivatives, partial derivatives, gradients, convexity")
    st.write("**Learning objective:** Use local derivatives to understand an iterative search for a minimum, and recognize when its step size fails.")
    st.markdown("### Why take steps?")
    st.write("Imagine fitting a model with many parameters. If solving for the best parameters directly is impractical, we can repeatedly adjust a current estimate using the slope of its loss. A loss measures how poorly a model fits; smaller values are preferred.")
    st.latex(r"\theta_{t+1}=\theta_t-\alpha\nabla J(\theta_t)")
    st.write("Here θ is the parameter vector, J is the objective, ∇J is its gradient, t is the iteration, and α > 0 is the learning rate. In one dimension the gradient is the ordinary derivative.")
    with st.expander("Derivation: from local slope to an update"):
        st.markdown(r"For a differentiable objective, $J(\theta+h)\approx J(\theta)+\nabla J(\theta)^T h$ for small $h$. Under the Euclidean norm, the unit direction opposite the gradient makes this linear approximation decrease fastest. Taking $h=-\alpha\nabla J(\theta)$ gives the update above. This is a local argument; a finite step can increase the actual objective.")
    st.markdown("### Worked examples")
    st.markdown(r"**Starting with one step.** For $J(x)=x^2$, $J'(x)=2x$. Starting at $x_0=4$ with $\alpha=0.15$ gives $x_1=4-0.15(8)=2.8$ and $J(x_1)=7.84$.")
    st.markdown(r"**Repeated steps.** The update is $x_{t+1}=(1-2\alpha)x_t=0.7x_t$. Thus $x_8=4(0.7)^8\approx0.2306$ and $J(x_8)\approx0.0532$.")
    st.markdown(r"**A step that fails.** If $\alpha=1.1$, the multiplier is $-1.2$. The sign alternates and the magnitude grows. For this particular quadratic, convergence from every starting point requires $0<\alpha<1$.")
    st.markdown("### Interactive laboratory")
    st.write("Minimize J(x) = x². Change the learning rate to compare steady progress, oscillation, and divergence.")
    a,b,c=st.columns(3)
    lr=a.slider("Learning rate (α)",0.01,1.25,0.15,0.01,key="lesson_gd_lr")
    start=b.slider("Starting position",-5.0,5.0,4.0,0.1,key="lesson_gd_start")
    steps=c.slider("Iterations",1,25,8,key="lesson_gd_steps")
    # Use the shared engine and a zero second coordinate, retaining a consistent implementation.
    result=gradient_descent(quadratic,quadratic_grad,np.array([start,0.]),lr,steps,1e-12)
    xs=result.path[:,0]
    m1,m2=st.columns(2); m1.metric("Final parameter",f"{xs[-1]:.4f}"); m2.metric("Final loss",f"{result.values[-1]:.4f}")
    domain=np.linspace(-max(5,abs(start)),max(5,abs(start)),250)
    fig=go.Figure([go.Scatter(x=domain,y=domain**2,name="J(x) = x²",line=dict(color="#818CF8")),go.Scatter(x=xs,y=result.values,mode="lines+markers",name="Iterations",line=dict(color="#22D3EE"),marker=dict(size=8))])
    fig.update_layout(height=360,paper_bgcolor="#0B1120",plot_bgcolor="#172033",font_color="#F1F5F9",xaxis_title="Parameter x",yaxis_title="Objective J(x)",margin=dict(l=20,r=20,t=25,b=20))
    st.plotly_chart(fig,use_container_width=True)
    st.caption("Figure: the curve is the objective; connected markers show successive parameter values. Large steps may leave the displayed curve range.")
    st.write(f"After {len(xs)-1} updates, the engine reports: **{result.status}**. A maximum-iteration status does not mean the sequence is divergent.")
    st.markdown("### Python implementation")
    st.code('def gradient_descent_1d(x, learning_rate, steps):\n    history = [x]\n    for _ in range(steps):\n        gradient = 2 * x\n        x = x - learning_rate * gradient\n        history.append(x)\n    return history',language="python")
    st.write("This teaching example implements the update directly. The interactive plot uses MathLab’s shared multidimensional engine, with a zero second coordinate. Floating-point values are approximations.")
    st.markdown("### Check your understanding")
    answer=st.radio("Why subtract the gradient?",["Choose an answer","The gradient is always negative.","It points toward steepest local increase.","It equals the loss function."],key="lesson_gd_check")
    if answer=="It points toward steepest local increase.": st.success("Correct. Its opposite is the steepest local descent direction in the Euclidean norm.")
    elif answer!="Choose an answer": st.info("The gradient describes the direction and rate of local increase. Moving opposite it gives the steepest local decrease under the Euclidean norm.")
    with st.expander("Practice: predict the next step"):
        st.markdown(r"If $x_0=2$ and $\alpha=0.25$, calculate $x_1$. **Hint:** first compute $J'(2)$.")
        if st.button("Show solution",key="lesson_gd_solution"): st.write("J′(2) = 4, so x₁ = 2 − 0.25 × 4 = 1.")
    st.markdown("### Applications and limitations")
    st.write("Gradient-based methods appear in regression, neural networks, and parameter estimation. A gradient identifies local behavior; non-convex objectives can have multiple stationary points. Constrained portfolio problems require a method that also enforces the constraints.")
    st.markdown("**Further reading:** [MIT OpenCourseWare: Multivariable Calculus](https://ocw.mit.edu/courses/18-02-multivariable-calculus-fall-2007/). For hands-on multivariable surfaces, use Gradient Descent Arena in the Calculus world.")
    if st.button("Open Gradient Descent Arena",key="lesson_gd_arena"): st.switch_page("pages/1_Calculus.py")
