import pytest
from hypothesis import given, strategies as st
from calc import letter_grade, gpa, scholarship, total_score


@given(score=st.floats(min_value=0, max_value=100, allow_nan=False))
def test_letter_grade_range_prop(score):
    g = letter_grade(score)
    assert g in {"A", "B", "C", "D", "F"}


@given(
    att=st.integers(0, 10),
    lab=st.integers(0, 40),
    q1=st.integers(0, 10),
    q2=st.integers(0, 10),
    exam=st.integers(0, 30),
)
def test_total_score_max_100_prop(att, lab, q1, q2, exam):
    total = total_score(att, lab, q1, q2, exam)
    assert 0 <= total <= 100


@given(
    gpa_val=st.floats(min_value=0.0, max_value=4.0, allow_nan=False),
    credits=st.integers(0, 30),
    has_violation=st.booleans(),
)
def test_scholarship_values_prop(gpa_val, credits, has_violation):
    award = scholarship(gpa_val, credits, has_violation)
    assert award in {0, 50, 70, 100}
