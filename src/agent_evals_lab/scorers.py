from __future__ import annotations


def score_output(output: str, expect: dict[str, object]) -> tuple[bool, str]:
    if "exact" in expect:
        expected = str(expect["exact"])
        if output.strip() != expected:
            return False, f"Expected exact output: {expected}"

    if "contains" in expect:
        required_terms = [str(term) for term in expect["contains"]]
        missing = [term for term in required_terms if term.lower() not in output.lower()]
        if missing:
            return False, f"Missing required terms: {', '.join(missing)}"

    return True, "pass"
