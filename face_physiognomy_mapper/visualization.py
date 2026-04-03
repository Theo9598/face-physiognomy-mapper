from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import numpy as np

from face_physiognomy_mapper.types import BoundingBox


TERM_TO_ASCII = {
    "面型偏长": "long face",
    "面型匀称": "balanced face",
    "面型偏圆": "round face",
    "天庭较宽": "broad forehead",
    "天庭较窄": "narrow forehead",
    "额部分层清晰": "layered forehead",
    "眉距较宽": "wide brow gap",
    "眉距较近": "tight brow gap",
    "眉眼距离较开": "open brow-eye space",
    "眉眼距离较近": "tight brow-eye space",
    "眼距偏宽": "wide eye spacing",
    "眼距偏窄": "narrow eye spacing",
    "鼻梁分段明显": "layered nose bridge",
    "鼻翼较宽": "broad nose",
    "鼻翼较窄": "narrow nose",
    "人中偏长": "long philtrum",
    "人中偏短": "short philtrum",
    "口形较阔": "wide mouth",
    "口形较收": "narrow mouth",
    "下庭偏长": "long lower face",
    "下庭偏短": "short lower face",
    "地阁偏宽": "broad chin",
    "地阁偏窄": "narrow chin",
}


def draw_annotations(
    image: np.ndarray,
    bbox: BoundingBox,
    anchors: dict,
    terms: list[str],
    output_path: Path,
) -> Path:
    output_path.parent.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(8, 8))
    ax.imshow(image)

    ax.add_patch(
        Rectangle(
            (bbox.left, bbox.top),
            bbox.width,
            bbox.height,
            linewidth=2,
            edgecolor="#1f77b4",
            facecolor="none",
        )
    )

    overlay_specs = [
        ("upper_face", bbox.top, bbox.left, bbox.width, anchors["brow_y"], "#ffbf00"),
        ("mid_face", bbox.top + anchors["brow_y"], bbox.left, bbox.width, anchors["nose_tip_y"] - anchors["brow_y"], "#00a676"),
        ("lower_face", bbox.top + anchors["nose_tip_y"], bbox.left, bbox.width, bbox.height - anchors["nose_tip_y"], "#ef476f"),
        ("forehead", bbox.top, bbox.left, bbox.width, anchors["brow_y"], "#ffd166"),
        ("brow", bbox.top + anchors["brow_y"] - 7, bbox.left, bbox.width, 14, "#06d6a0"),
        ("eye", bbox.top + anchors["eye_y"] - 8, bbox.left, bbox.width, 16, "#118ab2"),
        (
            "nose",
            bbox.top + anchors["nose_bridge_y"],
            bbox.left + anchors["nose_left"],
            anchors["nose_right"] - anchors["nose_left"],
            anchors["mouth_y"] - anchors["nose_bridge_y"],
            "#f94144",
        ),
        (
            "mouth",
            bbox.top + anchors["philtrum_top_y"],
            bbox.left + anchors["mouth_left"],
            anchors["mouth_right"] - anchors["mouth_left"],
            anchors["chin_top_y"] - anchors["philtrum_top_y"],
            "#9b5de5",
        ),
        ("chin", bbox.top + anchors["chin_top_y"], bbox.left, bbox.width, bbox.height - anchors["chin_top_y"], "#fb5607"),
    ]

    for label, top, left, width, height, color in overlay_specs:
        ax.add_patch(
            Rectangle(
                (left, top),
                width,
                height,
                linewidth=1.6,
                edgecolor=color,
                facecolor="none",
            )
        )
        ax.text(left, top - 4, label, color=color, fontsize=8.2, weight="bold")

    ascii_terms = [TERM_TO_ASCII.get(term, term) for term in terms[:6]]
    ax.text(
        10,
        20,
        " | ".join(ascii_terms),
        color="white",
        fontsize=10,
        bbox={"facecolor": "black", "alpha": 0.65, "pad": 6},
    )
    ax.axis("off")
    fig.tight_layout()
    fig.savefig(output_path, dpi=160, bbox_inches="tight")
    plt.close(fig)
    return output_path
