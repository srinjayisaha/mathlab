import numpy as np
import pytest
from math_engine.linear_algebra import *
def test_multiply_and_determinant():
    a=np.array([[2,3],[4,5.]]); assert np.allclose(matrix_multiply(a,a),a@a); assert determinant_2x2(a)==np.linalg.det(a)
def test_identity_transform(): assert np.allclose(transform_points(np.eye(2),[[1,2],[-1,4]]),[[1,2],[-1,4]])
def test_rotation_and_singular():
    r=np.array([[0,-1],[1,0.]]); assert np.allclose(transform_points(r,[[1,0]])[0],[0,1]); assert determinant_2x2([[1,2],[2,4]])==0
def test_svd_quality_improves():
    a=np.arange(30.).reshape(5,6); assert compression_metrics(a,4)["mse"]<=compression_metrics(a,1)["mse"]
def test_invalid_rank():
    with pytest.raises(ValueError): rank_k_approximation(np.ones((2,2)),3)
def test_invalid_image_and_zero_energy():
    with pytest.raises(ValueError): rank_k_approximation(np.array([1.,2.]),1)
    with pytest.raises(ValueError): rank_k_approximation(np.array([[np.nan]]),1)
    result=compression_metrics(np.zeros((3,4)),1)
    assert result['mse']==0 and result['energy']==1
