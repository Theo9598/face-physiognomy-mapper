from __future__ import annotations

from face_physiognomy_mapper.knowledge import GLOBAL_DISCLAIMER, TERM_KNOWLEDGE


def _make_entry(region: str, term: str) -> dict:
    return {
        "region": region,
        "term": term,
        "description": TERM_KNOWLEDGE[term],
    }


def map_measurements_to_terms(measurements: dict) -> dict:
    global_metrics = measurements["global"]
    local = measurements["local"]

    global_terms: list[dict] = []
    local_terms: dict[str, list[dict]] = {
        "forehead": [],
        "brow": [],
        "eye": [],
        "nose": [],
        "mouth": [],
        "chin": [],
    }

    face_aspect_ratio = global_metrics["face_aspect_ratio"]
    if face_aspect_ratio > 1.22:
        global_terms.append(_make_entry("global", "面型偏长"))
    elif face_aspect_ratio < 1.0:
        global_terms.append(_make_entry("global", "面型偏圆"))
    else:
        global_terms.append(_make_entry("global", "面型匀称"))

    if global_metrics["upper_face_ratio"] > 0.26:
        local_terms["forehead"].append(_make_entry("forehead", "天庭较宽"))
    elif global_metrics["upper_face_ratio"] < 0.18:
        local_terms["forehead"].append(_make_entry("forehead", "天庭较窄"))

    forehead = local["forehead"]
    if abs(forehead["upper_ratio"] - forehead["mid_ratio"]) < 0.05:
        local_terms["forehead"].append(_make_entry("forehead", "额部分层清晰"))

    brow = local["brow"]
    if brow["interbrow_ratio"] > 0.34:
        local_terms["brow"].append(_make_entry("brow", "眉距较宽"))
    elif brow["interbrow_ratio"] < 0.22:
        local_terms["brow"].append(_make_entry("brow", "眉距较近"))

    if brow["brow_eye_distance_ratio"] > 0.11:
        local_terms["brow"].append(_make_entry("brow", "眉眼距离较开"))
    elif brow["brow_eye_distance_ratio"] < 0.06:
        local_terms["brow"].append(_make_entry("brow", "眉眼距离较近"))

    eye = local["eye"]
    if eye["eye_spacing_ratio"] > 0.33:
        local_terms["eye"].append(_make_entry("eye", "眼距偏宽"))
    elif eye["eye_spacing_ratio"] < 0.22:
        local_terms["eye"].append(_make_entry("eye", "眼距偏窄"))

    nose = local["nose"]
    if nose["width_ratio"] > 0.18:
        local_terms["nose"].append(_make_entry("nose", "鼻翼较宽"))
    elif nose["width_ratio"] < 0.10:
        local_terms["nose"].append(_make_entry("nose", "鼻翼较窄"))

    if nose["mid_ratio"] > 0.12 and nose["lower_ratio"] > 0.12:
        local_terms["nose"].append(_make_entry("nose", "鼻梁分段明显"))

    mouth = local["mouth"]
    if mouth["upper_ratio"] > 0.08:
        local_terms["mouth"].append(_make_entry("mouth", "人中偏长"))
    elif mouth["upper_ratio"] < 0.045:
        local_terms["mouth"].append(_make_entry("mouth", "人中偏短"))

    if mouth["width_ratio"] > 0.32:
        local_terms["mouth"].append(_make_entry("mouth", "口形较阔"))
    elif mouth["width_ratio"] < 0.18:
        local_terms["mouth"].append(_make_entry("mouth", "口形较收"))

    chin = local["chin"]
    if chin["lower_face_share"] > 0.48:
        local_terms["chin"].append(_make_entry("chin", "下庭偏长"))
    elif chin["lower_face_share"] < 0.36:
        local_terms["chin"].append(_make_entry("chin", "下庭偏短"))

    if chin["width_ratio"] > 0.42:
        local_terms["chin"].append(_make_entry("chin", "地阁偏宽"))
    elif chin["width_ratio"] < 0.25:
        local_terms["chin"].append(_make_entry("chin", "地阁偏窄"))

    flat_terms = [item["term"] for item in global_terms]
    for items in local_terms.values():
        flat_terms.extend(item["term"] for item in items)

    flat_descriptions = global_terms[:]
    for items in local_terms.values():
        flat_descriptions.extend(items)

    return {
        "global": global_terms,
        "local": local_terms,
        "terms": flat_terms,
        "descriptions": flat_descriptions,
        "disclaimer": GLOBAL_DISCLAIMER,
    }
