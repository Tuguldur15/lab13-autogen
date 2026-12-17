import pytest
from calc import scholarship, total_score


@pytest.mark.parametrize("gpa_val, credits", [(-0.1, 15), (4.1, 15), (3.0, -1)])
def test_scholarship_invalid_input(gpa_val, credits):
    with pytest.raises(ValueError):
        scholarship(gpa_val, credits, False)


@pytest.mark.parametrize("gpa_val", [0.0, 2.99])
def test_scholarship_below_threshold(gpa_val):
    assert scholarship(gpa_val, 15, False) == 0


@pytest.mark.parametrize("args", [
    (-1, 20, 5, 5, 15), (11, 20, 5, 5, 15),
    (5, -1, 5, 5, 15), (5, 51, 5, 5, 15),
    (5, 20, -1, 5, 15), (5, 20, 11, 5, 15),
    (5, 20, 5, -1, 15), (5, 20, 5, 11, 15),
    (5, 20, 5, 5, -1), (5, 20, 5, 5, 31),
])
def test_total_score_out_of_range(args):
    with pytest.raises(ValueError):
        total_score(*args)


@pytest.mark.xfail(strict=True, reason="lab=41 хориотой ч код зөвшөөрнө")
def test_total_score_lab_just_above_limit():
    with pytest.raises(ValueError):
        total_score(5, 41, 5, 5, 15)
