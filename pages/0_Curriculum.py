"""Curriculum-first browser, separate from the practice worlds."""
import streamlit as st
from curriculum.registry import TRACKS, LESSONS, validate_registry
from curriculum.renderer import render_lesson
from ui import setup

setup("MathLab · Curriculum")
validate_registry()
st.sidebar.markdown("### Curriculum")
if st.sidebar.button("Browse all lessons",key="curriculum_index"): st.switch_page("pages/6_Lesson_Index.py")
st.sidebar.caption("Choose a subject, then a module and lesson. Planned modules are labeled in the main view.")
track=st.sidebar.selectbox("Subject",list(TRACKS),index=0,key="curriculum_track")
modules=TRACKS[track]
module=st.sidebar.selectbox("Module",modules,index=2 if track in ("Mathematical Foundations", "Computational and Numerical Mathematics") else 0,key="curriculum_module")
available=[lesson for lesson in LESSONS if lesson.subject==track and lesson.module==module]
if available:
    by_id={lesson.id:lesson for lesson in available}
    selected=st.sidebar.selectbox("Lesson",list(by_id),format_func=lambda x:by_id[x].title,key="curriculum_lesson")
    render_lesson(by_id[selected])
else:
    st.caption("MathLab / Curriculum")
    st.title(module)
    st.info("This module is planned; a structured lesson has not yet been published. Explore the existing worlds while the curriculum is being developed.")
    if st.button("Return to MathLab", key="curriculum_home"): st.switch_page("app.py")
