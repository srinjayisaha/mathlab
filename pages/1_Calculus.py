import streamlit as st
import numpy as np
import plotly.graph_objects as go
from ui import setup,header,tabs,award
from math_engine.calculus import *
from lessons import curriculum
setup("MathLab · Calculus"); header("WORLD 01", "Multivariable Calculus", "Navigate loss landscapes and use local curvature to reason about critical points.")
curriculum("calculus")
st.markdown("## Gradient Descent Arena")
if st.button("Study the gradient descent lesson", key="arena_curriculum"):
    st.switch_page("pages/0_Curriculum.py")
st.markdown("Prerequisites: [functions and rates](#lesson-functions) · [gradients](#lesson-gradient) · [optional optimization](#lesson-optimization). Open the relevant lesson above to read it.")
t=tabs()
with t[0]:
    st.latex(r"\mathbf{x}_{t+1}=\mathbf{x}_t-\alpha\nabla f(\mathbf{x}_t)")
    st.write("The gradient points uphill; stepping opposite it lowers a differentiable objective locally. Learning rates that are too large can diverge. This is the core update behind many machine-learning optimizers.")
with t[1]:
    name=st.selectbox("Surface",list(FUNCTIONS),key="calcfun"); f,g,opt=FUNCTIONS[name]; a,b=st.columns(2); start=np.array([a.slider("Start x",-5.,5.,-2.,key="cx"),b.slider("Start y",-5.,5.,2.,key="cy")]); lr=st.slider("Learning rate",.001,1.,.08,key="clr",format="%.3f"); result=gradient_descent(f,g,start,lr,250,1e-5)
    grid=np.linspace(-4,4,80); X,Y=np.meshgrid(grid,grid); Z=np.array([[f(np.array([u,v])) for u in grid] for v in grid])
    fig=go.Figure(go.Contour(x=grid,y=grid,z=Z,colorscale="Viridis")); fig.add_trace(go.Scatter(x=result.path[:,0],y=result.path[:,1],mode="lines+markers",line=dict(color="#315DBA",width=3),name="trajectory")); fig.update_layout(height=470,paper_bgcolor="#F8F9FC",font_color="#172C49"); st.plotly_chart(fig,use_container_width=True)
    c1,c2,c3=st.columns(3); c1.metric("Initial loss",f"{result.values[0]:.4g}"); c2.metric("Final loss",f"{result.values[-1]:.4g}"); c3.metric("Status",result.status)
    st.plotly_chart(go.Figure(go.Scatter(y=result.values,mode="lines")).update_layout(title="Loss by iteration",paper_bgcolor="#F8F9FC",font_color="#172C49"),use_container_width=True)
with t[2]:
    st.write("Reach a loss below 0.001 on the convex quadratic using fewer than 100 steps.")
    if st.button("Check Arena challenge"):
        r=gradient_descent(quadratic,quadratic_grad,[-3,3],lr,100,1e-5)
        award("gradient-arena",100) if r.values[-1]<.001 and len(r.path)-1<100 else st.error("Choose a learning rate in the experiment that reaches the target within 100 steps.")
with t[3]: st.write("`gradient_descent` is a from-scratch fixed-step implementation. It detects non-finite values and large iterates; it does not promise a global minimum on non-convex surfaces.")
st.markdown("## Critical Point Detective")
st.markdown("Prerequisites: [gradients](#lesson-gradient) · [stationary points and curvature](#lesson-hessian).")
u=tabs()
with u[0]: st.latex(r"D=f_{xx}f_{yy}-(f_{xy})^2"); st.write("At a stationary point, positive-definite curvature means a local minimum; negative-definite means a maximum; mixed curvature means a saddle. A zero/degenerate Hessian is inconclusive.")
with u[1]:
    kind=st.selectbox("Case",["Bowl", "Saddle", "Flat quartic"],key="critcase"); cases={"Bowl":(quadratic,quadratic_grad),"Saddle":(lambda x:x[0]**2-x[1]**2,lambda x:np.array([2*x[0],-2*x[1]])),"Flat quartic":(lambda x:x[0]**4+x[1]**4,lambda x:np.array([4*x[0]**3,4*x[1]**3]))}; f2,g2=cases[kind]; H=hessian(f2,np.zeros(2)); st.write("Hessian at (0, 0)"); st.code(np.array2string(H,precision=3)); st.write("Eigenvalues:",np.linalg.eigvalsh(H)); st.info(classify_critical_point(f2,g2,[0,0]))
with u[2]:
    answer=st.radio("Classify f(x,y)=x²−y² at (0,0)",["local minimum","local maximum","saddle point","inconclusive"],key="critanswer")
    if st.button("Submit classification"):
        award("critical-detective",75) if answer=="saddle point" else st.error("Check the signs of the Hessian eigenvalues.")
with u[3]: st.write("The engine uses central differences for a numerical Hessian and checks stationarity before classification. In data science, Hessian information describes local loss curvature but can be costly at scale.")
