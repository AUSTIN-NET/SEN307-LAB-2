import pytest
from grading import grade


# Standard Boundary Value Analysis (BVA) tests
@pytest.mark.parametrize(
    "score, expected",
    [
        (0, "F"),
        (1, "F"),
        (39, "F"),
        (40, "E"),
        (41, "E"),
        (44, "E"),
        (45, "D"),
        (46, "D"),
        (49, "D"),
        (50, "C"),
        (51, "C"),
        (59, "C"),
        (60, "B"),
        (61, "B"),
        (69, "B"),
        (70, "A"),
        (71, "A"),
        (99, "A"),
        (100, "A"),
    ],
)
def test_standard_boundary_value_analysis(score, expected):
    assert grade(score) == expected


# Robust Boundary Value Analysis (BVA) tests — values outside 0-100
@pytest.mark.parametrize("score", [-1, 101])
def test_robust_boundary_value_analysis(score):
    with pytest.raises(ValueError):
        grade(score)
