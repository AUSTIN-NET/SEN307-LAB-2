from eligibility import eligible


# Equivalence Partitioning (EP) tests — one representative value per class
def test_invalid_age_below_range():
    assert eligible(15) == False


def test_valid_age():
    assert eligible(25) == True


def test_invalid_age_above_range():
    assert eligible(65) == False
