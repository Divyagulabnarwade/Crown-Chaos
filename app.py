from pathlib import Path
import streamlit as st

st.set_page_config(page_title="Crown Chaos", layout="centered")
st.iframe(Path(__file__).parent / "index.html", height=950)
