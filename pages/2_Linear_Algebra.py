import streamlit as st
import numpy as np
import plotly.graph_objects as go
from PIL import Image, UnidentifiedImageError
from ui import setup,header,tabs,award
from math_engine.linear_algebra import *
from lessons import curriculum
setup("MathLab · Linear Algebra"); header("WORLD 02","Linear Algebra","Transform geometry, inspect eigenstructure, and compress an image with low-rank structure.")
curriculum("linear")
st.markdown("## Matrix Morph")
if st.button("Study vectors and matrices", key="matrix_curriculum"):
    st.session_state["curriculum_track"]="Linear Algebra"
    st.session_state["curriculum_module"]="Matrices"
    st.session_state["curriculum_lesson"]="matrices"
    st.switch_page("pages/0_Curriculum.py")
st.markdown("Prerequisites: [vectors and basis directions](#lesson-vectors) · [matrices and determinants](#lesson-matrices). Open the relevant lesson above to read it.")
t=tabs()
with t[0]: st.write("A matrix maps every vector in a coordinate system. Its determinant gives signed area scaling; zero determinant means the plane has collapsed onto a line or point.")
with t[1]:
    c=st.columns(4); vals=[c[i].number_input(label,-3.,3.,1. if i in(0,3) else 0.,.1,key=f"m{i}") for i,label in enumerate(["a","b","c","d"])]; A=np.array(vals).reshape(2,2); square=np.array([[-1,-1],[1,-1],[1,1],[-1,1],[-1,-1]]); out=transform_points(A,square); fig=go.Figure(); fig.add_trace(go.Scatter(x=square[:,0],y=square[:,1],fill="toself",name="original")); fig.add_trace(go.Scatter(x=out[:,0],y=out[:,1],fill="toself",name="transformed")); fig.update_layout(height=450,yaxis_scaleanchor="x",paper_bgcolor="#F8F9FC",font_color="#172C49"); st.plotly_chart(fig,use_container_width=True); st.metric("det(A)",f"{determinant_2x2(A):.3f}"); st.write("Eigenvalues:",np.linalg.eigvals(A))
with t[2]:
    targets={"Reflection":(np.array([[-1.,0.],[0.,1.]]),"Mirror the shape across the y-axis."),"Quarter turn":(np.array([[0.,-1.],[1.,0.]]),"Rotate the shape 90° counterclockwise."),"Shear":(np.array([[1.,1.],[0.,1.]]),"Move each point horizontally by its y-coordinate.")}
    challenge=st.selectbox("Choose a target",list(targets),key="morph_target")
    target,description=targets[challenge]; st.write(description + " Adjust your matrix in Experiment, then check your result here.")
    source=np.array([[0.,0.],[1.,0.],[0.,1.],[1.,1.]])
    desired=transform_points(target,source); current=transform_points(A,source)
    error=transformation_score(A,source,desired)
    fig=go.Figure([go.Scatter(x=desired[:,0],y=desired[:,1],mode="markers",name="target",marker=dict(color="#168579",size=12,symbol="diamond")),go.Scatter(x=current[:,0],y=current[:,1],mode="markers",name="your points",marker=dict(color="#315DBA",size=9))])
    fig.update_layout(height=320,xaxis_title="x",yaxis_title="y",yaxis_scaleanchor="x",paper_bgcolor="#F8F9FC",font_color="#172C49")
    st.plotly_chart(fig,use_container_width=True,key="morph_challenge_plot")
    st.caption(f"Vertex root-mean-square coordinate error: {error:.3f}. Target: below 0.05.")
    with st.expander("Hint"):
        st.write("The first column of your matrix is where (1,0) lands; the second is where (0,1) lands. Compare the colored points.")
    if st.button("Check morph",key="morph_check"):
        award(f"matrix-morph-{challenge}",100) if error<.05 else st.info("Not quite: compare where each basis vector lands and adjust the matrix.")
with t[3]: st.write("Matrix multiplication is implemented with explicit loops for study. Eigenvalues use NumPy because complex cases and numerical stability matter in production.")
st.markdown("## Image Compression Lab")
st.markdown("Prerequisites: [matrices](#lesson-matrices) · [projections and orthogonality](#lesson-projection) · [rank and SVD](#lesson-svd).")
u=tabs()
with u[0]: st.latex(r"A_k=U_k\Sigma_kV_k^T"); st.write("SVD retains the directions carrying the most squared signal energy. This is closely related to PCA and dimensionality reduction.")
with u[1]:
    file=st.file_uploader("Upload an image",type=["png","jpg","jpeg"])
    try:
        im=Image.open(file).convert("L") if file else Image.fromarray(np.uint8(np.outer(np.linspace(0,255,160),np.ones(220))*.6+np.outer(np.ones(160),np.linspace(0,80,220))))
    except (UnidentifiedImageError, OSError, ValueError, Image.DecompressionBombError):
        st.error("The image could not be read. Please upload a valid PNG or JPEG.")
        st.stop()
    arr=np.asarray(im.resize((220,160)),float); k=st.slider("Rank k",1,min(arr.shape),20,key="rank"); data=compression_metrics(arr,k); a,b,c=st.columns(3); a.image(arr,caption="Original",clamp=True); b.image(data["reconstruction"],caption="Rank-k reconstruction",clamp=True); c.image(abs(arr-data["reconstruction"]),caption="Absolute error",clamp=True); st.metric("Retained energy",f"{data['energy']:.1%}"); st.metric("Theoretical factor storage / original",f"{data['ratio']:.1%}"); st.plotly_chart(go.Figure(go.Scatter(y=data['singular_values'])).update_layout(title="Singular value spectrum",paper_bgcolor="#F8F9FC",font_color="#172C49"),use_container_width=True)
with u[2]:
    st.write("Compression budget: retain at most 20% of the original matrix-factor storage while keeping ≥ 90% energy.")
    if st.button("Check compression budget"):
        award("compression-lab",100) if data["ratio"] <= .20 and data["energy"] >= .90 else st.info("Adjust k to trade factor storage against retained signal energy.")
with u[3]: st.write("NumPy supplies SVD; the rank-k reconstruction and metrics are composed transparently. Factor storage is theoretical, not a claim about PNG/JPEG file sizes.")
