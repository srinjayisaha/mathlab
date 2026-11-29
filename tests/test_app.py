"""Smoke tests for the actual Streamlit entry point and world pages."""
from pathlib import Path
import pytest
from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parents[1]

@pytest.mark.parametrize("page", ["app.py", "pages/1_Calculus.py", "pages/2_Linear_Algebra.py", "pages/3_Statistics.py", "pages/0_Curriculum.py"])
def test_page_renders(page):
    app = AppTest.from_file(str(ROOT / page)).run(timeout=45)
    assert not app.exception

def test_home_offers_curriculum_before_practice():
    app = AppTest.from_file(str(ROOT / "app.py")).run(timeout=45)
    assert not app.exception
    assert app.button(key="home_start").label == "Start with functions"
    assert app.button(key="practice-1_Calculus").label == "Calculus games"
