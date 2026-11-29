"""Numerical tools used by the multivariable calculus activities."""
from __future__ import annotations
from dataclasses import dataclass
from typing import Callable, Optional
import numpy as np

Array = np.ndarray

def quadratic(x: Array) -> float: return float(np.dot(x, x))
def quadratic_grad(x: Array) -> Array: return 2 * np.asarray(x, dtype=float)
def anisotropic(x: Array) -> float: return float(4*x[0]**2 + .5*x[1]**2)
def anisotropic_grad(x: Array) -> Array: return np.array([8*x[0], x[1]], float)
def rosenbrock(x: Array) -> float: return float((1-x[0])**2 + 100*(x[1]-x[0]**2)**2)
def rosenbrock_grad(x: Array) -> Array: return np.array([-2*(1-x[0])-400*x[0]*(x[1]-x[0]**2), 200*(x[1]-x[0]**2)])
def himmelblau(x: Array) -> float: return float((x[0]**2+x[1]-11)**2 + (x[0]+x[1]**2-7)**2)
def himmelblau_grad(x: Array) -> Array:
    a, b = x[0]**2+x[1]-11, x[0]+x[1]**2-7
    return np.array([4*x[0]*a+2*b, 2*a+4*x[1]*b])

FUNCTIONS = {
    "Convex quadratic": (quadratic, quadratic_grad, np.array([0., 0.])),
    "Anisotropic quadratic": (anisotropic, anisotropic_grad, np.array([0., 0.])),
    "Rosenbrock": (rosenbrock, rosenbrock_grad, np.array([1., 1.])),
    "Himmelblau (non-convex)": (himmelblau, himmelblau_grad, None),
}

def finite_difference_gradient(f: Callable[[Array], float], x: Array, h: float = 1e-5) -> Array:
    """Central finite-difference gradient."""
    if h <= 0: raise ValueError("h must be positive")
    x = np.asarray(x, dtype=float); out = np.empty_like(x)
    for i in range(len(x)):
        d = np.zeros_like(x); d[i] = h
        out[i] = (f(x+d)-f(x-d))/(2*h)
    return out

@dataclass
class DescentResult:
    path: Array; values: Array; gradients: Array; status: str

def gradient_descent(f: Callable[[Array], float], grad: Callable[[Array], Array], start: Array,
                     learning_rate: float, max_iter: int = 200, tolerance: float = 1e-6) -> DescentResult:
    """Basic fixed-step gradient descent, with explicit divergence checks."""
    if not np.isfinite(learning_rate) or not np.isfinite(tolerance) or learning_rate <= 0 or max_iter < 1 or tolerance <= 0: raise ValueError("invalid optimization parameters")
    x = np.asarray(start, dtype=float).copy(); path=[x.copy()]; values=[f(x)]; grads=[]; status="maximum iterations reached"
    for _ in range(max_iter):
        g=np.asarray(grad(x), dtype=float); grads.append(g)
        if not np.all(np.isfinite(g)) or not np.isfinite(values[-1]) or np.linalg.norm(x)>1e8:
            status="diverged"; break
        if np.linalg.norm(g) < tolerance: status="converged"; break
        x = x-learning_rate*g; path.append(x.copy()); values.append(f(x))
        if not np.isfinite(values[-1]) or not np.all(np.isfinite(x)) or np.linalg.norm(x)>1e8:
            status="diverged"; break
    return DescentResult(np.asarray(path), np.asarray(values), np.asarray(grads), status)

def hessian(f: Callable[[Array], float], x: Array, h: float=1e-4) -> Array:
    x=np.asarray(x,float); n=len(x); H=np.zeros((n,n)); fx=f(x)
    for i in range(n):
        ei=np.zeros(n); ei[i]=h
        H[i,i]=(f(x+ei)-2*fx+f(x-ei))/h**2
        for j in range(i):
            ej=np.zeros(n); ej[j]=h
            H[i,j]=H[j,i]=(f(x+ei+ej)-f(x+ei-ej)-f(x-ei+ej)+f(x-ei-ej))/(4*h*h)
    return H

def classify_critical_point(f: Callable[[Array], float], grad: Callable[[Array], Array], point: Array, tol: float=1e-5) -> str:
    """Classify only stationary candidates using Hessian eigenvalue signs."""
    if np.linalg.norm(grad(np.asarray(point,float))) > tol: return "not stationary"
    ev=np.linalg.eigvalsh(hessian(f, point))
    if np.all(ev > tol): return "local minimum"
    if np.all(ev < -tol): return "local maximum"
    if np.any(ev > tol) and np.any(ev < -tol): return "saddle point"
    return "inconclusive"
