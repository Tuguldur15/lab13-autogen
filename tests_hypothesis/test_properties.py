from hypothesis import example, given, strategies as st
import pytest
import calc


# 1. Гаралтын олонлогийн шинж (Output set)
@given(score=st.floats(min_value=0, max_value=100, allow_nan=False))
def test_letter_grade_in_valid_set(score):
    assert calc.letter_grade(score) in {"A", "B", "C", "D", "F"}


# 2. Монотон шинж (Monotonicity)
@given(
    s1=st.floats(min_value=0, max_value=100, allow_nan=False),
    s2=st.floats(min_value=0, max_value=100, allow_nan=False),
)
def test_letter_grade_monotonic(s1, s2):
    order = {"F": 0, "D": 1, "C": 2, "B": 3, "A": 4}
    low, high = min(s1, s2), max(s1, s2)
    assert order[calc.letter_grade(low)] <= order[calc.letter_grade(high)]


# 3. Метаморф шинж — эрэмбэ өөрчлөгдөхөд GPA хэвээр байх (Permutation invariance)
@given(
    scores=st.lists(
        st.floats(min_value=0, max_value=100, allow_nan=False),
        min_size=1,
        max_size=10,
    )
)
def test_gpa_permutation_invariant(scores):
    assert calc.gpa(scores) == pytest.approx(calc.gpa(list(reversed(scores))))


# 4. Муж / Инвариант шинж (Range & violation invariant)
@given(
    gpa_val=st.floats(min_value=0.0, max_value=4.0, allow_nan=False),
    credits=st.integers(min_value=0, max_value=30),
    has_violation=st.booleans(),
)
def test_scholarship_range_and_violation(gpa_val, credits, has_violation):
    res = calc.scholarship(gpa_val, credits, has_violation)
    assert res in {0, 50, 70, 100}
    if has_violation:
        assert res == 0


# 5. Алдааны гэрээ — талбар бүрд спекийн мужаас гадуур утга өгөхөд ValueError гарах ёстой
@pytest.mark.xfail(
    strict=True,
    reason="Seeded bug: calc.total_score allows lab up to 50 instead of spec 0..40",
)
@example(
    field="lab",
    bad_low=-1,
    bad_high=1,
    go_high=True,
    att=0,
    lab=0,
    q1=0,
    q2=0,
    exam=0,
)
@given(
    field=st.sampled_from(["att", "lab", "quiz1", "quiz2", "exam"]),
    bad_low=st.integers(min_value=-50, max_value=-1),
    bad_high=st.integers(min_value=1, max_value=60),
    go_high=st.booleans(),
    att=st.integers(0, 10),
    lab=st.integers(0, 40),
    q1=st.integers(0, 10),
    q2=st.integers(0, 10),
    exam=st.integers(0, 30),
)
def test_total_score_out_of_range_raises(field, bad_low, bad_high, go_high, att, lab, q1, q2, exam):
    limits = {"att": 10, "lab": 40, "quiz1": 10, "quiz2": 10, "exam": 30}
    vals = {"att": att, "lab": lab, "quiz1": q1, "quiz2": q2, "exam": exam}
    vals[field] = limits[field] + bad_high if go_high else bad_low
    with pytest.raises(ValueError):
        calc.total_score(vals["att"], vals["lab"], vals["quiz1"], vals["quiz2"], vals["exam"])


# 6. Хүчинтэй оролтын пост-нөхцөл (Post-condition: 0 <= total <= 100)
@given(
    att=st.integers(0, 10),
    lab=st.integers(0, 40),
    q1=st.integers(0, 10),
    q2=st.integers(0, 10),
    exam=st.integers(0, 30),
)
def test_total_score_valid_postcondition(att, lab, q1, q2, exam):
    total = calc.total_score(att, lab, q1, q2, exam)
    assert 0 <= total <= 100
