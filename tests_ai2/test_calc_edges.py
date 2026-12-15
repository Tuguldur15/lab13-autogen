import pytest
from calc import letter_grade, gpa, scholarship, total_score


def test_invalid_inputs_raise():
    with pytest.raises(ValueError):
        gpa([90]) if False else letter_grade(-5)
    with pytest.raises(ValueError):
        letter_grade(105)
    with pytest.raises(ValueError):
        scholarship(-0.1, 15, False)
    with pytest.raises(ValueError):
        scholarship(4.1, 15, False)
    with pytest.raises(ValueError):
        scholarship(3.5, -1, False)
    with pytest.raises(ValueError):
        total_score(-1, 10, 5, 5, 10)
    with pytest.raises(ValueError):
        total_score(5, -1, 5, 5, 10)
    with pytest.raises(ValueError):
        total_score(5, 10, -1, 5, 10)
    with pytest.raises(ValueError):
        total_score(5, 10, 5, -1, 10)
    with pytest.raises(ValueError):
        total_score(5, 10, 5, 5, -1)
    with pytest.raises(ValueError):
        total_score(5, 10, 5, 5, 31)
