# Chinese Physiognomy Feature Mapper

This project is a safe, CV-oriented interpretation tool for traditional Chinese physiognomy terminology. It detects a face in an image, measures both global and local facial regions, maps those measurements to traditional descriptive terms, and visualizes the result.

It is intentionally scoped as:

- facial feature detection and proportion measurement
- terminology mapping for cultural interpretation
- visual annotation and explanation

It is intentionally **not**:

- a scientific personality detector
- a fortune-telling or destiny predictor
- a tool for hiring, policing, risk scoring, or identity judgment

## What It Does

1. Detects the primary face in an image.
2. Builds a `Global Layer` for upper, middle, and lower face structure.
3. Builds `Local Layers` for forehead, brow, eye, nose, mouth, and chin.
4. Computes simple geometric ratios such as face aspect ratio, forehead proportion, brow-eye distance, eye spacing, nose width, philtrum length, mouth width, and lower-face share.
5. Maps those measurements to traditional Chinese physiognomy terms.
6. Displays a cultural explanation with an explicit safety disclaimer.

## Technical Notes

This version uses:

- `scikit-image` cascade detection for frontal face detection
- grayscale projection heuristics for approximate region measurement
- rule-based term mapping for transparent interpretation
- `matplotlib` for visualization
- `streamlit` for an interactive demo

The facial sub-region estimation is heuristic. It is designed to create a useful and explainable demo without claiming anatomical or cultural truth.

## Layer Schema

```text
Global Layer
|- upper_face
|- mid_face
`- lower_face

Local Layer
|- forehead
|- brow
|- eye
|- nose
|- mouth
`- chin
```

Each local layer can be extended later into finer sub-regions such as:

- forehead upper/mid/lower
- brow head/body/tail
- nose upper/mid/lower
- mouth philtrum/core/lower

## Knowledge Base

The project includes a normalized local database for modern term to classical text lookups:

- `data/classical_lookup.json`

This file stores:

- normalized modern terms
- matched classical books and sections
- direct phrase matches or framework matches
- plain-language glosses

## Run The Demo

```bash
C:\ProgramData\anaconda3\python.exe scripts\run_demo.py
```

This saves:

- `outputs/annotated_astronaut.png`
- `outputs/demo_report.json`

## Launch The App

```bash
C:\ProgramData\anaconda3\python.exe -m streamlit run streamlit_app.py
```

The app supports:

- using the built-in sample face image
- uploading your own image

## Test

```bash
C:\ProgramData\anaconda3\python.exe -m pytest
```

## Safety Boundary

The system only provides feature descriptions and culturally contextualized term mappings. Any explanatory text should be treated as a historical or literary interpretation, not a factual judgment about a person.
