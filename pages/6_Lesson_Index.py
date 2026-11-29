"""Searchable index of published lessons and planned modules."""
import streamlit as st
from curriculum.registry import LESSONS, TRACKS
from ui import setup

setup("MathLab · Lesson index")
st.caption("MathLab / Lesson index")
st.title("Lesson index")
st.write("Browse every available lesson in one place. The broader curriculum is still being built; planned modules are listed separately below.")
query=st.text_input("Search lessons",placeholder="Try gradients, probability, or regression",key="index_search")
subject=st.selectbox("Filter by subject",["All subjects"]+list(TRACKS),key="index_subject")
matches=[item for item in LESSONS if (subject=="All subjects" or item.subject==subject) and query.lower() in (item.title+" "+item.subject+" "+item.module+" "+" ".join(item.objectives)).lower()]
st.caption(f"{len(matches)} available lessons · review marks are session-only")
for lesson in matches:
    with st.container(border=True):
        col,action=st.columns([4,1])
        with col:
            st.markdown(f"**{lesson.title}**")
            st.caption(f"{lesson.subject} / {lesson.module} · {lesson.difficulty} · {lesson.minutes} · {lesson.status}")
        with action:
            if st.button("Open lesson",key=f"index-{lesson.id}"):
                st.session_state.update(curriculum_track=lesson.subject,curriculum_module=lesson.module,curriculum_lesson=lesson.id)
                st.switch_page("pages/0_Curriculum.py")
if not matches: st.info("No lessons match. Try another search or subject.")
with st.expander("Browse planned modules"):
    for track,modules in TRACKS.items():
        st.markdown(f"**{track}**")
        for module in modules:
            count=sum(lesson.subject==track and lesson.module==module for lesson in LESSONS)
            st.write(f"{module} — {count} available lesson{'s' if count != 1 else ''}" if count else f"{module} — planned")
