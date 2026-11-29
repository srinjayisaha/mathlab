"""Shared rendering and session navigation for curriculum lessons."""
import numpy as np
import plotly.graph_objects as go
import streamlit as st
from math_engine.statistics import posterior, generate_regression_data, mse, ols_fit
from curriculum.foundations import CONTENTS
from curriculum.foundations_extra import CONTENTS as EXTRA_CONTENTS
from curriculum.gradient_descent import render as render_gradient_descent
from curriculum.registry import LESSONS
from charts import style_chart

def navigate(lesson_id):
    lesson = next(item for item in LESSONS if item.id == lesson_id)
    st.session_state["curriculum_track"] = lesson.subject
    st.session_state["curriculum_module"] = lesson.module
    st.session_state["curriculum_lesson"] = lesson.id

def plot_lesson(kind, key):
    if kind == "linear-equation":
        a=st.slider("Coefficient a",1,5,2,key=f"linear-a-{key}")
        b=st.slider("Offset b",-5,5,3,key=f"linear-b-{key}")
        c=st.slider("Target c",-10,15,11,key=f"linear-c-{key}")
        domain=np.linspace(-10,10,200); solution=(c-b)/a
        fig=go.Figure([go.Scatter(x=domain,y=a*domain+b,name="ax + b"),go.Scatter(x=domain,y=np.full_like(domain,c),name="target"),go.Scatter(x=[solution],y=[c],mode="markers",name="solution")])
        fig.update_layout(xaxis_title="x",yaxis_title="Value",height=320)
        st.write(f"The intersection is x = ({c} − {b}) / {a} = {solution:.3f}.")
    elif kind == "integral":
        b=st.slider("Upper bound b",0.5,4.,2.,.5,key=f"integral-b-{key}")
        n=st.slider("Rectangles",2,30,5,key=f"integral-n-{key}")
        dx=b/n; midpoints=(np.arange(n)+.5)*dx; domain=np.linspace(0,b,100)
        fig=go.Figure([go.Bar(x=midpoints,y=midpoints,width=dx,name="midpoint rectangles",marker_color="#A8BFEB"),go.Scatter(x=domain,y=domain,name="f(x) = x",line=dict(color="#315DBA"))])
        fig.update_layout(xaxis_title="x",yaxis_title="f(x)",height=320)
        st.write(f"Midpoint sum = {np.sum(midpoints*dx):.3f}; exact integral = {b*b/2:.3f}. For this linear function the midpoint rule is exact in exact arithmetic.")
    elif kind == "finite-difference":
        x=st.slider("Point x",-4.,4.,2.,.5,key=f"finite-x-{key}")
        h=st.select_slider("Step size h",options=[1e-8,1e-6,1e-4,.01,.1,1.],value=.1,key=f"finite-h-{key}")
        domain=np.linspace(x-2,x+2,200); left,right=x-h,x+h; estimate=((right**2)-(left**2))/(2*h)
        fig=go.Figure([go.Scatter(x=domain,y=domain**2,name="f(x) = x²"),go.Scatter(x=[left,right],y=[left**2,right**2],mode="lines+markers",name="central secant")])
        fig.update_layout(xaxis_title="x",yaxis_title="f(x)",height=320)
        st.write(f"Central estimate = {estimate:.8g}; exact derivative = {2*x:.8g}; absolute error = {abs(estimate-2*x):.2g}.")
    elif kind == "bernoulli":
        p=st.slider("Success probability p",0.,1.,.25,.05,key=f"prob-{key}")
        fig=go.Figure(go.Bar(x=["0", "1"],y=[1-p,p],marker_color=["#8065AC", "#315DBA"]))
        fig.update_layout(xaxis_title="Outcome",yaxis_title="Probability",yaxis_range=[0,1],height=320)
        st.write(f"Expected value: {p:.3f}; variance: {p*(1-p):.3f}.")
    elif kind == "sampling":
        n=st.slider("Observations per sample",1,100,25,key=f"sample-size-{key}")
        p=st.slider("Success probability p",.05,.95,.5,.05,key=f"sample-prob-{key}")
        means=np.random.default_rng(42).binomial(n,p,size=2000)/n
        fig=go.Figure(go.Histogram(x=means,nbinsx=30,marker_color="#315DBA"))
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
        fig.add_trace(go.Scatter(x=[0,x],y=[0,y],mode="lines+markers",name="input",line=dict(color="#8065AC",width=4)))
        fig.add_trace(go.Scatter(x=[0,sx*x],y=[0,sy*y],mode="lines+markers",name="scaled output",line=dict(color="#315DBA",width=4)))
        fig.update_layout(xaxis_title="First coordinate",yaxis_title="Second coordinate",yaxis_scaleanchor="x",height=320)
        st.write(f"Input ({x:.1f}, {y:.1f}); output ({sx*x:.1f}, {sy*y:.1f}).")
    elif kind == "bayes":
        prevalence=st.slider("Prior prevalence",.01,.5,.01,.01,key=f"lab-prior-{key}")
        sensitivity=st.slider("Sensitivity",.1,1.,.9,.05,key=f"lab-sens-{key}")
        specificity=st.slider("Specificity",.1,1.,.95,.05,key=f"lab-spec-{key}")
        post=posterior(prevalence,sensitivity,specificity)
        fig=go.Figure(go.Bar(x=["Prior", "After positive test"],y=[prevalence,post],marker_color=["#8065AC", "#315DBA"]))
        fig.update_layout(xaxis_title="Information",yaxis_title="Probability",yaxis_tickformat=".0%",yaxis_range=[0,1],height=320)
        st.write(f"Under this fictional model, P(condition | positive) = {post:.1%}.")
    elif kind == "partial":
        x=st.slider("x coordinate",-3.,3.,1.,.1,key=f"lab-x-{key}")
        y=st.slider("y coordinate",-3.,3.,2.,.1,key=f"lab-y-{key}")
        grid=np.linspace(-3,3,60); X,Y=np.meshgrid(grid,grid)
        fig=go.Figure(go.Contour(x=grid,y=grid,z=X**2+2*Y**2,colorscale="Viridis",name="f(x,y)"))
        fig.add_trace(go.Scatter(x=[x],y=[y],mode="markers",name="selected point",marker=dict(color="#172C49",size=11)))
        fig.update_layout(xaxis_title="x",yaxis_title="y",height=320)
        st.write(f"At ({x:.1f}, {y:.1f}), f = {x*x+2*y*y:.2f}; ∇f = ({2*x:.2f}, {4*y:.2f}).")
    else:
        x=st.slider("Input x",-4.,4.,2.,.1,key=f"lab-x-{key}")
        domain=np.linspace(-4,4,200)
        fig=go.Figure(go.Scatter(x=domain,y=domain**2,name="f(x) = x²",line=dict(color="#8065AC")))
        fig.add_trace(go.Scatter(x=[x],y=[x*x],mode="markers",name="selected point",marker=dict(color="#315DBA",size=11)))
        if kind=="derivative":
            fig.add_trace(go.Scatter(x=domain,y=x*x+2*x*(domain-x),name="tangent",line=dict(color="#168579",dash="dash")))
        fig.update_layout(xaxis_title="Input x",yaxis_title="Output f(x)",height=320)
        st.write(f"f({x:.1f}) = {x*x:.2f}; local derivative = {2*x:.2f}.")
    style_chart(fig,fig.layout.xaxis.title.text,fig.layout.yaxis.title.text,height=320)
    st.plotly_chart(fig,use_container_width=True,key=f"plot-{key}")

