import numpy as np
import pytest
from math_engine.calculus import *
def test_analytic_gradient_matches_finite_difference():
    x=np.array([.7,-1.2]); assert np.allclose(rosenbrock_grad(x),finite_difference_gradient(rosenbrock,x),atol=1e-4)
def test_convex_descent_converges():
    r=gradient_descent(quadratic,quadratic_grad,[4,-3],.2,100); assert r.status=="converged" and quadratic(r.path[-1])<1e-10
def test_invalid_rate():
    with pytest.raises(ValueError): gradient_descent(quadratic,quadratic_grad,[1,1],0)
    with pytest.raises(ValueError): gradient_descent(quadratic,quadratic_grad,[1,1],float('nan'))
def test_divergence_on_last_iteration():
    assert gradient_descent(quadratic,quadratic_grad,[1,1],1e9,1).status == 'diverged'
def test_classification():
    assert classify_critical_point(quadratic,quadratic_grad,[0,0])=="local minimum"
    assert classify_critical_point(lambda x:x[0]**2-x[1]**2,lambda x:np.array([2*x[0],-2*x[1]]),[0,0])=="saddle point"
    assert classify_critical_point(lambda x:x[0]**4+x[1]**4,lambda x:np.array([4*x[0]**3,4*x[1]**3]),[0,0])=="inconclusive"
