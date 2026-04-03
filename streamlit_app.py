from pathlib import Path
import sys

import numpy as np
from PIL import Image
from skimage import data
import streamlit as st

sys.path.append(str(Path(__file__).resolve().parent))

from face_physiognomy_mapper.pipeline import run_pipeline


st.set_page_config(page_title="Chinese Physiognomy Feature Mapper", layout="wide")
st.title("Chinese Physiognomy Feature Mapper")
st.caption("CV 标注 + 传统术语映射。仅用于文化说明，不用于真实判断。")

use_sample = st.checkbox("Use built-in sample face", value=True)
uploaded_file = st.file_uploader("Upload a frontal face image", type=["png", "jpg", "jpeg"])

image = None
if use_sample:
    image = data.astronaut()
elif uploaded_file is not None:
    image = np.array(Image.open(uploaded_file).convert("RGB"))

if image is not None:
    result = run_pipeline(image)
    col1, col2 = st.columns([1.2, 1])
    with col1:
        st.image(image, caption="Input image", use_container_width=True)
    with col2:
        st.subheader("Safe Summary")
        for line in result["summary"]["overall_analysis"]:
            st.markdown(f"- {line}")
        st.markdown(result["summary"]["combined_portrait"])
        st.write(result["summary"]["disclaimer"])

        st.subheader("Global Layer")
        st.json(result["measurements"]["global"])
        st.subheader("Local Layer")
        st.json(result["measurements"]["local"])

        st.subheader("Mapped Terms")
        for item in result["mapping"]["descriptions"]:
            st.markdown(f"- **{item['region']} / {item['term']}**: {item['description']}")

        st.subheader("Classical Lookup")
        for entry in result["classical_lookup"]["matches"]:
            st.markdown(f"**{entry['modern_term']}**")
            for match in entry["classical_matches"]:
                st.markdown(
                    f"- `{match['section']}` / `{match['matched_phrase']}`: {match['gloss']}"
                )