def render_lesson(lesson):
    by_id={item.id:item for item in LESSONS}
    data=CONTENTS.get(lesson.content_id) or EXTRA_CONTENTS.get(lesson.content_id)
    st.caption(f"MathLab / {lesson.subject} / {lesson.module}")
    st.title(lesson.title)
    st.caption(f"{lesson.difficulty} · {lesson.minutes} · {lesson.status}")
    st.write("**In this lesson:** " + "; ".join(lesson.objectives) + ".")
    if lesson.prerequisites:
        with st.expander("Need a refresher? View prerequisites"):
            for prereq in lesson.prerequisites:
                st.button(by_id[prereq].title, key=f"prereq-{lesson.id}-{prereq}",on_click=navigate,args=(prereq,))
    if lesson.id == "gradient-descent":
        render_gradient_descent()
    else:
        st.markdown("### The idea")
        st.write(data["intuition"])
        st.caption(data["motivation"])
        st.markdown("### In symbols")
        st.latex(data["formula"]); st.write(data["meaning"])
        st.markdown("### Try it")
        plot_lesson(data["lab"],lesson.id)
        with st.expander("See worked examples"):
            for example in data["examples"]: st.write(example)
        with st.expander("See the Python code"):
            st.code(data["code"],language="python")
        with st.expander("A common mistake"):
            st.write(data["misconception"])
        st.markdown("### Knowledge check")
        with st.form(f"question-{lesson.id}"):
            answer=st.radio(data["question"],["Choose an answer"]+data["options"],key=f"answer-{lesson.id}")
            submitted=st.form_submit_button("Check answer")
        if submitted:
            if answer=="Choose an answer": st.info("Choose an answer first.")
            elif answer==data["options"][0]: st.success("Correct. " + data["feedback"])
            else: st.info("Not quite. " + data["feedback"])
        label,url=data["reference"]; st.caption("Want to go further?"); st.markdown(f"[{label}]({url})")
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
