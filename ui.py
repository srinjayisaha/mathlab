"""Shared Streamlit presentation and session utilities."""
import streamlit as st

def setup(title="MathLab"):
    st.set_page_config(page_title=title, page_icon="∑", layout="wide", initial_sidebar_state="expanded")
    st.markdown("""<style>
    .stApp {background:#0B1120;color:#F1F5F9}.block-container{max-width:1250px;padding-top:2.5rem}
    [data-testid='stSidebar']{background:#111a2b}.hero{padding:3rem 0 1.4rem}.eyebrow{color:#22D3EE;letter-spacing:.16em;font-size:.75rem;font-weight:700}.hero h1{font-size:3.8rem;line-height:1.02;margin:.4rem 0}.muted{color:#94A3B8;font-size:1.08rem}.card{background:#1E293B;border:1px solid #334155;border-radius:18px;padding:1.25rem;margin:.4rem 0}.metric{color:#22D3EE;font-size:1.65rem;font-weight:700}.stButton>button{border-radius:10px;border:0;background:#06b6d4;color:#07111f;font-weight:700}.stTabs [data-baseweb='tab-list']{gap:20px}.stTabs [data-baseweb='tab']{color:#94A3B8}.stMarkdown h1,.stMarkdown h2,.stMarkdown h3{color:#F1F5F9}</style>""",unsafe_allow_html=True)
    if "points" not in st.session_state: st.session_state.points=0; st.session_state.completed=set()
def award(key, points):
    if key not in st.session_state.completed:
        st.session_state.completed.add(key); st.session_state.points+=points
        st.success(f"Challenge completed · +{points} points")
def header(world,title,subtitle):
    st.markdown(f"<div class='eyebrow'>{world}</div><h1>{title}</h1><p class='muted'>{subtitle}</p>",unsafe_allow_html=True)
def tabs(): return st.tabs(["Learn", "Experiment", "Challenge", "Behind the Math"])
