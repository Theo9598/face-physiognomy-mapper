from __future__ import annotations

import numpy as np
from skimage.feature import Cascade

from face_physiognomy_mapper.config import CASCADE_XML
from face_physiognomy_mapper.types import BoundingBox


def detect_primary_face(image: np.ndarray) -> BoundingBox:
    cascade = Cascade(str(CASCADE_XML))
    detections = cascade.detect_multi_scale(
        img=image,
        scale_factor=1.1,
        step_ratio=1.2,
        min_size=(60, 60),
        max_size=(300, 300),
    )
    if not detections:
        raise ValueError("No face detected.")

    best = max(detections, key=lambda item: item["width"] * item["height"])
    return BoundingBox(
        top=int(best["r"]),
        left=int(best["c"]),
        width=int(best["width"]),
        height=int(best["height"]),
    )

