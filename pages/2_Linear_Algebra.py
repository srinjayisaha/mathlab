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
    c=st.columns(4); vals=[c[i].number_input(label,-3.,3.,1. if i in(0,3) else 0.,.1,key=f"m{i}") for i,label in enumerate(["a","b","c","d"])]; A=np.array(vals).reshape(2,2); square=np.array([[-1,-1],[1,-1],[1,1],[-1,1],[-1,-1]]); out=transform_points(A,square); fig=go.Figure(); fig.add_trace(go.Scatter(x=square[:,0],y=square[:,1],fill="toself",name="original")); fig.add_trace(go.Scatter(x=out[:,0],y=out[:,1],fill="toself",name="transformed")); fig.update_layout(height=450,yaxis_scaleanchor="x",paper_bgcolor="#0B1120",font_color="#F1F5F9"); st.plotly_chart(fig,use_container_width=True); st.metric("det(A)",f"{determinant_2x2(A):.3f}"); st.write("Eigenvalues:",np.linalg.eigvals(A))
with t[2]:
    st.write("Target: reflect across the y-axis. Set A to [[-1, 0], [0, 1]].")
    if st.button("Check morph"):
        award("matrix-morph",100) if np.allclose(A,[[-1,0],[0,1]],atol=.08) else st.error("Use the target reflection matrix.")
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
    arr=np.asarray(im.resize((220,160)),float); k=st.slider("Rank k",1,min(arr.shape),20,key="rank"); data=compression_metrics(arr,k); a,b,c=st.columns(3); a.image(arr,caption="Original",clamp=True); b.image(data["reconstruction"],caption="Rank-k reconstruction",clamp=True); c.image(abs(arr-data["reconstruction"]),caption="Absolute error",clamp=True); st.metric("Retained energy",f"{data['energy']:.1%}"); st.metric("Theoretical factor storage / original",f"{data['ratio']:.1%}"); st.plotly_chart(go.Figure(go.Scatter(y=data['singular_values'])).update_layout(title="Singular value spectrum",paper_bgcolor="#0B1120",font_color="#F1F5F9"),use_container_width=True)
with u[2]:
    st.write("Compression budget: retain at most 20% of the original matrix-factor storage while keeping ≥ 90% energy.")
    if st.button("Check compression budget"):
        award("compression-lab",100) if data["ratio"] <= .20 and data["energy"] >= .90 else st.info("Adjust k to trade factor storage against retained signal energy.")
with u[3]: st.write("NumPy supplies SVD; the rank-k reconstruction and metrics are composed transparently. Factor storage is theoretical, not a claim about PNG/JPEG file sizes.")
