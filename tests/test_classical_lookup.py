from face_physiognomy_mapper.classical_lookup import lookup_terms


def test_classical_lookup_returns_matches_for_existing_terms() -> None:
    result = lookup_terms(["天庭较窄", "鼻翼较宽"])
    assert len(result["matches"]) == 2
    assert result["missing_terms"] == []

