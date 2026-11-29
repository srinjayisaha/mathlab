"""Curriculum browser, deliberately separate from the existing worlds."""
import streamlit as st
from curriculum.registry import TRACKS, LESSONS, validate_registry
from curriculum.gradient_descent import render
from ui import setup

setup("MathLab · Curriculum")
validate_registry()
st.sidebar.markdown("### Curriculum")
track=st.sidebar.selectbox("Subject",list(TRACKS),index=4,key="curriculum_track")
modules=TRACKS[track]
module=st.sidebar.selectbox("Module",modules,index=2 if track=="Computational and Numerical Mathematics" else 0,key="curriculum_module")
available=[lesson for lesson in LESSONS if lesson.subject==track and lesson.module==module]
if available:
    selected=st.sidebar.selectbox("Lesson",available,format_func=lambda x:x.title,key="curriculum_lesson")
    render()
else:
    st.caption("MathLab / Curriculum")
    st.title(module)
    st.info("This module is planned; a structured lesson has not yet been published. Explore the existing worlds while the curriculum is being developed.")
    if st.button("Return to MathLab", key="curriculum_home"): st.switch_page("app.py")
