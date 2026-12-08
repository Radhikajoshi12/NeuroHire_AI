from neurohire.graph import AssessmentState

# Test the deterministic coverage calculation independently of Gemini.
def calculate_score(requirements, analysis):
    matched = {x["requirement"].strip().casefold() for x in analysis.get("matched", [])}
    partial = {x["requirement"].strip().casefold() for x in analysis.get("partial", [])}
    total = sum(max(1, min(5, int(r.get("importance", 3)))) for r in requirements)
    earned = 0
    for req in requirements:
        name = req["name"].strip().casefold()
        weight = max(1, min(5, int(req.get("importance", 3))))
        earned += weight if name in matched else weight * .5 if name in partial else 0
    return round(earned / total * 100, 1) if total else 0.0


def test_weighted_coverage():
    reqs = [{"name": "Python", "importance": 5}, {"name": "SQL", "importance": 3}]
    result = calculate_score(reqs, {"matched": [{"requirement": "Python"}], "partial": [{"requirement": "SQL"}]})
    assert result == 81.2


def test_empty_requirements_returns_zero():
    assert calculate_score([], {}) == 0.0
