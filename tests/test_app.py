"""Smoke tests for the actual Streamlit entry point and world pages."""
from pathlib import Path
import pytest
from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parents[1]

@pytest.mark.parametrize("page", ["app.py", "pages/1_Calculus.py", "pages/2_Linear_Algebra.py", "pages/3_Statistics.py", "pages/0_Curriculum.py", "pages/5_Resources.py", "pages/6_Lesson_Index.py"])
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
    assert any("Gradient descent" in item.label for item in app.expander)

def test_lesson_index_search():
    app = AppTest.from_file(str(ROOT / "pages/6_Lesson_Index.py")).run(timeout=45)
    app.text_input(key="index_search").set_value("bayes").run(timeout=45)
    assert not app.exception
    assert len([button for button in app.button if button.key and button.key.startswith("index-")]) == 1
    assert app.button(key="index-bayes").label == "Open lesson"

def test_matrix_challenge_awards_once():
    app = AppTest.from_file(str(ROOT / "pages/2_Linear_Algebra.py")).run(timeout=45)
    app.number_input(key="m0").set_value(-1.0).run(timeout=45)
    app.button(key="morph_check").click().run(timeout=45)
    assert app.session_state["points"] == 100
    app.button(key="morph_check").click().run(timeout=45)
    assert app.session_state["points"] == 100
