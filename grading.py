def grade(score):
    if score < 0 or score > 100:
        raise ValueError("Score must be between 0 and 100")

    if score >= 70:
        return "A"
    elif score >= 60:
        return "B"
    elif score >= 50:
        return "C"
    elif score >= 45:
        return "D"
    elif score >= 40:
        return "E"
    else:
        return "F"
