from pathlib import Path
import streamlit as st

ROOT = Path(__file__).resolve().parent
st.set_page_config(page_title="FormaSense AI | NIT Raipur", page_icon="🔋", layout="wide")
st.html("""<style>
[data-testid="stMainBlockContainer"] {padding: 3.75rem 0.6rem 1rem; max-width: none;}
iframe {height: calc(100dvh - 8rem) !important; min-height: 380px; border: 0;}
</style>""")
with st.expander("Research downloads · Benchmark PDF and Python code"):
    st.caption("Independent analysis of historical pouch-cell data. The dashboard displays precomputed results.")
    for label, name, mime in [
        ("Benchmark report", "FormaSense-Benchmark.pdf", "application/pdf"),
        ("Python code and results", "FormaSense-Code-and-Results.zip", "application/zip"),
    ]:
        st.download_button(label, (ROOT / name).read_bytes(), file_name=name, mime=mime, on_click="ignore")
st.iframe(ROOT / "index.html", height=800, alt="FormaSense AI interactive formation dashboard")
