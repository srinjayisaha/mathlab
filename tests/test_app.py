"""Smoke tests for the actual Streamlit entry point and world pages."""
from pathlib import Path
import pytest
from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parents[1]

@pytest.mark.parametrize("page", ["app.py", "pages/1_Calculus.py", "pages/2_Linear_Algebra.py", "pages/3_Statistics.py", "pages/0_Curriculum.py", "pages/5_Resources.py"])
def test_page_renders(page):
    app = AppTest.from_file(str(ROOT / page)).run(timeout=45)
    assert not app.exception

def test_home_offers_curriculum_before_practice():
    app = AppTest.from_file(str(ROOT / "app.py")).run(timeout=45)
    assert not app.exception
    assert app.button(key="home_start").label == "Start learning"
    assert app.button(key="practice-1_Calculus").label == "Open lab"

def test_formula_search():
    app = AppTest.from_file(str(ROOT / "pages/5_Resources.py")).run(timeout=45)
    app.text_input[0].set_value("gradient").run(timeout=45)
    assert not app.exception
    assert any("Gradient descent" in item.value for item in app.markdown)
