"""Shared Streamlit presentation and session utilities."""
import streamlit as st

def setup(title="MathLab"):
    st.set_page_config(page_title=title, page_icon="∑", layout="wide", initial_sidebar_state="expanded")
    st.markdown("""<style>
    .block-container{max-width:1180px;padding-top:4.5rem}
    .hero{padding:1rem 0 1rem;max-width:650px}.eyebrow{color:#315DBA;letter-spacing:.1em;font-size:.78rem;font-weight:700}.hero h1{font-size:2.75rem;line-height:1.15;margin:.55rem 0 1rem;overflow-wrap:normal}.muted{color:#526174;font-size:1.05rem;line-height:1.6}.card{background:#fff;border:1px solid #DBE2EA;border-radius:6px;padding:1.25rem;margin:.4rem 0}.metric{color:#315DBA;font-size:1.5rem;font-weight:700}.stButton>button{border-radius:5px}.stTabs [data-baseweb='tab-list']{gap:16px}@media(max-width:600px){.hero h1{font-size:2.05rem}.block-container{padding-top:4rem}}</style>""",unsafe_allow_html=True)
    if "points" not in st.session_state: st.session_state.points=0; st.session_state.completed=set()
def award(key, points):
    if key not in st.session_state.completed:
        st.session_state.completed.add(key); st.session_state.points+=points
        st.success(f"Challenge completed · +{points} points")
def header(world,title,subtitle):
    st.markdown(f"<div class='eyebrow'>{world}</div><h1>{title}</h1><p class='muted'>{subtitle}</p>",unsafe_allow_html=True)
def tabs(): return st.tabs(["Learn", "Experiment", "Challenge", "Behind the Math"])
