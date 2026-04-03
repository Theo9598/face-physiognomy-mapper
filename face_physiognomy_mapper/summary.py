from __future__ import annotations


REGION_LABELS = {
    "global": "整体",
    "forehead": "额头",
    "brow": "眉部",
    "eye": "眼部",
    "nose": "鼻部",
    "mouth": "口部",
    "chin": "下巴",
}


def build_safe_summary(measurements: dict, mapping: dict) -> dict:
    global_terms = [item["term"] for item in mapping["global"]]
    local_summary = {
        region: [item["term"] for item in items]
        for region, items in mapping["local"].items()
        if items
    }

    overall = []
    if global_terms:
        overall.append(f"整体结构上，当前图像更接近“{'、'.join(global_terms)}”这一类传统描述。")

    upper_face = measurements["global"]["upper_face_ratio"]
    lower_face = measurements["global"]["lower_face_ratio"]
    if upper_face < 0.2:
        overall.append("从全局比例看，上庭占比偏收。")
    if lower_face > 0.42:
        overall.append("从全局比例看，下庭存在一定延展感。")

    combined_terms = []
    for region, terms in local_summary.items():
        label = REGION_LABELS.get(region, region)
        combined_terms.append(f"{label}以“{'、'.join(terms)}”为主")

    portrait = "；".join(combined_terms) if combined_terms else "当前样本尚未形成明显的局部术语聚类"

    return {
        "overall_analysis": overall,
        "local_analysis": [
            {
                "region": REGION_LABELS.get(region, region),
                "terms": terms,
            }
            for region, terms in local_summary.items()
        ],
        "combined_portrait": f"综合传统术语画像可概括为：{portrait}。",
        "disclaimer": mapping["disclaimer"] + " 系统输出仅反映传统文本映射，不应视为健康、人格或现实判断。",
    }
