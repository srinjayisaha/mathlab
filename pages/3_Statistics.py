import streamlit as st
import numpy as np
import plotly.graph_objects as go
from ui import setup,header,tabs,award
from math_engine.statistics import *
from lessons import curriculum
setup("MathLab · Statistics"); header("WORLD 03","Statistics & Probability","Fit noisy data and revise beliefs as evidence arrives.")
curriculum("statistics")
st.markdown("## Regression Master")
st.markdown("Prerequisite: [samples and variance](#lesson-variation). For vectors, projections and derivatives, visit the Linear Algebra and Calculus pages using the sidebar.")
if st.button("Read linear algebra prerequisites", key="reg-linear"): st.switch_page("pages/2_Linear_Algebra.py")
if st.button("Read calculus prerequisites", key="reg-calculus"): st.switch_page("pages/1_Calculus.py")
t=tabs()
with t[0]: st.latex(r"\mathrm{MSE}=\frac1n\sum_i(y_i-\hat y_i)^2"); st.write("Ordinary least squares chooses coefficients that minimize squared residuals. It connects linear algebra, calculus, optimization, and statistical modeling.")
with t[1]:
    c1,c2,c3=st.columns(3); n=c1.slider("Sample size",15,150,60); noise=c2.slider("Noise",0.,4.,1.); seed=c3.number_input("Dataset seed",0,999,42); x,y=generate_regression_data(n,2,1,noise,seed); slope=st.slider("Your slope",-1.,5.,1.); intercept=st.slider("Your intercept",-4.,5.,0.); os,oi=ols_fit(x,y); pred=slope*x+intercept; opt=os*x+oi; fig=go.Figure([go.Scatter(x=x,y=y,mode="markers",name="data"),go.Scatter(x=x,y=pred,name="your line"),go.Scatter(x=x,y=opt,name="OLS optimum")]); fig.update_layout(height=460,paper_bgcolor="#F8F9FC",font_color="#172C49"); st.plotly_chart(fig,use_container_width=True); a,b=st.columns(2); a.metric("Your MSE",f"{mse(y,pred):.3f}"); b.metric("Optimal MSE",f"{mse(y,opt):.3f}"); _,_,hist=regression_descent(x,y,.02,150); st.plotly_chart(go.Figure(go.Scatter(y=hist)).update_layout(title="Gradient-descent loss",paper_bgcolor="#F8F9FC",font_color="#172C49"),use_container_width=True)
with t[2]:
    with st.expander("Hint",expanded=False): st.write("Adjust your slope and intercept in Experiment. Compare your mean squared error to the least-squares minimum.")
    if st.button("Score my fit"):
        award("regression-master",100) if mse(y,pred)<=mse(y,opt)*1.1+1e-10 else st.info("Move your line closer to the least-squares fit.")
with t[3]: st.write("`ols_fit` uses `numpy.linalg.lstsq`, a stable least-squares routine rather than explicitly inverting XᵀX. The gradient and MSE are implemented from scratch.")
st.markdown("## Bayesian Detective")
if st.button("Study Bayes and base rates", key="bayes_curriculum"):
    st.session_state["curriculum_track"]="Probability and Statistics"
    st.session_state["curriculum_module"]="Bayesian Statistics"
    st.session_state["curriculum_lesson"]="bayes"
    st.switch_page("pages/0_Curriculum.py")
st.markdown("Prerequisites: [conditional probability](#lesson-probability) · [Bayes and base rates](#lesson-bayes). Open the relevant lesson above to read it.")
u=tabs()
with u[0]: st.latex(r"P(H|E)=\frac{P(E|H)P(H)}{P(E)}"); st.write("A positive test is not the same as a high probability of the condition: base rates and false positives both matter.")
with u[1]:
    a,b,c=st.columns(3); prior=a.slider("Prior prevalence",.001,.5,.02); sens=b.slider("Sensitivity",.5,1.,.9); spec=c.slider("Specificity",.5,1.,.95); post=posterior(prior,sens,spec); sim,count=bayes_simulation(prior,sens,spec,20000,21); st.metric("P(condition | positive)",f"{post:.2%}"); st.write(f"Monte Carlo estimate from {count:,} positives: **{sim:.2%}**" if sim is not None else "No positive results were simulated, so the conditional estimate is undefined."); fig=go.Figure(go.Bar(x=["Prior","Posterior"],y=[prior,post],marker_color=["#8065AC","#315DBA"])); fig.update_layout(height=330,paper_bgcolor="#F8F9FC",font_color="#172C49",yaxis_tickformat=".0%",yaxis_title="Probability"); st.plotly_chart(fig,use_container_width=True)
with u[2]:
    guess=st.number_input("Your posterior estimate (%)",0.,100.,10.)/100
    if st.button("Submit estimate"):
        award("bayesian-detective",75) if abs(guess-post)<.03 else st.error("Use the prior, sensitivity, and false-positive rate in Bayes' rule.")
with u[3]: st.write("The simulation generates condition status then test outcomes using conditional independence for a single test. Sequential evidence needs an explicit independence assumption or joint likelihood model.")
