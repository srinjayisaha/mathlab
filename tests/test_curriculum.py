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
    page = Path(__file__).resolve().parents[1] / "pages/0_Curriculum.py"
    app = AppTest.from_file(str(page)).run(timeout=45)
    app.selectbox(key="curriculum_track").select("Mathematical Foundations").run(timeout=45)
    app.selectbox(key="curriculum_module").select("Mathematical Language and Notation").run(timeout=45)
    assert not app.exception
    assert any("planned" in info.value for info in app.info)

def test_prerequisite_navigation_and_review_mark():
    from pathlib import Path
    from streamlit.testing.v1 import AppTest
    app=AppTest.from_file(str(Path(__file__).resolve().parents[1] / "pages/0_Curriculum.py")).run(timeout=45)
    app.selectbox(key="curriculum_track").select("Computational and Numerical Mathematics").run(timeout=45)
    app.selectbox(key="curriculum_module").select("Optimization Algorithms").run(timeout=45)
    app.button(key="prereq-gradient-descent-functions").click().run(timeout=45)
    assert not app.exception
    assert app.title[0].value == "Functions and Graphs"
    app.checkbox(key="completed-functions").check().run(timeout=45)
    assert "functions" in app.session_state["curriculum_completed"]

@pytest.mark.parametrize("subject,module,title", [
    ("Linear Algebra", "Vector Foundations", "Vectors and Linear Combinations"),
    ("Linear Algebra", "Matrices", "Matrices as Transformations"),
    ("Probability and Statistics", "Probability Foundations", "Conditional Probability"),
    ("Probability and Statistics", "Bayesian Statistics", "Bayes and Base Rates"),
    ("Probability and Statistics", "Random Variables", "Random Variables and Expectation"),
    ("Probability and Statistics", "Sampling and Limit Theorems", "Sampling Distributions"),
    ("Mathematical Foundations of Data Science", "Linear Regression from Three Perspectives", "Least Squares and Projection"),
    ("Mathematical Foundations", "Algebra", "Linear Equations"),
    ("Calculus and Multivariable Calculus", "Integration", "Area and Definite Integrals"),
    ("Computational and Numerical Mathematics", "Numerical Methods", "Numerical Differentiation"),
])
def test_added_lessons_render(subject,module,title):
    from pathlib import Path
    from streamlit.testing.v1 import AppTest
    app=AppTest.from_file(str(Path(__file__).resolve().parents[1] / "pages/0_Curriculum.py")).run(timeout=45)
    app.selectbox(key="curriculum_track").select(subject).run(timeout=45)
    app.selectbox(key="curriculum_module").select(module).run(timeout=45)
    assert not app.exception
    assert app.title[0].value == title

def test_worked_examples_for_new_lessons():
    from math_engine.statistics import posterior
    from math_engine.linear_algebra import determinant_2x2, transform_points
    assert posterior(.01,.9,.95)==pytest.approx(90/585)
    assert np.allclose(transform_points(np.diag([2,3]),[[1,1]]),[[2,3]])
    assert determinant_2x2(np.diag([2,3]))==6
    from math_engine.statistics import ols_fit
    assert ols_fit([0,1,2],[1,3,5]) == pytest.approx((2,1))
    assert np.sqrt(.5*.5/25)==pytest.approx(.1)

def test_new_lesson_examples():
    from math_engine.calculus import finite_difference_gradient
    assert (11-3)/2 == 4
    assert 2**2/2 == 2
    assert finite_difference_gradient(quadratic,np.array([2.,0.]),h=.1) == pytest.approx([4,0])
