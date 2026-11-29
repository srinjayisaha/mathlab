"""Foundational linear-algebra computations for MathLab."""
from __future__ import annotations
import numpy as np

def matrix_multiply(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    a=np.asarray(a,float); b=np.asarray(b,float)
    if a.ndim!=2 or b.ndim!=2 or a.shape[1]!=b.shape[0]: raise ValueError("incompatible matrix shapes")
    out=np.zeros((a.shape[0],b.shape[1]))
    for i in range(a.shape[0]):
        for j in range(b.shape[1]): out[i,j]=sum(a[i,k]*b[k,j] for k in range(a.shape[1]))
    return out
def determinant_2x2(a: np.ndarray) -> float:
    a=np.asarray(a,float)
    if a.shape!=(2,2): raise ValueError("expected a 2×2 matrix")
    return float(a[0,0]*a[1,1]-a[0,1]*a[1,0])
def transform_points(a: np.ndarray, points: np.ndarray) -> np.ndarray:
    return matrix_multiply(np.asarray(a,float), np.asarray(points,float).T).T
def transformation_score(a: np.ndarray, source: np.ndarray, target: np.ndarray) -> float:
    return float(np.sqrt(np.mean((transform_points(a,source)-np.asarray(target))**2)))
def rank_k_approximation(image: np.ndarray, k: int) -> tuple[np.ndarray, np.ndarray]:
    image=np.asarray(image,float)
    if image.ndim != 2 or not image.size or not np.all(np.isfinite(image)): raise ValueError("image must be a nonempty finite two-dimensional array")
    limit=min(image.shape)
    if not 1<=k<=limit: raise ValueError("k must be between 1 and min(image dimensions)")
    u,s,vt=np.linalg.svd(image, full_matrices=False)
    return (u[:,:k]*s[:k])@vt[:k,:], s
def compression_metrics(image: np.ndarray, k: int) -> dict:
    approx,s=rank_k_approximation(image,k); m,n=np.asarray(image).shape
    total=float(np.sum(s**2))
    return {"reconstruction":approx,"singular_values":s,"mse":float(np.mean((image-approx)**2)),
            "energy":float(np.sum(s[:k]**2)/total) if total else 1.0, "ratio":float((k*(m+n+1))/(m*n))}
