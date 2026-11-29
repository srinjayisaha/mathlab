from dataclasses import replace
import numpy as np
import pytest
from curriculum.registry import LESSONS, validate_registry
from math_engine.calculus import gradient_descent, quadratic, quadratic_grad

def test_registry_integrity():
    assert validate_registry()
    with pytest.raises(ValueError, match="duplicate"):
        validate_registry((LESSONS[0], LESSONS[0]))
    with pytest.raises(ValueError, match="missing prerequisite"):
        validate_registry((replace(LESSONS[0], prerequisites=("missing",)),))
    with pytest.raises(ValueError, match="cyclic"):
        validate_registry((replace(LESSONS[0], prerequisites=(LESSONS[0].id,)),))

def test_gradient_descent_worked_example():
    result=gradient_descent(quadratic,quadratic_grad,np.array([4.,0.]),.15,8,1e-12)
    assert result.path[-1,0] == pytest.approx(4*.7**8)
    assert result.values[-1] == pytest.approx((4*.7**8)**2)

def test_gradient_descent_divergence_example():
    result=gradient_descent(quadratic,quadratic_grad,np.array([2.,0.]),1.1,3,1e-12)
    assert np.allclose(result.path[:,0], [2.,-2.4,2.88,-3.456])

def test_planned_module_navigation():
    from pathlib import Path
    from streamlit.testing.v1 import AppTest
    page = Path(__file__).resolve().parents[1] / "pages/4_Curriculum.py"
    app = AppTest.from_file(str(page)).run(timeout=45)
    app.selectbox(key="curriculum_track").select("Mathematical Foundations").run(timeout=45)
    assert not app.exception
    assert any("planned" in info.value for info in app.info)

def test_prerequisite_navigation_and_review_mark():
    from pathlib import Path
    from streamlit.testing.v1 import AppTest
    app=AppTest.from_file(str(Path(__file__).resolve().parents[1] / "pages/4_Curriculum.py")).run(timeout=45)
    app.button(key="prereq-gradient-descent-functions").click().run(timeout=45)
    assert not app.exception
    assert app.title[0].value == "Functions and Graphs"
    app.checkbox(key="completed-functions").check().run(timeout=45)
    assert "functions" in app.session_state["curriculum_completed"]
