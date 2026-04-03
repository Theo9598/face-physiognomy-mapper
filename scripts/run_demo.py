import json
import sys
from pathlib import Path

from skimage import data

sys.path.append(str(Path(__file__).resolve().parents[1]))

from face_physiognomy_mapper.config import OUTPUTS_DIR
from face_physiognomy_mapper.pipeline import run_pipeline


def main() -> None:
    image = data.astronaut()
    result = run_pipeline(image, output_path=OUTPUTS_DIR / "annotated_astronaut.png")
    OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)
    report_path = OUTPUTS_DIR / "demo_report.json"
    report_path.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({
        "summary": result["summary"],
        "classical_lookup": result["classical_lookup"]
    }, indent=2, ensure_ascii=False))
    print(f"Saved annotation to: {OUTPUTS_DIR / 'annotated_astronaut.png'}")
    print(f"Saved report to: {report_path}")


if __name__ == "__main__":
    main()
