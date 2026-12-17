import pytest
from calc import letter_grade, gpa, scholarship, total_score


def test_letter_grade_boundaries():
    assert letter_grade(95) == "A"
    assert letter_grade(85) == "B"
    assert letter_grade(75) == "C"
    assert letter_grade(65) == "D"
    assert letter_grade(50) == "F"
    with pytest.raises(ValueError):
        letter_grade(-1)
    with pytest.raises(ValueError):
        letter_grade(101)


def test_gpa_and_scholarship():
    assert gpa([95, 85, 75]) == pytest.approx(3.0)
    with pytest.raises(ValueError):
        gpa([])
    assert scholarship(3.9, 15, False) == 100
    assert scholarship(3.5, 12, False) == 70
    assert scholarship(3.1, 10, False) == 50
    assert scholarship(3.9, 15, True) == 0


@pytest.mark.xfail(strict=True, reason="lab 0..40 байх ёстой, код 50 хүртэл зөвшөөрнө")
def test_total_score_valid():
    assert total_score(10, 40, 10, 10, 30) == 100
    with pytest.raises(ValueError):
        total_score(10, 45, 10, 10, 30)
