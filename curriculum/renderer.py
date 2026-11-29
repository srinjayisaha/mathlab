"""Shared rendering and session navigation for curriculum lessons."""
import numpy as np
import plotly.graph_objects as go
import streamlit as st
from math_engine.statistics import posterior, generate_regression_data, mse, ols_fit
from curriculum.foundations import CONTENTS
from curriculum.gradient_descent import render as render_gradient_descent
from curriculum.registry import LESSONS

def navigate(lesson_id):
    lesson = next(item for item in LESSONS if item.id == lesson_id)
    st.session_state["curriculum_track"] = lesson.subject
    st.session_state["curriculum_module"] = lesson.module
    st.session_state["curriculum_lesson"] = lesson.id

def plot_lesson(kind, key):
    if kind == "bernoulli":
        p=st.slider("Success probability p",0.,1.,.25,.05,key=f"prob-{key}")
        fig=go.Figure(go.Bar(x=["0", "1"],y=[1-p,p],marker_color=["#818CF8", "#22D3EE"]))
        fig.update_layout(xaxis_title="Outcome",yaxis_title="Probability",yaxis_range=[0,1],height=320)
        st.write(f"Expected value: {p:.3f}; variance: {p*(1-p):.3f}.")
    elif kind == "sampling":
        n=st.slider("Observations per sample",1,100,25,key=f"sample-size-{key}")
        p=st.slider("Success probability p",.05,.95,.5,.05,key=f"sample-prob-{key}")
        means=np.random.default_rng(42).binomial(n,p,size=2000)/n
        fig=go.Figure(go.Histogram(x=means,nbinsx=30,marker_color="#22D3EE"))
        fig.update_layout(xaxis_title="Sample mean",yaxis_title="Simulated samples",height=320)
        st.write(f"2,000 simulated samples, seed 42. Theoretical mean: {p:.2f}; standard deviation: {np.sqrt(p*(1-p)/n):.3f}.")
    elif kind == "regression":
        slope=st.slider("Candidate slope",-1.,4.,1.,.1,key=f"slope-{key}")
        intercept=st.slider("Candidate intercept",-2.,4.,0.,.1,key=f"intercept-{key}")
        x,y=generate_regression_data(n=30,seed=42); a,b=ols_fit(x,y)
        fig=go.Figure([go.Scatter(x=x,y=y,mode="markers",name="synthetic data"),go.Scatter(x=x,y=slope*x+intercept,name="candidate"),go.Scatter(x=x,y=a*x+b,name="least-squares fit")])
        fig.update_layout(xaxis_title="Synthetic predictor x",yaxis_title="Synthetic outcome y",height=320)
        st.write(f"Candidate MSE: {mse(y,slope*x+intercept):.3f}; least-squares MSE: {mse(y,a*x+b):.3f}.")
    elif kind in ("vectors", "matrix"):
        x=st.slider("First coordinate",-3.,3.,1.,.5,key=f"lab-x-{key}")
        y=st.slider("Second coordinate",-3.,3.,1.,.5,key=f"lab-y-{key}")
        sx=st.slider("Horizontal scale",-2.,2.,2.,.5,key=f"lab-scale-x-{key}") if kind=="matrix" else 1.
        sy=st.slider("Vertical scale",-2.,3.,3.,.5,key=f"lab-scale-y-{key}") if kind=="matrix" else 1.
        fig=go.Figure()
        fig.add_trace(go.Scatter(x=[0,x],y=[0,y],mode="lines+markers",name="input",line=dict(color="#818CF8",width=4)))
        fig.add_trace(go.Scatter(x=[0,sx*x],y=[0,sy*y],mode="lines+markers",name="scaled output",line=dict(color="#22D3EE",width=4)))
        fig.update_layout(xaxis_title="First coordinate",yaxis_title="Second coordinate",yaxis_scaleanchor="x",height=320)
        st.write(f"Input ({x:.1f}, {y:.1f}); output ({sx*x:.1f}, {sy*y:.1f}).")
    elif kind == "bayes":
        prevalence=st.slider("Prior prevalence",.01,.5,.01,.01,key=f"lab-prior-{key}")
        sensitivity=st.slider("Sensitivity",.1,1.,.9,.05,key=f"lab-sens-{key}")
        specificity=st.slider("Specificity",.1,1.,.95,.05,key=f"lab-spec-{key}")
        post=posterior(prevalence,sensitivity,specificity)
        fig=go.Figure(go.Bar(x=["Prior", "After positive test"],y=[prevalence,post],marker_color=["#818CF8", "#22D3EE"]))
        fig.update_layout(xaxis_title="Information",yaxis_title="Probability",yaxis_tickformat=".0%",yaxis_range=[0,1],height=320)
        st.write(f"Under this fictional model, P(condition | positive) = {post:.1%}.")
    elif kind == "partial":
        x=st.slider("x coordinate",-3.,3.,1.,.1,key=f"lab-x-{key}")
        y=st.slider("y coordinate",-3.,3.,2.,.1,key=f"lab-y-{key}")
        grid=np.linspace(-3,3,60); X,Y=np.meshgrid(grid,grid)
        fig=go.Figure(go.Contour(x=grid,y=grid,z=X**2+2*Y**2,colorscale="Viridis",name="f(x,y)"))
        fig.add_trace(go.Scatter(x=[x],y=[y],mode="markers",name="selected point",marker=dict(color="white",size=11)))
        fig.update_layout(xaxis_title="x",yaxis_title="y",height=320)
        st.write(f"At ({x:.1f}, {y:.1f}), f = {x*x+2*y*y:.2f}; ∇f = ({2*x:.2f}, {4*y:.2f}).")
    else:
        x=st.slider("Input x",-4.,4.,2.,.1,key=f"lab-x-{key}")
        domain=np.linspace(-4,4,200)
        fig=go.Figure(go.Scatter(x=domain,y=domain**2,name="f(x) = x²",line=dict(color="#818CF8")))
        fig.add_trace(go.Scatter(x=[x],y=[x*x],mode="markers",name="selected point",marker=dict(color="#22D3EE",size=11)))
        if kind=="derivative":
            fig.add_trace(go.Scatter(x=domain,y=x*x+2*x*(domain-x),name="tangent",line=dict(color="#34D399",dash="dash")))
        fig.update_layout(xaxis_title="Input x",yaxis_title="Output f(x)",height=320)
        st.write(f"f({x:.1f}) = {x*x:.2f}; local derivative = {2*x:.2f}.")
    fig.update_layout(paper_bgcolor="#0B1120",plot_bgcolor="#172033",font_color="#F1F5F9",margin=dict(l=20,r=20,t=20,b=20))
    st.plotly_chart(fig,use_container_width=True,key=f"plot-{key}")

