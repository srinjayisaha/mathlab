import numpy as np
import pytest
from math_engine.statistics import *
def test_ols_matches_numpy():
    x,y=generate_regression_data(seed=2); a,b=ols_fit(x,y); assert np.allclose([a,b],np.linalg.lstsq(np.c_[x,np.ones(len(x))],y,rcond=None)[0])
def test_mse_and_gradients():
    assert mse([1,2],[1,4])==2; assert regression_gradients(np.array([1,2]),np.array([2,4]),2,0)==(0.,0.)
def test_bayes_and_simulation():
    p=posterior(.01,.9,.95); sim,_=bayes_simulation(.01,.9,.95,200000,1); assert abs(p-sim)<.01
def test_invalid_probability():
    with pytest.raises(ValueError): posterior(1.1,.9,.9)
    with pytest.raises(ValueError): posterior(0.,1.,1.)
def test_no_simulated_positives_is_undefined():
    assert bayes_simulation(0.,1.,1.,100,1)==(None,0)
def test_mse_rejects_empty_or_nonfinite_data():
    with pytest.raises(ValueError): mse([],[])
    with pytest.raises(ValueError): mse([np.nan],[1.])
def test_reproducible_data(): assert np.array_equal(generate_regression_data(seed=7)[1],generate_regression_data(seed=7)[1])
