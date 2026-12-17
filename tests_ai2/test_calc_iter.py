import pytest
from calc import letter_grade, gpa, scholarship, total_score


# =========================
# letter_grade
# =========================

@pytest.mark.parametrize(
    "score, expected",
    [
        (0, "F"),
        (59.99, "F"),
        (60, "D"),
        (69.99, "D"),
        (70, "C"),
        (79.99, "C"),
        (80, "B"),
        (89.99, "B"),
        (90, "A"),
        (100, "A"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize("score", [-1, 100.01])
def test_letter_grade_invalid_score(score):
    with pytest.raises(ValueError):
        letter_grade(score)


# =========================
# gpa
# =========================

def test_gpa_empty_scores():
    with pytest.raises(ValueError):
        gpa([])


def test_gpa_all_grades():
    assert gpa([95, 85, 75, 65, 50]) == 2


def test_gpa_single_grade():
    assert gpa([90]) == 4


def test_gpa_invalid_score():
    with pytest.raises(ValueError):
        gpa([90, 105])


# =========================
# scholarship
# =========================

@pytest.mark.parametrize(
    "gpa_val, credits, violation, expected",
    [
        (3.8, 15, False, 100),
        (4.0, 20, False, 100),
        (3.79, 15, False, 70),
        (3.4, 12, False, 70),
        (3.4, 11, False, 50),
        (3.0, 0, False, 50),
        (2.99, 20, False, 0),
        (3.9, 20, True, 0),
        (0, 0, False, 0),
    ],
)
def test_scholarship_cases(gpa_val, credits, violation, expected):
    assert scholarship(gpa_val, credits, violation) == expected


@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        (-0.1, 15),
        (4.1, 15),
        (3.5, -1),
    ],
)
def test_scholarship_invalid_inputs(gpa_val, credits):
    with pytest.raises(ValueError):
        scholarship(gpa_val, credits, False)


# =========================
# total_score
# =========================

def test_total_score_valid_maximum():
    assert total_score(10, 40, 10, 10, 30) == 100


def test_total_score_valid_minimum():
    assert total_score(0, 0, 0, 0, 0) == 0


def test_total_score_normal():
    assert total_score(8, 35, 9, 8, 25) == 85


@pytest.mark.parametrize(
    "values",
    [
        (-1, 20, 5, 5, 15),
        (11, 20, 5, 5, 15),
        (5, -1, 5, 5, 15),
        (5, 51, 5, 5, 15),
        (5, 20, -1, 5, 15),
        (5, 20, 11, 5, 15),
        (5, 20, 5, -1, 15),
        (5, 20, 5, 11, 15),
        (5, 20, 5, 5, -1),
        (5, 20, 5, 5, 31),
    ],
)
def test_total_score_invalid_inputs(values):
    with pytest.raises(ValueError):
        total_score(*values)


# =========================
# Specification mismatch
# =========================

@pytest.mark.xfail(
    strict=True,
    reason="calc.py нь lab-ийн дээд хязгаарыг спецификацийн 40 биш 50 гэж шалгаж байна."
)
def test_total_score_lab_over_40():
    with pytest.raises(ValueError):
        total_score(10, 41, 10, 10, 30)


@pytest.mark.xfail(
    strict=True,
    reason="calc.py нь lab=50 үед 100-аас их нийлбэр буцааж байна."
)
def test_total_score_never_exceeds_100():
    assert total_score(10, 50, 10, 10, 30) <= 100


@pytest.mark.xfail(
    strict=True,
    reason="calc.py нь lab=50-ийг зөвшөөрч байгаа тул спецификацитай зөрчилдөнө."
)
def test_total_score_lab_boundary_50():
    with pytest.raises(ValueError):
        total_score(10, 50, 10, 10, 30)


def test_total_score_lab_boundary_40():
    assert total_score(10, 40, 10, 10, 30) == 100