def render_lesson(lesson):
    by_id={item.id:item for item in LESSONS}
    if lesson.id != "gradient-descent":
        data=CONTENTS[lesson.content_id]
        st.caption(f"MathLab / {lesson.subject} / {lesson.module}")
        st.title(lesson.title)
        st.caption(f"{lesson.difficulty} · {lesson.minutes} · {lesson.status}")
        st.write("**Learning objective:** " + "; ".join(lesson.objectives) + ".")
    st.markdown("**Prerequisites**")
    if lesson.prerequisites:
        for prereq in lesson.prerequisites:
            st.button(by_id[prereq].title, key=f"prereq-{lesson.id}-{prereq}",on_click=navigate,args=(prereq,))
    else: st.write("No earlier MathLab lesson is required.")
    if lesson.id == "gradient-descent":
        render_gradient_descent()
    else:
        st.markdown("### The problem and intuition")
        st.write(data["motivation"]); st.write(data["intuition"])
        st.markdown("### Mathematical formulation")
        st.latex(data["formula"]); st.write(data["meaning"])
        st.markdown("### Worked examples")
        for example in data["examples"]: st.write(example)
        st.markdown("### Interactive laboratory")
        plot_lesson(data["lab"],lesson.id)
        st.markdown("### Python implementation")
        st.code(data["code"],language="python")
        st.markdown("### Common misconception")
        st.write(data["misconception"])
        st.markdown("### Knowledge check")
        answer=st.radio(data["question"],["Choose an answer"]+data["options"],key=f"answer-{lesson.id}")
        if answer!="Choose an answer":
            if answer==data["options"][0]: st.success("Correct. " + data["feedback"])
            else: st.info("Not quite. " + data["feedback"])
        label,url=data["reference"]; st.markdown(f"Further reading: [{label}]({url}).")
    st.divider()
    completed=st.session_state.setdefault("curriculum_completed",set())
    checked=st.checkbox("Mark lesson reviewed",value=lesson.id in completed,key=f"completed-{lesson.id}")
    if checked: completed.add(lesson.id)
    else: completed.discard(lesson.id)
    st.caption("Review marks are self-reported, optional, and last only for this browser session. Lessons remain accessible without prerequisites.")
    index=next(i for i,item in enumerate(LESSONS) if item.id==lesson.id)
    left,right=st.columns(2)
    if index: left.button("← Previous lesson",key=f"prev-{lesson.id}",on_click=navigate,args=(LESSONS[index-1].id,))
    if index+1<len(LESSONS): right.button("Next lesson →",key=f"next-{lesson.id}",on_click=navigate,args=(LESSONS[index+1].id,))
