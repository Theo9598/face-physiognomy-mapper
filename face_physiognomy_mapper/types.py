from dataclasses import dataclass


@dataclass(frozen=True)
class BoundingBox:
    top: int
    left: int
    width: int
    height: int
