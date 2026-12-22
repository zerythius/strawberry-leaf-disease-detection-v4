"""BerryScan | Streamlit + MobileNetV2. Start with streamlit run app.py."""

import base64
from pathlib import Path

import streamlit as st

from inferensi import CLASSES, MODEL, NEG, Predictor, pick_run
from kondisi import INFO_PENYAKIT
from skrining import LIMIT_MB, screen

HOME = Path(__file__).resolve().parent
UI = HOME / "ui"
st.set_page_config(page_title="BerryScan · Periksa Stroberi", page_icon="🍓", layout="wide")


def encode(path):
    return base64.b64encode(path.read_bytes()).decode("ascii")


@st.cache_resource
def load(folder, version):
    return Predictor(folder / MODEL)


@st.cache_data(show_spinner=False)
def assets(version):
    # Local assets also work when static serving is disabled in Streamlit.
    fonts = []
    for path in (UI / "fonts").glob("*.ttf"):
        family = "DM Sans" if "DMSans" in path.name else "Fraunces"
        weight = 700 if "700" in path.name else 400
        style = "italic" if "Italic" in path.name else "normal"
        fonts.append(
            f"@font-face{{font-family:'{family}';font-weight:{weight};font-style:{style};"
            f"src:url('data:font/ttf;base64,{encode(path)}') format('truetype');font-display:swap}}"
        )
    examples = {}
    for i, key in enumerate(CLASSES + ["ragu"], 1):
        path = HOME / "contoh" / ("ragu.png" if key == "ragu" else f"{i}.png")
        if path.is_file():
            examples[key] = "data:image/png;base64," + encode(path)
    styles = (UI / "app.css").read_text("utf8")
    if st.config.get_option("server.enableStaticServing") and (HOME / "static/botani.png").is_file():
        image = "./app/static/botani.png"
    else:
        image = "data:image/png;base64," + encode(HOME / "static/botani.png")
    return "".join(fonts), examples, styles.replace("BOTANICAL_IMAGE", image)


try:
    folder = pick_run()
    version = tuple(
        (p.name, p.stat().st_mtime_ns)
        for p in (folder / MODEL, folder / "labels.json", folder / "calibration.json")
        if p.is_file()
    )
    model = load(folder, version)
except (OSError, ValueError, RuntimeError, KeyError, TypeError, ImportError) as exc:
    st.error(f"Paket model gagal dibaca. {exc}")
    st.stop()

fonts, samples, styles = assets((
    (UI / "app.css").stat().st_mtime_ns,
    (HOME / "static/botani.png").stat().st_mtime_ns,
    st.config.get_option("server.enableStaticServing"),
))
st.html("<style>" + fonts + (UI / "host.css").read_text("utf8") + "</style>")
component = st.components.v2.component(
    "berryscan_screening",
    html='<div id="berry"></div>',
    css=styles,
    js=(UI / "app.js").read_text("utf8"),
)
modern = set(CLASSES).issubset(model.labels)
data = {
    "modern": modern,
    "labels": model.labels,
    "info": {k: INFO_PENYAKIT.get(k, {"nama": k, "gejala": "Informasi belum tersedia.",
            "saran": "Konsultasikan dengan penyuluh."}) for k in model.labels},
    "samples": samples if modern else {},
    "neg": any(k in model.labels for k in (NEG, "bukan_daun_stroberi")),
    "threshold": model.threshold,
    "calibrated": model.calibrated,
    "temperature": model.temperature,
    "run": folder.name,
    "limit": LIMIT_MB,
    "answer": st.session_state.get("latest_answer"),
}
events = component(data=data, key="berry_v4", on_scan_change=lambda: None)
if events.scan is not None:
    st.session_state.latest_answer = screen(events.scan, model)
    st.rerun()
