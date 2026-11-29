"""Curriculum-first entry point for MathLab."""
import numpy as np
import plotly.graph_objects as go
import streamlit as st
from curriculum.registry import LESSONS, TRACKS
from charts import style_chart
from ui import setup

setup()
st.markdown("<div class='eyebrow'>MATHLAB / COMPUTATIONAL MATHEMATICS</div>",unsafe_allow_html=True)
intro,visual=st.columns([1.15,1],gap="large")
with intro:
    st.markdown("<div class='hero'><h1>Explore the mathematics behind data science.</h1><p class='muted'>Learn the ideas through clear lessons, then see how they behave in an interactive laboratory.</p></div>",unsafe_allow_html=True)
    if st.button("Start learning",key="home_start",type="primary"):
        st.session_state.update(curriculum_track="Mathematical Foundations",curriculum_module="Functions and Graphs",curriculum_lesson="functions")
        st.switch_page("pages/0_Curriculum.py")
    if st.button("Explore the curriculum",key="home_curriculum"): st.switch_page("pages/0_Curriculum.py")
    if st.button("Browse the lesson index",key="home_index"): st.switch_page("pages/6_Lesson_Index.py")
with visual:
    grid=np.linspace(-2,2,70); X,Y=np.meshgrid(grid,grid)
    fig=go.Figure(go.Contour(x=grid,y=grid,z=X**2+2*Y**2,colorscale="Viridis",showscale=False,contours=dict(showlines=True)))
    fig.add_trace(go.Scatter(x=[-1.5,-.9,-.5,-.25,0],y=[1.2,.7,.4,.2,0],mode="lines+markers",name="illustrative path",line=dict(color="white",width=3),marker=dict(size=6)))
    st.plotly_chart(style_chart(fig,"x","y",300),use_container_width=True,key="hero-contour")
    st.caption("A quadratic surface seen from above. Each contour joins points with the same value.")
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
        if kind=="calculus":
            u=np.linspace(-2,2,60); X,Y=np.meshgrid(u,u)
            fig=go.Figure(go.Contour(x=u,y=u,z=X**2-Y**2,colorscale="Viridis",showscale=False)); xt,yt="x","y"
        elif kind=="linear":
            fig=go.Figure()
            for t in np.linspace(-1,1,5):
                fig.add_trace(go.Scatter(x=[-1.5+.5*t,1.5+.5*t],y=[t,t],mode="lines",line=dict(color="#8BBDB6",width=1),showlegend=False,hoverinfo="skip"))
                fig.add_trace(go.Scatter(x=[t-.5,t+.5],y=[-1,1],mode="lines",line=dict(color="#8BBDB6",width=1),showlegend=False,hoverinfo="skip"))
            fig.add_trace(go.Scatter(x=[0,1],y=[0,0],mode="lines+markers",name="A e₁",line=dict(color="#315DBA",width=3)))
            fig.add_trace(go.Scatter(x=[0,.5],y=[0,1],mode="lines+markers",name="A e₂",line=dict(color="#168579",width=3)))
            fig.update_yaxes(scaleanchor="x"); xt,yt="x","y"
        else:
            fig=go.Figure(go.Scatter(x=x,y=np.exp(-x*x/2)/np.sqrt(2*np.pi),mode="lines",fill="tozeroy",line=dict(color="#8065AC",width=3),name="standard normal")); xt,yt="x","density"
        st.plotly_chart(style_chart(fig,xt,yt,220),use_container_width=True,key=f"subject-{kind}")
        st.caption({"calculus":"Contours of the saddle surface x² − y².","linear":"A grid after a horizontal shear.","statistics":"A standard normal probability density."}[kind])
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
if st.button("Open the formula library",key="nav-formulas"): st.switch_page("pages/5_Resources.py")
with st.expander("About MathLab"):
    st.write("MathLab connects mathematical explanations to tested Python computations. The examples are synthetic; the curriculum and laboratories are works in progress. NumPy supplies advanced routines such as least squares and SVD.")
    st.markdown("[Academic references](https://ocw.mit.edu/) · [GitHub repository](https://github.com/srinjayisaha/mathlab) (currently private)")
