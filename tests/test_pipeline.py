from pathlib import Path

from skimage import data

from face_physiognomy_mapper.pipeline import run_pipeline


def test_pipeline_runs_on_sample_face(workspace_tmp_path: Path) -> None:
    image = data.astronaut()
    result = run_pipeline(image, output_path=workspace_tmp_path / "annotated.png")

    assert result["bbox"]["width"] > 60
    assert result["bbox"]["height"] > 60
    assert len(result["mapping"]["terms"]) >= 3
    assert "global" in result["measurements"]
    assert "forehead" in result["measurements"]["local"]
    assert "brow" in result["measurements"]["local"]
    assert Path(result["annotated_path"]).exists()
