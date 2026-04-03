from face_physiognomy_mapper.summary import build_safe_summary


def test_summary_builds_safe_combined_portrait() -> None:
    measurements = {
        "global": {
            "upper_face_ratio": 0.18,
            "lower_face_ratio": 0.49,
        }
    }
    mapping = {
        "global": [{"region": "global", "term": "面型匀称", "description": ""}],
        "local": {
            "forehead": [{"region": "forehead", "term": "天庭较窄", "description": ""}],
            "brow": [{"region": "brow", "term": "眉距较宽", "description": ""}],
            "eye": [],
            "nose": [],
            "mouth": [],
            "chin": [],
        },
        "disclaimer": "以下结果仅为传统术语映射。",
    }

    summary = build_safe_summary(measurements, mapping)
    assert "整体结构上" in summary["overall_analysis"][0]
    assert "额头以“天庭较窄”" in summary["combined_portrait"]
    assert "不应视为健康、人格或现实判断" in summary["disclaimer"]
