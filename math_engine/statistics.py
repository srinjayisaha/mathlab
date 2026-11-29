"""Small, transparent statistics algorithms used by the games."""
from __future__ import annotations
import numpy as np

def generate_regression_data(n:int=60, slope:float=2., intercept:float=1., noise:float=1., seed:int=42):
    if n<2 or noise<0: raise ValueError("n must be at least 2 and noise nonnegative")
    rng=np.random.default_rng(seed); x=np.linspace(-5,5,n); return x, slope*x+intercept+rng.normal(0,noise,n)
def mse(y, pred):
    y=np.asarray(y,float); pred=np.asarray(pred,float)
    if y.shape!=pred.shape or y.size==0 or not np.all(np.isfinite(y)) or not np.all(np.isfinite(pred)): raise ValueError("inputs must be nonempty, finite, and have matching shapes")
    return float(np.mean((y-pred)**2))
def ols_fit(x,y):
    x=np.asarray(x,float); y=np.asarray(y,float); X=np.column_stack((x,np.ones_like(x)))
    beta=np.linalg.lstsq(X,y,rcond=None)[0]; return float(beta[0]),float(beta[1])
def regression_gradients(x,y,slope,intercept):
    r=slope*np.asarray(x)+intercept-np.asarray(y); return float(2*np.mean(r*x)),float(2*np.mean(r))
def regression_descent(x,y,lr=.02,iterations=200):
    if lr<=0 or iterations<1: raise ValueError("invalid descent parameters")
    b0=b1=0.; hist=[]
    for _ in range(iterations):
        g0,g1=regression_gradients(x,y,b0,b1); b0-=lr*g0; b1-=lr*g1; hist.append(mse(y,b0*np.asarray(x)+b1))
    return b0,b1,np.asarray(hist)
def posterior(prior:float, sensitivity:float, specificity:float, positive:bool=True)->float:
    if not all(0<=p<=1 for p in (prior,sensitivity,specificity)): raise ValueError("probabilities must be in [0, 1]")
    likelihood=sensitivity if positive else 1-sensitivity; false=1-specificity if positive else specificity
    denom=likelihood*prior+false*(1-prior)
    if denom==0: raise ValueError("evidence has zero probability")
    return likelihood*prior/denom
def bayes_simulation(prior,sensitivity,specificity,n=10000,seed=42):
    if n<1: raise ValueError("n must be positive")
    if not all(0<=p<=1 for p in (prior,sensitivity,specificity)): raise ValueError("probabilities must be in [0, 1]")
    rng=np.random.default_rng(seed); disease=rng.random(n)<prior; positive=np.where(disease,rng.random(n)<sensitivity,rng.random(n)<1-specificity)
    return float(np.mean(disease[positive])) if positive.any() else None, int(positive.sum())
