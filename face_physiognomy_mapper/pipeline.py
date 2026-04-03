from __future__ import annotations

from pathlib import Path

import numpy as np

from face_physiognomy_mapper.classical_lookup import lookup_terms
from face_physiognomy_mapper.detection import detect_primary_face
from face_physiognomy_mapper.mapping import map_measurements_to_terms
from face_physiognomy_mapper.measurement import estimate_measurements
from face_physiognomy_mapper.summary import build_safe_summary
from face_physiognomy_mapper.visualization import draw_annotations


def run_pipeline(image: np.ndarray, output_path: Path | None = None) -> dict:
    bbox = detect_primary_face(image)
    measurements, anchors = estimate_measurements(image, bbox)
    mapping = map_measurements_to_terms(measurements)
    summary = build_safe_summary(measurements, mapping)
    classical_lookup = lookup_terms(mapping["terms"])

    annotated_path = None
    if output_path is not None:
        annotated_path = str(draw_annotations(image, bbox, anchors, mapping["terms"], output_path))

    return {
        "bbox": bbox.__dict__,
        "measurements": measurements,
        "anchors": anchors,
        "mapping": mapping,
        "summary": summary,
        "classical_lookup": classical_lookup,
        "annotated_path": annotated_path,
    }
