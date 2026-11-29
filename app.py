"""MathLab's curriculum-first landing page."""
import numpy as np
import plotly.graph_objects as go
import streamlit as st
from curriculum.registry import LESSONS
from ui import setup

setup()
st.markdown("<div class='hero'><div class='eyebrow'>MATHLAB / LEARN · EXPLORE · PRACTICE</div><h1>Mathematics,<br>beyond the textbook.</h1><p class='muted'>Learn the ideas behind data science, one lesson at a time. Then put them to work in an interactive game.</p></div>", unsafe_allow_html=True)

st.markdown("## 1. Start with a lesson")
st.write("New to the material? Begin with functions, then follow the suggested lessons. You can also choose a topic that interests you.")
left,right=st.columns([2,1])
with left:
    if st.button("Start with functions",key="home_start",type="primary"):
        st.session_state["curriculum_track"]="Mathematical Foundations"
        st.session_state["curriculum_module"]="Functions and Graphs"
        st.session_state["curriculum_lesson"]="functions"
        st.switch_page("pages/0_Curriculum.py")
    if st.button("Browse all available lessons",key="home_curriculum"):
        st.switch_page("pages/0_Curriculum.py")
with right:
    reviewed=len(st.session_state.get("curriculum_completed",set()))
    st.markdown(f"<div class='card'><div class='eyebrow'>YOUR LEARNING</div><p><strong>{reviewed} / {len(LESSONS)}</strong> lessons reviewed</p><span class='muted'>Saved for this session</span></div>",unsafe_allow_html=True)

st.markdown("## 2. Explore a subject")
st.caption("Each subject has short lessons. Some topics are still being developed.")
worlds=[("01","Calculus","How quantities change", "Calculus and Multivariable Calculus", "Differentiation", "derivatives", np.sin),
        ("02","Linear Algebra","Vectors and transformations", "Linear Algebra", "Vector Foundations", "vectors", None),
        ("03","Probability & Statistics","Reasoning under uncertainty", "Probability and Statistics", "Probability Foundations", "conditional-probability", np.exp)]
grid=np.linspace(-2,2,50); X,Y=np.meshgrid(grid,grid)
for col,(number,title,description,track,module,lesson,shape) in zip(st.columns(3),worlds):
    with col:
        z=np.sin(X*Y) if number=="01" else (X**2-Y**2 if number=="02" else np.exp(-(X**2+Y**2)))
        fig=go.Figure(go.Contour(z=z,x=grid,y=grid,colorscale="Viridis",showscale=False))
        fig.update_layout(height=155,margin=dict(l=0,r=0,t=0,b=0),paper_bgcolor="#1E293B",xaxis_visible=False,yaxis_visible=False)
        st.plotly_chart(fig,use_container_width=True,key=f"subject-{number}")
        st.markdown(f"<div class='card'><div class='eyebrow'>SUBJECT {number}</div><h3>{title}</h3><p class='muted'>{description}</p></div>",unsafe_allow_html=True)
        if st.button("Explore lessons",key=f"subject-go-{number}"):
            st.session_state["curriculum_track"]=track
            st.session_state["curriculum_module"]=module
            st.session_state["curriculum_lesson"]=lesson
            st.switch_page("pages/0_Curriculum.py")

st.markdown("## 3. Practice with games")
st.write("Ready to try an idea? Choose a world to open its interactive experiments and challenges.")
for col,(name,page) in zip(st.columns(3),[("Calculus games","1_Calculus"),("Linear algebra games","2_Linear_Algebra"),("Statistics games","3_Statistics")]):
    if col.button(name,key=f"practice-{page}"): st.switch_page(f"pages/{page}.py")
st.caption(f"This session: {len(st.session_state.completed)} challenges completed · {st.session_state.points} points. Progress may reset when the session ends.")
with st.expander("About MathLab"):
    st.write("MathLab is a Python and Streamlit project for exploring mathematics used in data science. Lessons and games use synthetic examples and a separate computational engine. The curriculum is in progress.")
    st.markdown("[GitHub repository](https://github.com/srinjayisaha/mathlab) · The repository is currently private.")
