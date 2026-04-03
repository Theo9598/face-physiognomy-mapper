from face_physiognomy_mapper.mapping import map_measurements_to_terms


def test_mapping_returns_expected_terms() -> None:
    measurements = {
        "global": {
            "face_aspect_ratio": 1.28,
            "upper_face_ratio": 0.28,
            "mid_face_ratio": 0.24,
            "lower_face_ratio": 0.5,
            "eye_spacing_ratio": 0.35,
            "face_width_ratio": 1.0,
        },
        "local": {
            "forehead": {
                "upper_ratio": 0.1,
                "mid_ratio": 0.09,
                "lower_ratio": 0.08,
                "overall_height_ratio": 0.28,
                "width_ratio": 1.0,
            },
            "brow": {
                "head_span_ratio": 0.08,
                "body_span_ratio": 0.42,
                "tail_span_ratio": 0.08,
                "interbrow_ratio": 0.36,
                "brow_eye_distance_ratio": 0.12,
            },
            "eye": {
                "upper_ratio": 0.05,
                "mid_ratio": 0.07,
                "lower_ratio": 0.06,
                "eye_spacing_ratio": 0.35,
            },
            "nose": {
                "upper_ratio": 0.09,
                "mid_ratio": 0.13,
                "lower_ratio": 0.14,
                "width_ratio": 0.19,
            },
            "mouth": {
                "upper_ratio": 0.09,
                "mid_ratio": 0.08,
                "lower_ratio": 0.06,
                "width_ratio": 0.34,
            },
            "chin": {
                "height_ratio": 0.24,
                "width_ratio": 0.48,
                "lower_face_share": 0.5,
            },
        },
    }
    mapping = map_measurements_to_terms(measurements)

    assert "面型偏长" in mapping["terms"]
    assert "天庭较宽" in mapping["terms"]
    assert "眼距偏宽" in mapping["terms"]
    assert "眉距较宽" in mapping["terms"]
