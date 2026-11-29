"""Curriculum-first entry point for MathLab."""
import numpy as np
import plotly.graph_objects as go
import streamlit as st
from curriculum.registry import LESSONS, TRACKS
from charts import style_chart
from ui import setup

setup()
st.markdown("<div class='eyebrow'>MATHLAB / COMPUTATIONAL MATHEMATICS</div>",unsafe_allow_html=True)
nav=st.columns(4)
if nav[0].button("Curriculum",key="nav-curriculum"): st.switch_page("pages/0_Curriculum.py")
if nav[1].button("Interactive labs",key="nav-labs"): st.switch_page("pages/1_Calculus.py")
if nav[2].button("Formula library",key="nav-formulas"): st.switch_page("pages/5_Resources.py")
if nav[3].button("About",key="nav-about"): st.switch_page("pages/5_Resources.py")

st.markdown("<div class='hero'><h1>Explore the mathematics behind data science.</h1><p class='muted'>Build intuition through short lessons, worked examples, and computational experiments. Start with the ideas, then try them for yourself.</p></div>",unsafe_allow_html=True)
left,right=st.columns([1,1])
with left:
    if st.button("Start learning",key="home_start",type="primary"):
        st.session_state.update(curriculum_track="Mathematical Foundations",curriculum_module="Functions and Graphs",curriculum_lesson="functions")
        st.switch_page("pages/0_Curriculum.py")
with right:
    if st.button("Explore the curriculum",key="home_curriculum"): st.switch_page("pages/0_Curriculum.py")
st.divider()
st.markdown("## A path through the mathematics")
st.write("Begin with functions and notation, then build toward calculus, linear algebra, and probability. Numerical methods and data science bring those ideas together.")
path=st.columns(3)
for i,(name,detail) in enumerate([("01 · Foundations","Functions and mathematical language"),("02 · Calculus","Rates of change and optimization"),("03 · Linear algebra","Vectors, matrices, and transformations"),("04 · Probability & statistics","Uncertainty and inference"),("05 · Numerical mathematics","Algorithms and approximation"),("06 · Applied data science","Combining the ideas in models")]):
    with path[i%3]: st.markdown(f"**{name}**  \n{detail}")
st.divider()
st.markdown("## Explore by subject")
st.caption("Counts reflect lessons currently available; the wider curriculum is being developed.")
subjects=[("Calculus","Calculus and Multivariable Calculus","Differentiation","derivatives","How a quantity changes.","calculus"),
          ("Linear algebra","Linear Algebra","Vector Foundations","vectors","How vectors and matrices describe structure.","linear"),
          ("Probability & statistics","Probability and Statistics","Probability Foundations","conditional-probability","How to reason with uncertainty.","statistics")]
for col,(title,track,module,lesson,description,kind) in zip(st.columns(3),subjects):
    with col:
        x=np.linspace(-2,2,100)
        if kind=="calculus": fig=go.Figure(go.Scatter(x=x,y=x*x,mode="lines",line=dict(color="#315DBA",width=3),name="x²")); xt,yt="x","f(x)"
        elif kind=="linear":
            fig=go.Figure([go.Scatter(x=[0,1],y=[0,1],mode="lines+markers",name="input",line=dict(color="#8065AC",width=3)),go.Scatter(x=[0,2],y=[0,1],mode="lines+markers",name="transformed",line=dict(color="#168579",width=3))]); fig.update_yaxes(scaleanchor="x"); xt,yt="x","y"
        else: fig=go.Figure(go.Scatter(x=x,y=np.exp(-x*x/2)/np.sqrt(2*np.pi),mode="lines",fill="tozeroy",line=dict(color="#8065AC",width=3),name="density")); xt,yt="x","density"
        st.plotly_chart(style_chart(fig,xt,yt,200),use_container_width=True,key=f"subject-{kind}")
        lessons=[item for item in LESSONS if item.subject==track]; modules=len({item.module for item in lessons})
        st.markdown(f"### {title}\n{description}\n\n**{len(lessons)} lessons** across {modules} modules · In progress")
        if st.button("Explore lessons",key=f"subject-go-{kind}"):
            st.session_state.update(curriculum_track=track,curriculum_module=module,curriculum_lesson=lesson)
            st.switch_page("pages/0_Curriculum.py")
st.divider()
st.markdown("## Interactive laboratories")
st.write("Test a mathematical idea by changing a parameter and watching the result.")
for col,(label,detail,page) in zip(st.columns(3),[("Gradient Descent Arena","Follow an optimization trajectory.","1_Calculus"),("Matrix Morph","Explore a linear transformation.","2_Linear_Algebra"),("Bayesian Detective","Update a probability after evidence.","3_Statistics")]):
    with col:
        st.markdown(f"**{label}**  \n{detail}")
        if st.button("Open lab",key=f"practice-{page}"): st.switch_page(f"pages/{page}.py")
st.caption("Lesson review marks and challenge points are kept only for this browser session.")
with st.expander("About MathLab"):
    st.write("MathLab connects mathematical explanations to tested Python computations. The examples are synthetic; the curriculum and laboratories are works in progress. NumPy supplies advanced routines such as least squares and SVD.")
    st.markdown("[Academic references](https://ocw.mit.edu/) · [GitHub repository](https://github.com/srinjayisaha/mathlab) (currently private)")
