from __future__ import annotations

import numpy as np
from skimage.color import rgb2gray

from face_physiognomy_mapper.types import BoundingBox


def _smooth_1d(values: np.ndarray, window: int = 7) -> np.ndarray:
    if window <= 1:
        return values
    kernel = np.ones(window, dtype=float) / float(window)
    return np.convolve(values, kernel, mode="same")


def _peak_index(profile: np.ndarray, start_ratio: float, end_ratio: float) -> int:
    start = int(len(profile) * start_ratio)
    end = int(len(profile) * end_ratio)
    segment = profile[start:end]
    return start + int(np.argmax(segment))


def _dark_width(profile: np.ndarray, center: int, relative_threshold: float = 0.6) -> tuple[int, int]:
    peak = float(profile[center])
    threshold = peak * relative_threshold
    left = center
    while left > 0 and profile[left] >= threshold:
        left -= 1
    right = center
    while right < len(profile) - 1 and profile[right] >= threshold:
        right += 1
    return left, right


def _clip_ratio(value: float) -> float:
    return round(float(max(0.0, value)), 4)


def estimate_measurements(image: np.ndarray, bbox: BoundingBox) -> tuple[dict, dict]:
    face = image[bbox.top : bbox.top + bbox.height, bbox.left : bbox.left + bbox.width]
    gray = rgb2gray(face)
    darkness = 1.0 - gray

    row_profile = _smooth_1d(darkness.mean(axis=1), window=9)

    brow_y = _peak_index(row_profile, 0.14, 0.30)
    eye_y = _peak_index(row_profile, 0.22, 0.50)
    nose_bridge_y = _peak_index(row_profile, 0.34, 0.50)
    nose_tip_y = _peak_index(row_profile, 0.50, 0.72)
    mouth_y = _peak_index(row_profile, 0.62, 0.88)

    eye_band = darkness[max(0, eye_y - 6) : min(darkness.shape[0], eye_y + 7), :].mean(axis=0)
    eye_band = _smooth_1d(eye_band, window=11)
    left_eye_center = _peak_index(eye_band, 0.12, 0.45)
    right_eye_center = _peak_index(eye_band, 0.55, 0.88)

    brow_band = darkness[max(0, brow_y - 5) : min(darkness.shape[0], brow_y + 6), :].mean(axis=0)
    brow_band = _smooth_1d(brow_band, window=13)
    left_brow_center = _peak_index(brow_band, 0.12, 0.45)
    right_brow_center = _peak_index(brow_band, 0.55, 0.88)

    nose_band = darkness[max(0, nose_tip_y - 6) : min(darkness.shape[0], nose_tip_y + 7), :].mean(axis=0)
    nose_band = _smooth_1d(nose_band, window=9)
    nose_center = bbox.width // 2
    nose_left, nose_right = _dark_width(nose_band, nose_center, relative_threshold=0.82)

    mouth_band = darkness[max(0, mouth_y - 8) : min(darkness.shape[0], mouth_y + 9), :].mean(axis=0)
    mouth_band = _smooth_1d(mouth_band, window=11)
    mouth_center = bbox.width // 2
    mouth_left, mouth_right = _dark_width(mouth_band, mouth_center, relative_threshold=0.74)

    philtrum_top_y = nose_tip_y + max(3, int(0.04 * bbox.height))
    chin_top_y = mouth_y + max(8, int(0.08 * bbox.height))

    global_upper_ratio = brow_y / float(bbox.height)
    global_mid_ratio = (nose_tip_y - brow_y) / float(bbox.height)
    global_lower_ratio = (bbox.height - nose_tip_y) / float(bbox.height)

    forehead_upper_ratio = max(brow_y * 0.4, 1.0) / float(bbox.height)
    forehead_mid_ratio = max(brow_y * 0.35, 1.0) / float(bbox.height)
    forehead_lower_ratio = max(brow_y * 0.25, 1.0) / float(bbox.height)

    brow_head_span_ratio = max((left_eye_center - left_brow_center) / float(bbox.width), 0.01)
    brow_body_span_ratio = max((right_brow_center - left_brow_center) / float(bbox.width), 0.01)
    brow_tail_span_ratio = max((right_eye_center - right_brow_center) / float(bbox.width), 0.01)

    eye_band_height_ratio = max((nose_bridge_y - eye_y) / float(bbox.height), 0.01)
    eye_spacing_ratio = (right_eye_center - left_eye_center) / float(bbox.width)
    brow_eye_distance_ratio = (eye_y - brow_y) / float(bbox.height)

    nose_upper_ratio = max((nose_bridge_y - eye_y) / float(bbox.height), 0.01)
    nose_mid_ratio = max((nose_tip_y - nose_bridge_y) / float(bbox.height), 0.01)
    nose_lower_ratio = max((mouth_y - nose_tip_y) / float(bbox.height), 0.01)
    nose_width_ratio = (nose_right - nose_left) / float(bbox.width)

    philtrum_ratio = max((mouth_y - philtrum_top_y) / float(bbox.height), 0.01)
    mouth_core_ratio = max((chin_top_y - mouth_y) / float(bbox.height), 0.01)
    mouth_width_ratio = (mouth_right - mouth_left) / float(bbox.width)

    chin_ratio = max((bbox.height - chin_top_y) / float(bbox.height), 0.01)
    jaw_width_ratio = max((mouth_right - mouth_left) / float(bbox.width) * 1.35, 0.01)

    measurements = {
        "global": {
            "face_aspect_ratio": _clip_ratio(bbox.height / float(bbox.width)),
            "upper_face_ratio": _clip_ratio(global_upper_ratio),
            "mid_face_ratio": _clip_ratio(global_mid_ratio),
            "lower_face_ratio": _clip_ratio(global_lower_ratio),
            "eye_spacing_ratio": _clip_ratio(eye_spacing_ratio),
            "face_width_ratio": 1.0,
        },
        "local": {
            "forehead": {
                "upper_ratio": _clip_ratio(forehead_upper_ratio),
                "mid_ratio": _clip_ratio(forehead_mid_ratio),
                "lower_ratio": _clip_ratio(forehead_lower_ratio),
                "overall_height_ratio": _clip_ratio(global_upper_ratio),
                "width_ratio": 1.0,
            },
            "brow": {
                "head_span_ratio": _clip_ratio(brow_head_span_ratio),
                "body_span_ratio": _clip_ratio(brow_body_span_ratio),
                "tail_span_ratio": _clip_ratio(brow_tail_span_ratio),
                "interbrow_ratio": _clip_ratio((right_brow_center - left_brow_center) / float(bbox.width)),
                "brow_eye_distance_ratio": _clip_ratio(brow_eye_distance_ratio),
            },
            "eye": {
                "upper_ratio": _clip_ratio(max(brow_eye_distance_ratio * 0.45, 0.01)),
                "mid_ratio": _clip_ratio(eye_band_height_ratio),
                "lower_ratio": _clip_ratio(max(brow_eye_distance_ratio * 0.55, 0.01)),
                "eye_spacing_ratio": _clip_ratio(eye_spacing_ratio),
            },
            "nose": {
                "upper_ratio": _clip_ratio(nose_upper_ratio),
                "mid_ratio": _clip_ratio(nose_mid_ratio),
                "lower_ratio": _clip_ratio(nose_lower_ratio),
                "width_ratio": _clip_ratio(nose_width_ratio),
            },
            "mouth": {
                "upper_ratio": _clip_ratio(philtrum_ratio),
                "mid_ratio": _clip_ratio(mouth_core_ratio),
                "lower_ratio": _clip_ratio(chin_ratio * 0.4),
                "width_ratio": _clip_ratio(mouth_width_ratio),
            },
            "chin": {
                "height_ratio": _clip_ratio(chin_ratio),
                "width_ratio": _clip_ratio(jaw_width_ratio),
                "lower_face_share": _clip_ratio(global_lower_ratio),
            },
        },
    }

    anchors = {
        "brow_y": int(brow_y),
        "eye_y": int(eye_y),
        "nose_bridge_y": int(nose_bridge_y),
        "nose_tip_y": int(nose_tip_y),
        "mouth_y": int(mouth_y),
        "philtrum_top_y": int(philtrum_top_y),
        "chin_top_y": int(chin_top_y),
        "left_eye_center": int(left_eye_center),
        "right_eye_center": int(right_eye_center),
        "left_brow_center": int(left_brow_center),
        "right_brow_center": int(right_brow_center),
        "nose_left": int(nose_left),
        "nose_right": int(nose_right),
        "mouth_left": int(mouth_left),
        "mouth_right": int(mouth_right),
    }
    return measurements, anchors
