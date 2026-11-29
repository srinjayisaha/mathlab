"""Searchable mathematics reference."""
import streamlit as st
from curriculum.reference_data import FORMULAS, GLOSSARY
from ui import setup

setup("MathLab · Resources")
st.caption("MathLab / Resources")
st.title("Formula library & glossary")
st.write("Look up notation and definitions. Formulas include conditions where they matter; the curriculum explains how to use them.")
query=st.text_input("Search formulas and terms",placeholder="For example: gradient, determinant, Bayes")
formula_tab, glossary_tab=st.tabs(["Formula library", "Glossary"])
with formula_tab:
    category=st.selectbox("Subject",["All subjects"]+sorted({item[0] for item in FORMULAS}))
    matches=[item for item in FORMULAS if (category=="All subjects" or item[0]==category) and query.lower() in " ".join(item).lower()]
    st.caption(f"{len(matches)} formulas")
    for subject,title,formula,description in matches:
        with st.expander(f"{title} · {subject}"):
            st.latex(formula); st.write(description)
    if not matches: st.info("No matching formulas. Try another search.")
with glossary_tab:
    entries=[(term,definition) for term,definition in GLOSSARY.items() if query.lower() in (term+" "+definition).lower()]
    st.caption(f"{len(entries)} terms")
    for term,definition in sorted(entries): st.markdown(f"**{term}** — {definition}")
    if not entries: st.info("No matching terms. Try another search.")
st.markdown("## References")
st.markdown("[MIT 18.01: Single Variable Calculus](https://ocw.mit.edu/courses/18-01-single-variable-calculus-fall-2006/) · [MIT 18.02: Multivariable Calculus](https://ocw.mit.edu/courses/18-02-multivariable-calculus-fall-2007/) · [MIT 18.06: Linear Algebra](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/) · [MIT 18.05: Probability and Statistics](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/)")
