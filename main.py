import io
import math
import os
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Tuple, Optional

import pandas as pd
import plotly.graph_objects as go
import streamlit as st
from PIL import Image


# ============================================================
# CONFIG
# ============================================================
PICTURES_FOLDER = "Pictures"
BASE_DIR = Path(__file__).resolve().parent
PX_SAMPLES = 10
APP_TITLE = "Keyence IV4 Smart Camera Engineering Tool"

st.set_page_config(
    page_title=APP_TITLE,
    page_icon="📷",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ============================================================
# LIGHT ENGINEERING UI
# ============================================================
st.markdown(
    """
    <style>
    :root {
        --bg: #e8edf1;
        --card: #ffffff;
        --ink: #14212e;
        --muted: #4b5e6f;
        --line: #c7d2dc;
        --navy: #152738;
        --navy-soft: #eaf0f5;
        --accent: #33506b;
        --ok: #0e6b34;
        --ok-soft: #e7f4ec;
        --ok-line: #8fc7a4;
        --warn: #7a5200;
        --warn-soft: #fff1cf;
        --warn-line: #dfbe6b;
        --bad: #a31621;
        --bad-soft: #fdecea;
        --bad-line: #e8a49c;
    }

    .stApp {
        background: var(--bg);
        color: var(--ink);
        font-family: "Segoe UI", Arial, Helvetica, sans-serif;
    }

    .block-container {
        padding-top: 0.8rem;
        padding-bottom: 2.5rem;
        max-width: 1520px;
    }

    /* --- Sidebar: temna navigacijska paleta (inženirsko orodje) --- */
    [data-testid="stSidebar"] {
        background: var(--navy);
        border-right: 1px solid #0d1a26;
    }

    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {
        color: #ffffff;
    }

    [data-testid="stSidebar"] .stMarkdown p,
    [data-testid="stSidebar"] [data-testid="stWidgetLabel"] p,
    [data-testid="stSidebar"] label p {
        color: #d9e4ee;
    }

    [data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {
        color: #a9bfd2;
    }

    [data-testid="stSidebar"] hr {
        border-color: #33506b;
    }

    [data-testid="stSidebar"] [data-testid="stTextInput"] input,
    [data-testid="stSidebar"] [data-testid="stSelectbox"] div[data-baseweb="select"] > div,
    [data-testid="stSidebar"] .react-aria-ComboBox > div {
        background: #ffffff;
        color: var(--ink);
    }

    .hero {
        background: var(--card);
        border: 1px solid var(--line);
        border-left: 6px solid var(--accent);
        border-radius: 6px;
        padding: 14px 20px;
        box-shadow: 0 1px 3px rgba(20, 33, 46, 0.10);
        margin-bottom: 12px;
    }

    .hero h1 {
        margin: 0;
        font-size: 1.45rem;
        font-weight: 700;
        letter-spacing: 0.01em;
        color: var(--navy);
    }

    .hero p {
        margin: 6px 0 0 0;
        color: var(--muted);
        font-size: 0.94rem;
    }

    .hero b {
        color: var(--accent);
    }

    .summary-card {
        background: var(--card);
        border: 1px solid var(--line);
        border-top: 3px solid var(--navy);
        border-radius: 6px;
        padding: 10px 12px;
        height: 100%;
    }

    .summary-label {
        color: var(--muted);
        font-size: 0.72rem;
        letter-spacing: 0.09em;
        text-transform: uppercase;
        margin-bottom: 4px;
        font-weight: 700;
    }

    .summary-value {
        color: var(--ink);
        font-size: 1.1rem;
        font-weight: 700;
        line-height: 1.25;
    }

    .summary-subvalue {
        color: var(--muted);
        font-size: 0.8rem;
        margin-top: 3px;
    }

    .panel {
        background: var(--card);
        border: 1px solid var(--line);
        border-radius: 6px;
        padding: 14px 16px 12px 16px;
        margin-bottom: 12px;
    }

    .panel-title {
        font-size: 0.8rem;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        color: var(--navy);
        font-weight: 700;
        border-left: 4px solid var(--accent);
        padding-left: 8px;
        margin-bottom: 12px;
    }

    .verdict-box {
        border-radius: 6px;
        padding: 12px 14px;
        border: 1px solid;
        border-left-width: 6px;
        margin-bottom: 10px;
    }

    .verdict-ok {
        background: var(--ok-soft);
        border-color: var(--ok-line);
        color: #0b4a26;
    }

    .verdict-warn {
        background: var(--warn-soft);
        border-color: var(--warn-line);
        color: #5f3f00;
    }

    .verdict-bad {
        background: var(--bad-soft);
        border-color: var(--bad-line);
        color: #7e1b12;
    }

    .verdict-title {
        font-size: 1.05rem;
        font-weight: 800;
        margin-bottom: 4px;
    }

    .small-note {
        font-size: 0.82rem;
        color: var(--muted);
    }

    .badge-row {
        display: flex;
        flex-wrap: wrap;
        gap: 8px;
        margin-top: 8px;
    }

    .badge {
        display: inline-block;
        padding: 5px 10px;
        border-radius: 4px;
        font-size: 0.75rem;
        font-weight: 700;
        border: 1px solid;
        background: #fff;
    }

    .badge-ok { color: #0b5c2e; border-color: var(--ok-line); background: #eefaf3; }
    .badge-warn { color: #6e4a00; border-color: var(--warn-line); background: #fff8e7; }
    .badge-bad { color: #8a2015; border-color: var(--bad-line); background: #fff0ee; }
    .badge-neutral { color: #27435c; border-color: #b9cbdd; background: #f4f8fc; }

    .spec-table-wrap {
        background: #fff;
        border: 1px solid var(--line);
        border-radius: 6px;
        overflow: auto;
    }

    table.spec-table {
        border-collapse: separate;
        border-spacing: 0;
        width: 100%;
        min-width: 2600px;
        font-size: 0.84rem;
    }

    .spec-table thead th {
        position: sticky;
        top: 0;
        z-index: 5;
        background: var(--navy);
        color: #fff;
        padding: 12px 10px;
        border-right: 1px solid #33506b;
        text-align: center;
        font-weight: 700;
    }

    .spec-table thead th:first-child,
    .spec-table thead th:nth-child(2) {
        left: 0;
        z-index: 6;
    }

    .spec-table thead th:nth-child(2) {
        left: 210px;
        z-index: 6;
    }

    .spec-table tbody td {
        border-right: 1px solid #e2eaf1;
        border-bottom: 1px solid #e2eaf1;
        padding: 9px 12px;
        vertical-align: top;
        background: #fff;
        color: var(--ink);
    }

    .spec-table tbody tr:nth-child(even) td {
        background: #f7fafc;
    }

    .spec-table tbody td:first-child {
        position: sticky;
        left: 0;
        z-index: 4;
        min-width: 210px;
        max-width: 210px;
        background: var(--navy-soft);
        font-weight: 700;
        color: var(--navy);
    }

    .spec-table tbody td:nth-child(2) {
        position: sticky;
        left: 210px;
        z-index: 4;
        min-width: 210px;
        max-width: 210px;
        background: #f4f8fb;
        color: #33506b;
        font-weight: 600;
    }

    .spec-category {
        background: #dce7f0 !important;
        color: var(--navy) !important;
        font-weight: 800 !important;
        letter-spacing: 0.05em;
        text-transform: uppercase;
    }

    .tiny {
        font-size: 0.76rem;
    }

    .footer {
        color: #43586b;
        font-size: 0.78rem;
        text-align: center;
        margin-top: 10px;
    }

    .formula {
        background: #f4f7fa;
        border: 1px dashed var(--line);
        border-radius: 6px;
        padding: 12px 14px;
        font-size: 0.84rem;
        color: #33506b;
        margin-top: 8px;
        line-height: 1.5;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# FORMATTERS
# ============================================================
def fmt_mm(v: float, d: int = 1) -> str:
    return f"{v:.{d}f} mm"


def fmt_pair_mm(a: float, b: float, d: int = 1) -> str:
    return f"{a:.{d}f} × {b:.{d}f} mm"


def fmt_mm_px(v: float, d: int = 4) -> str:
    return f"{v:.{d}f} mm/px"


def fmt_px_mm(v: float, d: int = 2) -> str:
    return f"{v:.{d}f} px/mm"


def fmt_pct(v: float, d: int = 1) -> str:
    return f"{v:.{d}f}%"


def clamp(value: float, lo: float, hi: float) -> float:
    return max(lo, min(hi, value))


def lerp(v: float, in0: float, in1: float, out0: float, out1: float) -> float:
    if in1 == in0:
        return float(out0)
    return float(out0 + (v - in0) * (out1 - out0) / (in1 - in0))


def fov_from_dist(dist: float, cam: Dict) -> Tuple[float, float]:
    fx = lerp(dist, cam["min_dist"], cam["max_dist"], cam["min_fov_x"], cam["max_fov_x"])
    fy = lerp(dist, cam["min_dist"], cam["max_dist"], cam["min_fov_y"], cam["max_fov_y"])
    return fx, fy


def dist_from_fov(fov_x: float, cam: Dict) -> float:
    return lerp(fov_x, cam["min_fov_x"], cam["max_fov_x"], cam["min_dist"], cam["max_dist"])


def dist_from_fov_axis(value: float, fov_min: float, fov_max: float, d_min: float, d_max: float) -> float:
    return lerp(value, fov_min, fov_max, d_min, d_max)


def slider_grid_distance(distance: float, cam: Dict, step: int = 10) -> int:
    """Najblizja nastavljiva vrednost sidebar drsnika (min + n*step), omejena na obseg kamere."""
    lo = int(cam["min_dist"]); hi = int(cam["max_dist"])
    snapped = lo + int(math.floor((float(distance) - lo) / step + 0.5)) * step
    return int(clamp(snapped, lo, hi))


def resolution_metrics(fov_mm: float, pixels: int) -> Tuple[float, float]:
    if pixels <= 0 or fov_mm <= 0:
        return 0.0, 0.0
    mm_per_px = fov_mm / pixels
    px_per_mm = 1.0 / mm_per_px
    return mm_per_px, px_per_mm


def min_feature_for_threshold(mm_per_px: float, px_threshold: float) -> float:
    return mm_per_px * px_threshold


# ============================================================
# UI HELPERS
# ============================================================
def summary_card(label: str, value: str, subvalue: str = ""):
    st.markdown(
        f"""
        <div class="summary-card">
            <div class="summary-label">{label}</div>
            <div class="summary-value">{value}</div>
            {f'<div class="summary-subvalue">{subvalue}</div>' if subvalue else ''}
        </div>
        """,
        unsafe_allow_html=True,
    )


def section_panel_start(title: str):
    st.markdown(f'<div class="panel"><div class="panel-title">{title}</div>', unsafe_allow_html=True)


def section_panel_end():
    st.markdown('</div>', unsafe_allow_html=True)


def verdict_html(title: str, text: str, cls: str, badges: Optional[List[Tuple[str, str]]] = None):
    badge_html = ""
    if badges:
        badge_html = '<div class="badge-row">' + "".join(
            f'<span class="badge badge-{kind}">{label}</span>' for label, kind in badges
        ) + '</div>'
    st.markdown(
        f"""
        <div class="verdict-box verdict-{cls}">
            <div class="verdict-title">{title}</div>
            <div>{text}</div>
            {badge_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def log_calculation(label: str, data: Dict):
    if "history" not in st.session_state:
        st.session_state.history = []
    row = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "type": label,
    }
    row.update(data)
    st.session_state.history.append(row)


def _apply_camera_and_distance(model_name: str, distance_mm: float, orientation: Optional[str] = None):
    """Callback: iz guide/selectorja nastavi kamero, razdaljo in orientacijo v sidebarju."""
    st.session_state["selected_camera_main"] = model_name
    st.session_state["preferred_distance_main"] = float(distance_mm)
    if orientation:
        st.session_state["camera_orientation_main"] = orientation


# ============================================================
# DATA
# ============================================================
@st.cache_data

def get_camera_data() -> Dict[str, Dict]:
    """Baza kamer IV4 (vir: Keyence models/specs strani, 2026-12-14).

    24 senzorjev v 4 družinah × 3 optični razredi (400/500/600) × CA/MA:
    standard (IV4-), compact sensor head G (IV4-G, potrebuje IV4-G120),
    H (IV4-H), compact sensor head HG (IV4-HG, potrebuje IV4-HG120).
    Optika po razredih je enaka v vseh družinah; razlikujeta se oblika
    (smart camera / sensor head) in teža.
    """
    common = {
        "resolution_h": 1280,
        "resolution_v": 960,
        "programs": "128 programs (with SD card) / 32 programs (without SD card)",
        "network": "EtherNet/IP, PROFINET, TCP/IP",
        "ip_rating": "IP67",
        "temp_range": "0 to +50 °C",
        "humidity": "35 to 85 % RH",
        "transfer": "microSD / FTP / SFTP",
        "focus": "Auto during installation",
        "tools": "65 tools total",
    }

    optical = {
        "400": {
            "min_fov_x": 58, "max_fov_x": 464, "min_fov_y": 44, "max_fov_y": 348,
            "min_dist": 400, "max_dist": 3000, "class_type": "Narrow field of view",
        },
        "500": {
            "min_fov_x": 22, "max_fov_x": 1184, "min_fov_y": 16, "max_fov_y": 888,
            "min_dist": 50, "max_dist": 3000, "class_type": "Standard",
        },
        "600": {
            "min_fov_x": 51, "max_fov_x": 2730, "min_fov_y": 38, "max_fov_y": 2044,
            "min_dist": 50, "max_dist": 3000, "class_type": "Wide field of view",
        },
    }

    smart_weight = "Approx. 370 g (560 g with AI imaging illumination unit)"
    head_weight = "Approx. 75 g (225 g with AI imaging illumination unit)"
    families = [
        # prefix, kratek opis oblike, slika (vir keyence.eu), teža
        ("IV4-", "smart camera", "model-iv4-standard.jpg", smart_weight),
        ("IV4-G", "compact sensor head G", "model-iv4-g.jpg", head_weight),
        ("IV4-H", "smart camera H", "model-iv4-h.jpg", smart_weight),
        ("IV4-HG", "compact sensor head HG", "model-iv4-hg.jpg", head_weight),
    ]

    cameras: Dict[str, Dict] = {}
    for prefix, form_short, image, weight in families:
        for cls, opt in optical.items():
            for is_color, suffix in ((True, "CA"), (False, "MA")):
                class_type = opt["class_type"]
                if prefix in ("IV4-G", "IV4-HG") and cls == "400":
                    class_type = "Long-range, narrow field of view"
                cameras[f"{prefix}{cls}{suffix}"] = {
                    **common,
                    "image": image,
                    "family": prefix.rstrip("-"),
                    "form": form_short,
                    "min_fov_x": opt["min_fov_x"],
                    "max_fov_x": opt["max_fov_x"],
                    "min_fov_y": opt["min_fov_y"],
                    "max_fov_y": opt["max_fov_y"],
                    "min_dist": opt["min_dist"],
                    "max_dist": opt["max_dist"],
                    "color": is_color,
                    "type": f"{class_type} · {form_short}",
                    "sensor": "1/2.9 inch colour CMOS" if is_color else "1/2.9 inch monochrome CMOS",
                    "illumination": "White LED" if is_color else "Infrared LED",
                    "lighting": "Pulse / continuous switchable" if is_color else "Pulse lighting",
                    "weight": weight,
                }
    return cameras


@st.cache_data

def get_iv4_specs_data() -> Dict:
    """Specifikacije izpeljane iz baze kamer (24 modelov), vir Keyence specs."""
    cameras = get_camera_data()
    models = list(cameras.keys())

    def opt_class(name: str) -> str:
        for cls in ("400", "500", "600"):
            if cls in name:
                return cls
        return "500"

    fov_by_class = {
        "400": "400 mm: 58 (H) × 44 (V) mm to 3000 mm: 464 (H) × 348 (V) mm",
        "500": "50 mm: 22 (H) × 16 (V) mm to 3000 mm: 1184 (H) × 888 (V) mm",
        "600": "50 mm: 51 (H) × 38 (V) mm to 3000 mm: 2730 (H) × 2044 (V) mm",
    }

    def installed_distance(name: str) -> str:
        text = "From 400 mm *1" if opt_class(name) == "400" else "From 50 mm *1"
        if cameras[name]["family"] in ("G", "HG") and opt_class(name) == "500":
            text += "; with ultra-narrow lens option: 23 to 40 mm"
        return text

    return {
        "models": models,
        "categories": {
            "Basic Information": {
                "Type": [cameras[m]["type"] for m in models],
                "Installed distance": [installed_distance(m) for m in models],
                "Form factor": [cameras[m]["form"] for m in models],
                "Weight": [cameras[m]["weight"] for m in models],
            },
            "Tools": {
                "Available modes": "Standard Mode, Sorting Mode, AI Through Count Mode",
                "Available tool": "Standard/Sorting Modes: AI Differentiate, Outline, Colour Area *2, Area *3, Edge Pixels, Colour Average *2, Brightness Avg *3, Width, Diameter, Edge Presence, Pitch, Colour Prohibit, Position Adjustment, Hi-Sp. Adj (1-axis/2-axis), Blob Count, AI Identify, AI Count, Total, AI OCR, AI Trigger | AI Through Count Mode: Count, Total",
                "Number of tools": "65 tools *4",
            },
            "Field of View": {
                "Field of view": [fov_by_class[opt_class(m)] for m in models],
            },
            "Settings": {
                "Switch settings (programs)": "128 programs (with SD card) / 32 programs (without SD card)",
            },
            "Image Receiving Element": {
                "Type": [cameras[m]["sensor"] for m in models],
                "Number of pixels": "1280 (H) × 960 (V)",
            },
            "Image History": {
                "Number of storable images": "100 images *5",
                "Save conditions": "Logging 1: NG only / OK near NG threshold *6 / All. Logging 2: number before/after NG / fixed interval *5",
            },
            "Focus Adjustment": {
                "Focus": "Auto *7",
            },
            "Image Data Transfer": {
                "Transfer destination": "microSD card / FTP server / SFTP server",
                "Transfer format": "BMP / JPEG / iv4p / txt",
                "Transfer conditions": "OK / NG / NG and OK near threshold *6 / OK near threshold *6 / All / Judgement Complete",
            },
            "Exposure Time": {
                "Exposure": "12 μs to 10 ms *8",
            },
            "Analysis Information": {
                "RUN display": "Tool-specific list (judgement, match, match bar display) *9",
                "RUN information": "OFF / histogram / processing time / count / output monitor *9",
            },
            "Lights": {
                "Illumination": [cameras[m]["illumination"] for m in models],
                "Lighting method": [cameras[m]["lighting"] for m in models],
            },
        },
        "footnotes": [
            "*1 If using at 3 m or more, Keyence recommends removing the polarising filter before use.",
            "*2 Colour type only.",
            "*3 Monochrome type only.",
            "*4 Total combined number of differentiation and position adjustment tools. Up to 64 differentiation tools. Up to 16 AI Count / AI OCR tools.",
            "*5 Saved to internal memory.",
            "*6 AI Differentiate, AI Identify, AI OCR (show matching rate) only.",
            "*7 Focus can be adjusted automatically during installation, not while running.",
            "*8 Maximum exposure time is 500 ms only when lighting is OFF.",
            "*9 Can be displayed on IV4-CP70, IV4-DU10, or PC software IV-H1SN.",
            "Source: Keyence IV4 models & specs pages, keyence.eu (accessed 2026-12-14). "
            "Compact sensor heads G/HG require the IV4-G120 / IV4-HG120 amplifier; "
            "images are the family product photos from keyence.eu used as reference.",
        ],
    }


# ============================================================
# CALCULATION ENGINE
# ============================================================
def evaluate_application(cam: Dict, distance_mm: float, part_w: float, part_h: float, feature_mm: float, req_px: float, margin_pct: float) -> Dict:
    fov_x, fov_y = fov_from_dist(distance_mm, cam)
    mmpp_h, pxpm_h = resolution_metrics(fov_x, cam["resolution_h"])
    mmpp_v, pxpm_v = resolution_metrics(fov_y, cam["resolution_v"])

    req_w = part_w * (1 + margin_pct / 100.0)
    req_h = part_h * (1 + margin_pct / 100.0)

    fit_ok = fov_x >= req_w and fov_y >= req_h
    fit_margin_w_pct = ((fov_x / req_w) - 1) * 100 if req_w > 0 else 0
    fit_margin_h_pct = ((fov_y / req_h) - 1) * 100 if req_h > 0 else 0
    fit_margin_pct = min(fit_margin_w_pct, fit_margin_h_pct)

    px_on_feature_h = feature_mm * pxpm_h
    px_on_feature_v = feature_mm * pxpm_v
    px_on_feature = min(px_on_feature_h, px_on_feature_v)
    detect_ok = px_on_feature >= req_px
    detect_margin_px = px_on_feature - req_px

    if fit_ok and detect_ok:
        verdict = "ok"
    elif px_on_feature >= 1.0 and fit_ok:
        verdict = "marginal"
    else:
        verdict = "fail"

    roi_coverage = (part_w * part_h) / (fov_x * fov_y) * 100 if fov_x > 0 and fov_y > 0 else 0.0

    return {
        "distance": distance_mm,
        "fov_x": fov_x,
        "fov_y": fov_y,
        "mmpp_h": mmpp_h,
        "mmpp_v": mmpp_v,
        "pxpm_h": pxpm_h,
        "pxpm_v": pxpm_v,
        "fit_ok": fit_ok,
        "detect_ok": detect_ok,
        "fit_margin_pct": fit_margin_pct,
        "detect_margin_px": detect_margin_px,
        "px_on_feature": px_on_feature,
        "px_on_feature_h": px_on_feature_h,
        "px_on_feature_v": px_on_feature_v,
        "roi_coverage_pct": roi_coverage,
        "verdict": verdict,
        "min_feature_1px": min_feature_for_threshold(mmpp_h, 1),
        "min_feature_3px": min_feature_for_threshold(mmpp_h, 3),
        "min_feature_5px": min_feature_for_threshold(mmpp_h, 5),
        "required_fov_x": req_w,
        "required_fov_y": req_h,
    }


@st.cache_data(show_spinner=False)
def find_valid_distance_range(cam: Dict, part_w: float, part_h: float, feature_mm: float, req_px: float, margin_pct: float, step: int = 10) -> Dict:
    valid = []
    samples = []
    for d in range(int(cam["min_dist"]), int(cam["max_dist"]) + 1, step):
        res = evaluate_application(cam, d, part_w, part_h, feature_mm, req_px, margin_pct)
        samples.append(res)
        if res["fit_ok"] and res["detect_ok"]:
            valid.append(d)

    if not valid:
        return {"valid": False, "min": None, "max": None, "best": None, "samples": samples}

    best = valid[len(valid) // 2]
    return {"valid": True, "min": min(valid), "max": max(valid), "best": best, "samples": samples}


def oriented_cam(cam: Dict, rotated90: bool = False) -> Dict:
    """Kopija kamere z zamenjanima FOV/piksli za rotacijo 90° (HxW).
    Pri 90° postane daljsa stran senzorja (1280 px) visina vidnega polja
    glede na del — mm/px ostaneta enaka, prileganje za visoke dele pa se
    lahko bistveno izboljsa."""
    if not rotated90:
        return dict(cam)
    oc = dict(cam)
    oc["min_fov_x"], oc["min_fov_y"] = cam["min_fov_y"], cam["min_fov_x"]
    oc["max_fov_x"], oc["max_fov_y"] = cam["max_fov_y"], cam["max_fov_x"]
    oc["resolution_h"], oc["resolution_v"] = cam["resolution_v"], cam["resolution_h"]
    oc["orientation"] = "90° rotated (HxW)"
    return oc


@st.cache_data(show_spinner=False)
def recommend_cameras(cameras: Dict[str, Dict], preferred_distance: float, part_w: float, part_h: float, feature_mm: float, req_px: float, margin_pct: float, require_color: str) -> pd.DataFrame:
    rows = []
    for name, cam in cameras.items():
        if require_color == "Colour only" and not cam["color"]:
            continue
        if require_color == "Monochrome only" and cam["color"]:
            continue

        orientation_label, range_info, _best_ev_orientation, ocam = best_orientation_result(cam, part_w, part_h, feature_mm, req_px, margin_pct)
        _preferred_in_range = ocam["min_dist"] <= preferred_distance <= ocam["max_dist"]
        current = evaluate_application(ocam, clamp(preferred_distance, ocam["min_dist"], ocam["max_dist"]), part_w, part_h, feature_mm, req_px, margin_pct)
        current_verdict = current["verdict"].upper() if _preferred_in_range else "OUT OF RANGE"

        if range_info["valid"]:
            best_d = range_info["best"]
            best_eval = evaluate_application(ocam, best_d, part_w, part_h, feature_mm, req_px, margin_pct)
            span = range_info["max"] - range_info["min"]
            dist_penalty = abs(best_d - preferred_distance)
            score = 1000 + min(span, 400) * 0.25 + best_eval["detect_margin_px"] * 25 + best_eval["fit_margin_pct"] - dist_penalty * 0.1
            recommendation = "Recommended"
            rank_key = 0
            valid_range = f"{range_info['min']} to {range_info['max']} mm"
        else:
            # Brez full-pass obsega: najprej prileganje (z margino), sele nato detekcija.
            # Best distance je vedno v obmocju, kjer se del prilega (ali najvecji FOV, ce se ne prilega nikjer) —
            # nikoli tocka z velikim px in delom zunaj FOV/ROI.
            fit_samples = [s for s in range_info["samples"] if s["fit_ok"]]
            if fit_samples:
                best_eval = max(fit_samples, key=lambda s: (s["px_on_feature"], -s["distance"]))
                best_d = int(best_eval["distance"])
                score = 500 + best_eval["px_on_feature"] * 30 + min(best_eval["fit_margin_pct"], 50) - abs(best_d - preferred_distance) * 0.05
                recommendation = "Closest fit (detection short)"
                rank_key = 1
            else:
                best_eval = max(range_info["samples"], key=lambda s: (s["fit_margin_pct"], s["px_on_feature"]))
                best_d = int(best_eval["distance"])
                score = best_eval["fit_margin_pct"] + best_eval["px_on_feature"] * 2
                recommendation = "Does not fit"
                rank_key = 2
            valid_range = "No full pass range"

        rows.append(
            {
                "Model": name,
                "Type": cam["type"],
                "Orientation": orientation_label,
                "Sensor": "Colour" if cam["color"] else "Monochrome",
                "Current Verdict": current_verdict,
                "Recommended Range": valid_range,
                "Best Distance (mm)": best_d if best_d is not None else "—",
                "Min Feature @ 3px": round(best_eval["min_feature_3px"], 3),
                "Detection Margin (px)": round(best_eval["detect_margin_px"], 2),
                "Fit Margin (%)": round(best_eval["fit_margin_pct"], 1),
                "Score": round(score, 2),
                "Recommendation": recommendation,
                "_rank_key": rank_key,
            }
        )

    df = pd.DataFrame(rows)
    if df.empty:
        return df
    return df.sort_values(["_rank_key", "Score"], ascending=[True, False]).drop(columns=["_rank_key"]).reset_index(drop=True)


def best_effort_eval(cam: Dict, part_w: float, part_h: float, feature_mm: float, req_px: float, margin_pct: float) -> Tuple[Dict, Dict]:
    """Najboljsi rezultat kamere z vrstnim redom kriterijev: najprej prileganje
    dela v FOV (z margino), nato detekcija (px). Razdalja brez prileganja
    (npr. 50 mm z ogromnim px) nikoli ni 'best', ce kjer koli prileganje obstaja."""
    rng = find_valid_distance_range(cam, part_w, part_h, feature_mm, req_px, margin_pct)
    if rng["valid"]:
        return rng, evaluate_application(cam, rng["best"], part_w, part_h, feature_mm, req_px, margin_pct)
    fit_samples = [s for s in rng["samples"] if s["fit_ok"]]
    if fit_samples:
        return rng, max(fit_samples, key=lambda s: (s["px_on_feature"], -s["distance"]))
    # Del se ne prilega nikjer: najblizje prileganju (najvecji FOV / najmanj negativna margina).
    return rng, max(rng["samples"], key=lambda s: (s["fit_margin_pct"], s["px_on_feature"]))


def _orientation_rank(rng: Dict, ev: Dict) -> Tuple[int, float, float]:
    if rng["valid"]:
        return (3, ev["detect_margin_px"], ev["fit_margin_pct"])
    if ev["fit_ok"]:
        return (2, ev["px_on_feature"], ev["fit_margin_pct"])
    return (1, ev["fit_margin_pct"], ev["px_on_feature"])


def best_orientation_result(cam: Dict, part_w: float, part_h: float, feature_mm: float, req_px: float, margin_pct: float) -> Tuple[str, Dict, Dict, Dict]:
    """Za kamero preveri obe orientaciji (0° in 90°) in vrni boljso:
    (oznaka orientacije, range_info, best_eval, orientirana kamera)."""
    best = None
    for label, rotated in (("0° (WxH)", False), ("90° rotated (HxW)", True)):
        oc = oriented_cam(cam, rotated)
        rng, ev = best_effort_eval(oc, part_w, part_h, feature_mm, req_px, margin_pct)
        key = _orientation_rank(rng, ev)
        if best is None or key > best[0]:
            best = (key, label, rng, ev, oc)
    return best[1], best[2], best[3], best[4]



def camera_diagnosis(cam: Dict, part_w: float, part_h: float, feature_mm: float, req_px: float, margin_pct: float, preferred_distance: float) -> Dict:
    """Razlogi in konkretni predlogi za izboljsanje nastavitve (za Overview/Guide)."""
    rng = find_valid_distance_range(cam, part_w, part_h, feature_mm, req_px, margin_pct)
    samples = rng["samples"]
    at_min = evaluate_application(cam, cam["min_dist"], part_w, part_h, feature_mm, req_px, margin_pct)
    at_max = evaluate_application(cam, cam["max_dist"], part_w, part_h, feature_mm, req_px, margin_pct)
    first_fit = next((s for s in samples if s["fit_ok"]), None)
    issues: List[str] = []
    suggestions: List[str] = []

    if rng["valid"]:
        if not (rng["min"] <= preferred_distance <= rng["max"]):
            best_ev = evaluate_application(cam, rng["best"], part_w, part_h, feature_mm, req_px, margin_pct)
            suggestions.append(
                f"Move the mounting distance into the full-pass range "
                f"{rng['min']} to {rng['max']} mm (best {rng['best']} mm, "
                f"feature {best_ev['px_on_feature']:.2f} px there)."
            )
    else:
        fit_possible = first_fit is not None
        detect_at_min = at_min["detect_ok"]
        if not fit_possible:
            issues.append(
                f"Part with margin needs {fmt_pair_mm(part_w * (1 + margin_pct / 100), part_h * (1 + margin_pct / 100))}, "
                f"but the largest FOV at {cam['max_dist']} mm is only {fmt_pair_mm(at_max['fov_x'], at_max['fov_y'])} — this camera can never fit the part."
            )
        if not detect_at_min:
            issues.append(
                f"Even at the closest distance ({cam['min_dist']} mm) the feature is only "
                f"{at_min['px_on_feature']:.2f} px (need {req_px} px) — choose a narrower field-of-view camera (400/500 class) or reduce the required pixels."
            )
        if fit_possible and detect_at_min:
            issues.append(
                "Fit and detection do not overlap: the part only fits farther away, "
                "but there the feature falls below the required pixels."
            )
        if first_fit is not None and first_fit["px_on_feature"] < 1:
            suggestions.append(
                f"Closest distance where the part fits is {first_fit['distance']} mm; "
                f"the feature there is only {first_fit['px_on_feature']:.2f} px — below even 1 px "
                f"(maximum {at_min['px_on_feature']:.2f} px at the closest distance). Increase the feature size; "
                f"no camera can reach 1 px for this feature."
            )
        elif first_fit is not None:
            suggestions.append(
                f"Closest distance where the part fits is {first_fit['distance']} mm; "
                f"the feature there is {first_fit['px_on_feature']:.2f} px — either accept "
                f"{first_fit['px_on_feature']:.2f} px (lower the requirement), choose a narrower-FOV camera, or reduce the fit margin."
            )
        if at_min["fit_ok"] and not detect_at_min:
            suggestions.append(
                f"At the closest distance the part fits but the feature is {at_min['px_on_feature']:.2f} px — "
                f"a narrower-FOV camera at its best distance is the usual fix (see recommendation below)."
            )

    return {
        "range": rng,
        "at_min": at_min,
        "at_max": at_max,
        "first_fit": first_fit,
        "issues": issues,
        "suggestions": suggestions,
    }



# ============================================================
# EXPORT HELPERS
# ============================================================
@st.cache_data(show_spinner=False)
def generate_excel_log(history: List[Dict]) -> bytes:
    output = io.BytesIO()
    df = pd.DataFrame(history)
    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        df.to_excel(writer, sheet_name="Session Log", index=False)
    output.seek(0)
    return output.read()


@st.cache_data(show_spinner=False)
def recommendations_to_xlsx(df: pd.DataFrame) -> bytes:
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="Recommendations")
    output.seek(0)
    return output.read()


def generate_pdf_report(report: Dict) -> bytes:
    try:
        from reportlab.lib import colors
        from reportlab.lib.pagesizes import A4
        from reportlab.lib.units import mm
        from reportlab.pdfbase import pdfmetrics
        from reportlab.pdfbase.ttfonts import TTFont
        from reportlab.pdfgen import canvas
    except Exception as exc:
        raise RuntimeError(
            "PDF export requires reportlab. Install it with: pip install reportlab"
        ) from exc

    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4

    # Font z latin-ext (č/ć/ž/š), sicer Helvetica pokvari znake v imenih.
    font_regular, font_bold = "Helvetica", "Helvetica-Bold"
    for _font_name, _candidates in [
        ("PDFSans", [r"C:\Windows\Fonts\arial.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"]),
        ("PDFSans-Bold", [r"C:\Windows\Fonts\arialbd.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"]),
    ]:
        for _path in _candidates:
            if os.path.exists(_path):
                try:
                    pdfmetrics.registerFont(TTFont(_font_name, _path))
                    if _font_name == "PDFSans":
                        font_regular = _font_name
                    else:
                        font_bold = _font_name
                except Exception:
                    pass
                break

    def line(y, text, size=10, color=colors.black, bold=False, x_mm=18):
        c.setFillColor(color)
        c.setFont(font_bold if bold else font_regular, size)
        c.drawString(x_mm * mm, y, text)

    def split_wrapped(text, font_name, size, max_width_pt):
        """Prelomi besedilo, tudi znotraj predolge besede brez presledkov."""
        lines, cur = [], ""
        for word in str(text).split():
            while pdfmetrics.stringWidth(word, font_name, size) > max_width_pt:
                avail = max_width_pt - (pdfmetrics.stringWidth(cur + " ", font_name, size) if cur else 0)
                cut = 1
                while cut < len(word) and pdfmetrics.stringWidth(word[:cut + 1], font_name, size) <= avail:
                    cut += 1
                cur = f"{cur} {word[:cut]}".strip()
                lines.append(cur)
                cur = ""
                word = word[cut:]
            trial = f"{cur} {word}".strip()
            if pdfmetrics.stringWidth(trial, font_name, size) <= max_width_pt or not cur:
                cur = trial
            else:
                lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
        return lines or [""]

    def wrapped_lines(y, text, size=10, color=colors.black, bold=False, max_width_pt=None, bullet=False, line_gap_mm=6):
        if max_width_pt is None:
            max_width_pt = width - 36 * mm
        font_name = font_bold if bold else font_regular
        chunks = split_wrapped(text, font_name, size, max_width_pt)
        for idx, chunk in enumerate(chunks):
            prefix = "• " if (bullet and idx == 0) else ""
            line(y, f"{prefix}{chunk}", size=size, color=color, bold=bold)
            y -= line_gap_mm * mm
        return y

    y = height - 18 * mm
    c.setFillColor(colors.HexColor("#143b63"))
    c.rect(0, height - 30 * mm, width, 30 * mm, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.setFont(font_bold, 16)
    c.drawString(18 * mm, height - 18 * mm, "Keyence IV4 Engineering Report")
    c.setFont(font_regular, 9)
    c.drawString(18 * mm, height - 24 * mm, report["created"])

    y = height - 42 * mm
    blocks = [
        ("Project", report["project"] or "—"),
        ("Engineer", report["engineer"] or "—"),
        ("Camera", report["camera"]),
        ("Distance", f"{report['distance']} mm"),
        ("FOV", report["fov"]),
        ("Resolution", report["resolution"]),
        ("Min feature @ 3 px", report["min_feature_3px"]),
        ("Verdict", report["verdict_text"]),
    ]

    x1_mm = 20
    x2_mm = 105
    col_width_pt = 76 * mm
    wrapped_blocks = [
        (k, split_wrapped(str(v), font_regular, 11, col_width_pt))
        for k, v in blocks
    ]

    def _col_height_mm(col_blocks):
        if not col_blocks:
            return 0
        total = sum(5 + 5 * (max(1, len(lines)) - 1) for _, lines in col_blocks)
        total += 7 * (len(col_blocks) - 1)
        return total + 10

    rect_h_mm = max(_col_height_mm(wrapped_blocks[:4]), _col_height_mm(wrapped_blocks[4:]))
    c.setStrokeColor(colors.HexColor("#d7e2ee"))
    c.setFillColor(colors.HexColor("#f8fbff"))
    c.roundRect(14 * mm, y - rect_h_mm * mm, width - 28 * mm, rect_h_mm * mm, 4 * mm, fill=1, stroke=1)

    cur_y1 = y - 6 * mm
    cur_y2 = y - 6 * mm
    for i, (k, value_lines) in enumerate(wrapped_blocks):
        cur_y = cur_y1 if i < 4 else cur_y2
        x_mm = x1_mm if i < 4 else x2_mm
        line(cur_y, f"{k}:", size=9, color=colors.HexColor("#5d748a"), bold=True, x_mm=x_mm)
        vy = cur_y - 5 * mm
        for value_line in value_lines:
            line(vy, value_line, size=11, color=colors.HexColor("#17202a"), x_mm=x_mm)
            vy -= 5 * mm
        advance_mm = (5 + 5 * (max(1, len(value_lines)) - 1)) + 7
        if i < 4:
            cur_y1 -= advance_mm * mm
        else:
            cur_y2 -= advance_mm * mm

    y -= (rect_h_mm + 10) * mm
    line(y, "Application Inputs", size=12, color=colors.HexColor("#143b63"), bold=True)
    y -= 8 * mm
    for text in report["application_lines"]:
        if y < 35 * mm:
            c.showPage()
            y = height - 20 * mm
        y = wrapped_lines(y, text, size=10, color=colors.HexColor("#1f2f3d"), bullet=True, max_width_pt=width - 36 * mm - 14)

    y -= 4 * mm
    line(y, "Engineering Notes", size=12, color=colors.HexColor("#143b63"), bold=True)
    y -= 8 * mm
    for text in report["notes_lines"]:
        if y < 35 * mm:
            c.showPage()
            y = height - 20 * mm
        y = wrapped_lines(y, text, size=10, color=colors.HexColor("#1f2f3d"), bullet=True, max_width_pt=width - 36 * mm - 14)

    c.showPage()
    c.save()
    buffer.seek(0)
    return buffer.read()


# ============================================================
# SPEC TABLE RENDERER
# ============================================================
def spec_value_to_list(value, n: int) -> List[str]:
    if isinstance(value, list):
        return [str(v) for v in value]
    return [str(value) for _ in range(n)]


def build_specs_dataframe(iv4_data: Dict) -> pd.DataFrame:
    rows = []
    models = iv4_data["models"]
    for category, items in iv4_data["categories"].items():
        first = True
        for item_name, item_value in items.items():
            vals = spec_value_to_list(item_value, len(models))
            row = {"Category": category if first else "", "Parameter": item_name}
            for model, val in zip(models, vals):
                row[model] = val
            rows.append(row)
            first = False
    return pd.DataFrame(rows)


@st.cache_data(show_spinner=False)
def get_specs_dataframe() -> pd.DataFrame:
    return build_specs_dataframe(get_iv4_specs_data())


def render_specs_html(df: pd.DataFrame, differences_only: bool = False):
    display_df = df.copy()
    if differences_only:
        keep_rows = []
        model_cols = [c for c in display_df.columns if c not in ["Category", "Parameter"]]
        for _, row in display_df.iterrows():
            vals = [str(row[c]).strip() for c in model_cols]
            if row["Category"] or len(set(vals)) > 1:
                keep_rows.append(True)
            else:
                keep_rows.append(False)
        display_df = display_df[keep_rows].reset_index(drop=True)

    model_cols = [c for c in display_df.columns if c not in ["Category", "Parameter"]]
    html = ["<div class='spec-table-wrap'><table class='spec-table'>"]
    html.append("<thead><tr><th>Category</th><th>Parameter</th>")
    for col in model_cols:
        html.append(f"<th>{col}</th>")
    html.append("</tr></thead><tbody>")

    for _, row in display_df.iterrows():
        category_cls = "spec-category" if str(row["Category"]).strip() else ""
        html.append("<tr>")
        html.append(f"<td class='{category_cls}'>{row['Category']}</td>")
        html.append(f"<td>{row['Parameter']}</td>")
        for col in model_cols:
            html.append(f"<td>{str(row[col])}</td>")
        html.append("</tr>")

    html.append("</tbody></table></div>")
    st.markdown("".join(html), unsafe_allow_html=True)


# ============================================================
# CHARTS
# ============================================================
@st.cache_data(show_spinner=False)
def _distance_sweep_data(min_dist: int, max_dist: int, min_fov_x: float, max_fov_x: float, min_fov_y: float, max_fov_y: float, resolution_h: int, resolution_v: int, part_w: float, part_h: float, feature_mm: float, req_px: float, margin_pct: float) -> Tuple[Tuple[float, ...], Tuple[float, ...], Tuple[float, ...], Tuple[float, ...]]:
    cam = {
        "min_dist": min_dist,
        "max_dist": max_dist,
        "min_fov_x": min_fov_x,
        "max_fov_x": max_fov_x,
        "min_fov_y": min_fov_y,
        "max_fov_y": max_fov_y,
        "resolution_h": resolution_h,
        "resolution_v": resolution_v,
    }
    distances = tuple(range(int(min_dist), int(max_dist) + 1, 25))
    fov_w, min_feature_3px, px_on_feature = [], [], []
    for d in distances:
        res = evaluate_application(cam, d, part_w, part_h, feature_mm, req_px, margin_pct)
        fov_w.append(res["fov_x"])
        min_feature_3px.append(res["min_feature_3px"])
        px_on_feature.append(res["px_on_feature"])
    return distances, tuple(fov_w), tuple(min_feature_3px), tuple(px_on_feature)


def build_distance_sweep_figure(cam: Dict, part_w: float, part_h: float, feature_mm: float, req_px: float, margin_pct: float, current_distance: float) -> go.Figure:
    distances, fov_w, min_feature_3px, px_on_feature = _distance_sweep_data(
        int(cam["min_dist"]), int(cam["max_dist"]),
        cam["min_fov_x"], cam["max_fov_x"], cam["min_fov_y"], cam["max_fov_y"],
        int(cam["resolution_h"]), int(cam["resolution_v"]),
        part_w, part_h, feature_mm, req_px, margin_pct,
    )

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=distances, y=fov_w, mode="lines", name="FOV width (mm)", yaxis="y1", line=dict(color="#152738", width=2.5)))
    fig.add_trace(go.Scatter(x=distances, y=min_feature_3px, mode="lines", name="Min feature @ 3 px (mm)", yaxis="y2", line=dict(color="#7a8b99", width=2.5)))
    fig.add_vline(x=current_distance, line_width=2, line_dash="dash", annotation_text="Current")
    fig.update_layout(
        height=360,
        margin=dict(l=20, r=20, t=20, b=20),
        paper_bgcolor="white",
        plot_bgcolor="white",
        legend=dict(orientation="h", y=-0.16, x=0),
        yaxis=dict(title="FOV width (mm)", showgrid=True, gridcolor="#edf2f7"),
        yaxis2=dict(title="Min feature @ 3 px (mm)", overlaying="y", side="right"),
        xaxis=dict(title="Distance (mm)", showgrid=False),
    )
    return fig


def build_fov_overlay_figure(eval_res: Dict, part_w: float, part_h: float, roi_w: float, roi_h: float) -> go.Figure:
    fov_x = eval_res["fov_x"]
    fov_y = eval_res["fov_y"]

    half_x = fov_x / 2
    half_y = fov_y / 2
    part_half_x = part_w / 2
    part_half_y = part_h / 2
    roi_half_x = roi_w / 2
    roi_half_y = roi_h / 2

    fig = go.Figure()
    fig.add_shape(type="rect", x0=-half_x, x1=half_x, y0=-half_y, y1=half_y, line=dict(width=2, color="#152738"), fillcolor="rgba(21,39,56,0.07)")
    fig.add_shape(type="rect", x0=-part_half_x, x1=part_half_x, y0=-part_half_y, y1=part_half_y, line=dict(width=2, color="#52667a"), fillcolor="rgba(82,102,122,0.16)")
    fig.add_shape(type="rect", x0=-roi_half_x, x1=roi_half_x, y0=-roi_half_y, y1=roi_half_y, line=dict(width=2, color="#43586b", dash="dot"), fillcolor="rgba(82,102,122,0.07)")

    pad = max(fov_x, fov_y) * 0.15
    # Anotacije stran od robov pravokotnikov + bela podlaga (berljivost, FE-2).
    _annot_bg = dict(bgcolor="rgba(255,255,255,0.88)", borderpad=3)
    fig.add_annotation(x=0, y=half_y + pad * 0.35, text=f"Full FOV {fov_x:.0f} × {fov_y:.0f} mm", showarrow=False, **_annot_bg)
    fig.add_annotation(x=0, y=0, text=f"Part {part_w:.0f} × {part_h:.0f} mm", showarrow=False, **_annot_bg)
    fig.add_annotation(x=0, y=-half_y - pad * 0.55, text=f"ROI {roi_w:.0f} × {roi_h:.0f} mm", showarrow=False, **_annot_bg)
    fig.update_layout(
        height=420,
        margin=dict(l=15, r=15, t=25, b=15),
        xaxis=dict(showgrid=False, zeroline=False, showticklabels=False, range=[-half_x - pad, half_x + pad]),
        yaxis=dict(showgrid=False, zeroline=False, showticklabels=False, scaleanchor="x", scaleratio=1, range=[-half_y - pad, half_y + pad]),
        paper_bgcolor="white",
        plot_bgcolor="white",
    )
    return fig


def build_side_view_figure(cam: Dict, eval_res: Dict, part_w: float) -> go.Figure:
    dist = eval_res["distance"]
    fov_x = eval_res["fov_x"]
    half = fov_x / 2
    fig = go.Figure()

    fig.add_shape(type="line", x0=0, x1=0, y0=0, y1=40, line=dict(width=6))
    fig.add_shape(type="line", x0=dist, x1=dist, y0=-half, y1=half, line=dict(width=2, dash="dot"))
    fig.add_shape(type="line", x0=0, x1=dist, y0=0, y1=half, line=dict(width=2))
    fig.add_shape(type="line", x0=0, x1=dist, y0=0, y1=-half, line=dict(width=2))
    fig.add_shape(type="rect", x0=dist - 8, x1=dist + 8, y0=-(part_w / 2), y1=(part_w / 2), line=dict(width=2, color="#52667a"), fillcolor="rgba(82,102,122,0.18)")
    fig.add_annotation(x=0, y=50, text=cam.get("form", "Camera"), xanchor="left", showarrow=False)
    fig.add_annotation(x=dist / 2, y=half + 25, text=f"Distance {dist:.0f} mm", showarrow=False, bgcolor="rgba(255,255,255,0.88)", borderpad=3)
    fig.add_annotation(x=dist / 2, y=-half - 30, text=f"FOV width {fov_x:.0f} mm", showarrow=False, bgcolor="rgba(255,255,255,0.88)", borderpad=3)

    fig.update_layout(
        height=300,
        margin=dict(l=15, r=15, t=20, b=20),
        xaxis=dict(showgrid=False, zeroline=False, showticklabels=False, range=[-40, dist + 140]),
        yaxis=dict(showgrid=False, zeroline=False, showticklabels=False, range=[-half - 60, half + 60]),
        paper_bgcolor="white",
        plot_bgcolor="white",
    )
    return fig


def _box_mesh_3d(cx, cy, cz, hx, hy, hz, color, opacity=0.9, name=None):
    xs = [cx - hx, cx + hx, cx + hx, cx - hx, cx - hx, cx + hx, cx + hx, cx - hx]
    ys = [cy - hy, cy - hy, cy + hy, cy + hy, cy - hy, cy - hy, cy + hy, cy + hy]
    zs = [cz - hz, cz - hz, cz - hz, cz - hz, cz + hz, cz + hz, cz + hz, cz + hz]
    faces = [
        (0, 1, 2), (0, 2, 3), (4, 6, 5), (4, 7, 6),
        (0, 4, 5), (0, 5, 1), (1, 5, 6), (1, 6, 2),
        (2, 6, 7), (2, 7, 3), (3, 7, 4), (3, 4, 0),
    ]
    return go.Mesh3d(
        x=xs, y=ys, z=zs,
        i=[f[0] for f in faces], j=[f[1] for f in faces], k=[f[2] for f in faces],
        color=color, opacity=opacity, flatshading=True, name=name, showscale=False, showlegend=False,
        lighting=dict(ambient=0.65, diffuse=0.8, specular=0.2, roughness=0.6),
    )


def _legend_dummy_3d(name: str, color: str):
    """Nevidna sled samo za vnos v legendi (Mesh3d se v legendi ne prikaze)."""
    return go.Scatter3d(
        x=[0], y=[0], z=[0], mode="markers",
        marker=dict(size=9, color=color, symbol="square", opacity=0.0),
        name=name, showlegend=True,
    )


def _rect_lines_3d(corners, color, width=3, name=None, dash=None):
    pts = corners + [corners[0]]
    line = dict(color=color, width=width)
    if dash:
        line["dash"] = dash
    return go.Scatter3d(
        x=[p[0] for p in pts], y=[p[1] for p in pts], z=[p[2] for p in pts],
        mode="lines", line=line, name=name, showlegend=name is not None,
    )


def _cone_lines_3d(apex, corners, color="#52667a"):
    traces = []
    for c in corners:
        traces.append(go.Scatter3d(
            x=[apex[0], c[0]], y=[apex[1], c[1]], z=[apex[2], c[2]],
            mode="lines", line=dict(color=color, width=2), showlegend=False,
        ))
    return traces


def _label_3d(x, y, z, text, color="#14212e"):
    return go.Scatter3d(
        x=[x], y=[y], z=[z], mode="markers+text",
        marker=dict(size=1, opacity=0),
        text=[text], textposition="middle center",
        textfont=dict(size=12, color=color),
        showlegend=False,
    )


def build_top_view_3d_figure(eval_res: Dict, part_w: float, part_h: float, roi_w: float, roi_h: float) -> go.Figure:
    """3D pogled od zgoraj: kamera nad ravnino dela, stožec FOV, del in ROI.
    Razdalja (z) je stisnjena zaradi berljivosti — oznake so v pravih mm."""
    fov_x, fov_y = eval_res["fov_x"], eval_res["fov_y"]
    dist = float(eval_res["distance"])
    maxdim = max(fov_x, fov_y, part_w, part_h, 1.0)
    zscale = (0.85 * maxdim) / dist if dist > 0 else 1.0
    cam_z = dist * zscale
    thickness = max(2.0, min(part_w, part_h) * 0.07)

    fov_corners = [(-fov_x / 2, -fov_y / 2, 0), (fov_x / 2, -fov_y / 2, 0), (fov_x / 2, fov_y / 2, 0), (-fov_x / 2, fov_y / 2, 0)]
    roi_corners = [(-roi_w / 2, -roi_h / 2, thickness + 1), (roi_w / 2, -roi_h / 2, thickness + 1), (roi_w / 2, roi_h / 2, thickness + 1), (-roi_w / 2, roi_h / 2, thickness + 1)]
    cam_body = max(fov_x, fov_y) * 0.10

    fig = go.Figure()
    # Vrednosti v legendi (brez prostorskih oznak, ki jih seka geometrija).
    fig.add_trace(_rect_lines_3d(fov_corners, "#152738", 3, f"Full FOV {fov_x:.0f} × {fov_y:.0f} mm"))
    fig.add_trace(_box_mesh_3d(0, 0, thickness / 2, part_w / 2, part_h / 2, thickness / 2, "#52667a", 0.88, f"Part {part_w:.0f} × {part_h:.0f} mm"))
    fig.add_trace(_rect_lines_3d(roi_corners, "#43586b", 3, f"ROI {roi_w:.0f} × {roi_h:.0f} mm", dash="dash"))
    fig.add_trace(_box_mesh_3d(0, 0, cam_z + cam_body / 2, cam_body * 0.7, cam_body * 0.7, cam_body / 2, "#152738", 1.0, f"Camera · {dist:.0f} mm"))
    fig.add_trace(_legend_dummy_3d(f"Part {part_w:.0f} × {part_h:.0f} mm", "#52667a"))
    fig.add_trace(_legend_dummy_3d(f"Camera · {dist:.0f} mm", "#152738"))
    for tr in _cone_lines_3d((0, 0, cam_z), fov_corners):
        fig.add_trace(tr)

    xr = maxdim * 0.85
    fig.update_layout(
        height=440,
        margin=dict(l=40, r=40, t=40, b=55),
        title=dict(text="Camera → FOV cone → part", font=dict(size=13, color="#152738")),
        scene=dict(
            xaxis=dict(title="", range=[-xr, xr], backgroundcolor="white", gridcolor="#dbe4ec", zerolinecolor="#9db2c4"),
            yaxis=dict(title="", range=[-xr * 0.75, xr * 0.75], backgroundcolor="white", gridcolor="#dbe4ec", zerolinecolor="#9db2c4"),
            zaxis=dict(title="", range=[0, cam_z + cam_body * 1.4], backgroundcolor="white", gridcolor="#dbe4ec", zerolinecolor="#9db2c4"),
            aspectmode="manual",
            aspectratio=dict(x=1.4, y=1.05, z=0.8),
            camera=dict(eye=dict(x=1.5, y=-1.5, z=1.1)),
        ),
        paper_bgcolor="white",
        legend=dict(orientation="h", y=-0.08, x=0, font=dict(size=11)),
        font=dict(color="#14212e"),
    )
    return fig


def build_side_view_3d_figure(cam: Dict, eval_res: Dict, part_w: float, part_h: float) -> go.Figure:
    """3D stranski pogled: kamera levo, stožec do ravnine dela desno.
    Os razdalje (x) je stisnjena zaradi berljivosti — oznake so v pravih mm."""
    fov_x, fov_y = eval_res["fov_x"], eval_res["fov_y"]
    dist = float(eval_res["distance"])
    maxdim = max(fov_x, fov_y, part_w, part_h, 1.0)
    xscale = (1.25 * maxdim) / dist if dist > 0 else 1.0
    part_x = dist * xscale
    thickness = max(2.0, min(part_w, part_h) * 0.07)
    cam_body = maxdim * 0.12

    fov_corners = [
        (part_x, -fov_x / 2, -fov_y / 2), (part_x, fov_x / 2, -fov_y / 2),
        (part_x, fov_x / 2, fov_y / 2), (part_x, -fov_x / 2, fov_y / 2),
    ]

    fig = go.Figure()
    fig.add_trace(_box_mesh_3d(-cam_body * 0.8, 0, 0, cam_body * 0.55, cam_body * 0.55, cam_body * 0.55, "#152738", 1.0, f"Camera ({cam.get('form', 'camera')})"))
    fig.add_trace(_box_mesh_3d(part_x + thickness / 2, 0, 0, thickness / 2, part_w / 2, part_h / 2, "#52667a", 0.9, f"Part {part_w:.0f} × {part_h:.0f} mm"))
    fig.add_trace(_rect_lines_3d(fov_corners, "#152738", 3, f"Full FOV width {fov_x:.0f} mm"))
    fig.add_trace(_legend_dummy_3d(f"Part {part_w:.0f} × {part_h:.0f} mm", "#52667a"))
    fig.add_trace(_legend_dummy_3d(f"Camera ({cam.get('form', 'camera')})", "#152738"))
    for tr in _cone_lines_3d((0, 0, 0), fov_corners):
        fig.add_trace(tr)
    fig.add_trace(_label_3d(part_x / 2, 0, fov_y / 2 + maxdim * 0.10, f"Distance {dist:.0f} mm (scaled)", "#14212e"))

    yr = maxdim * 0.75
    fig.update_layout(
        height=440,
        margin=dict(l=40, r=40, t=40, b=55),
        title=dict(text="Side view: camera → viewing cone → part plane", font=dict(size=13, color="#152738")),
        scene=dict(
            xaxis=dict(title="", range=[-cam_body * 1.6, part_x + maxdim * 0.25], backgroundcolor="white", gridcolor="#dbe4ec", zerolinecolor="#9db2c4"),
            yaxis=dict(title="", range=[-yr, yr], backgroundcolor="white", gridcolor="#dbe4ec", zerolinecolor="#9db2c4"),
            zaxis=dict(title="", range=[-yr, yr], backgroundcolor="white", gridcolor="#dbe4ec", zerolinecolor="#9db2c4"),
            aspectmode="manual",
            aspectratio=dict(x=1.5, y=1.0, z=1.0),
            camera=dict(eye=dict(x=1.4, y=-1.6, z=0.9)),
        ),
        paper_bgcolor="white",
        legend=dict(orientation="h", y=-0.08, x=0, font=dict(size=11)),
        font=dict(color="#14212e"),
    )
    return fig



# ============================================================
# INIT
# ============================================================
if "history" not in st.session_state:
    st.session_state.history = []
if "selected_camera_main" not in st.session_state:
    st.session_state.selected_camera_main = "IV4-500CA"
if "preferred_distance_main" not in st.session_state:
    st.session_state.preferred_distance_main = 500.0
if "camera_orientation_main" not in st.session_state:
    st.session_state.camera_orientation_main = "0° (WxH)"
if "setup_step" not in st.session_state:
    st.session_state.setup_step = 1

cameras = get_camera_data()
iv4_specs = get_iv4_specs_data()
specs_df = get_specs_dataframe()


# ============================================================
# SIDEBAR
# ============================================================
with st.sidebar:
    st.markdown("## 📷 IV4 Engineering Tool")
    st.caption("Light layout focused on engineering decisions")

    camera_name = st.selectbox("Selected camera", list(cameras.keys()), key="selected_camera_main")
    camera_orientation = st.radio(
        "Camera orientation",
        ["0° (WxH)", "90° rotated (HxW)"],
        key="camera_orientation_main",
    )
    rotation90 = camera_orientation.startswith("90")
    cam_base = cameras[camera_name]
    cam = oriented_cam(cam_base, rotation90)

    st.markdown("---")
    st.markdown("### Project")
    project_name = st.text_input("Project / machine", value="")
    engineer_name = st.text_input("Engineer", value="Dejan Rožič")

    st.markdown("---")
    st.markdown("### Application Inputs")
    part_w = st.number_input("Part width (mm)", min_value=1.0, value=120.0, step=1.0)
    part_h = st.number_input("Part height (mm)", min_value=1.0, value=80.0, step=1.0)
    feature_mm = st.number_input("Smallest feature (mm)", min_value=0.01, value=0.40, step=0.01, format="%.2f")
    req_px = st.select_slider("Required pixels on feature", options=[1, 2, 3, 5, 8, 10], value=3)
    margin_pct = st.slider("Part fit margin (%)", min_value=0, max_value=50, value=10, step=1)
    st.session_state.preferred_distance_main = clamp(
        float(st.session_state.preferred_distance_main), cam["min_dist"], cam["max_dist"]
    )
    preferred_distance = st.slider(
        "Preferred mounting distance (mm)",
        min_value=int(cam["min_dist"]),
        max_value=int(cam["max_dist"]),
        step=10,
        key="preferred_distance_main",
    )

    st.markdown("---")
    st.markdown("### Optional Filters")
    require_color = st.selectbox("Sensor preference", ["Any", "Colour only", "Monochrome only"], index=0)
    roi_scale = st.slider("ROI as % of part size", min_value=20, max_value=100, value=80, step=5)
    roi_w = part_w * roi_scale / 100.0
    roi_h = part_h * roi_scale / 100.0

    st.markdown("---")
    st.markdown("### Selected Camera")
    st.markdown(f"**Type:** {cam['type']}")
    st.markdown(f"**Form:** {cam['form']}")
    st.markdown(f"**Weight:** {cam['weight']}")
    st.markdown(f"**Sensor:** {'Colour' if cam['color'] else 'Monochrome'}")
    st.markdown(f"**Distance range:** {cam['min_dist']} to {cam['max_dist']} mm")
    st.markdown(f"**Orientation:** {camera_orientation}")
    st.markdown(f"**Effective resolution:** {cam['resolution_h']} × {cam['resolution_v']} px")
    st.markdown(f"**Illumination:** {cam['illumination']}")

    image_path = BASE_DIR / PICTURES_FOLDER / cam["image"]
    if image_path.exists():
        try:
            with Image.open(image_path) as img:
                st.image(img, caption=camera_name, width="stretch")
        except Exception:
            st.info("Camera image could not be loaded.")
    else:
        st.caption(f"Optional image: /{PICTURES_FOLDER}/{cam['image']}")


# ============================================================
# CORE RESULTS
# ============================================================
current_eval = evaluate_application(cam, preferred_distance, part_w, part_h, feature_mm, req_px, margin_pct)
range_info = find_valid_distance_range(cam, part_w, part_h, feature_mm, req_px, margin_pct)
recommendation_df = recommend_cameras(cameras, preferred_distance, part_w, part_h, feature_mm, req_px, margin_pct, require_color)

if current_eval["verdict"] == "ok":
    verdict_title = "✅ Suitable"
    verdict_class = "ok"
    verdict_text = (
        f"The selected setup fits the part with margin and places approximately {current_eval['px_on_feature']:.2f} px on the smallest feature."
    )
elif current_eval["verdict"] == "marginal":
    verdict_title = "⚠️ Marginal"
    verdict_class = "warn"
    verdict_text = (
        f"The part fits, but the smallest feature is only about {current_eval['px_on_feature']:.2f} px. Use a narrower view, shorter distance, or lower FOV."
    )
else:
    verdict_title = "❌ Not suitable"
    verdict_class = "bad"
    verdict_text = (
        "The current setup does not fully satisfy fit and detection requirements. Check the recommended distance range or choose another model."
    )


# ============================================================
# HEADER
# ============================================================
st.markdown(
    f"""
    <div class="hero">
        <h1>{APP_TITLE}</h1>
        <p>
            Engineering-first sizing workflow for part fit, feature detectability, mounting distance, and model selection across all 24 IV4 models (standard / G / H / HG).
            Active model: <b>{camera_name}</b>
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

sum_cols = st.columns(5)
with sum_cols[0]:
    summary_card("Selected model", camera_name, cam["type"])
with sum_cols[1]:
    summary_card("Mounting distance", fmt_mm(preferred_distance, 0), f"Range {cam['min_dist']} to {cam['max_dist']} mm")
with sum_cols[2]:
    summary_card("FOV at distance", fmt_pair_mm(current_eval['fov_x'], current_eval['fov_y']), f"Required {fmt_pair_mm(current_eval['required_fov_x'], current_eval['required_fov_y'])}")
with sum_cols[3]:
    summary_card("Resolution", fmt_mm_px(current_eval['mmpp_h']), f"{fmt_px_mm(current_eval['pxpm_h'])} horizontal")
with sum_cols[4]:
    summary_card("Min feature @ 3 px", fmt_mm(current_eval['min_feature_3px'], 3), f"Actual feature ≈ {current_eval['px_on_feature']:.2f} px")

verdict_html(
    verdict_title,
    verdict_text,
    verdict_class,
    badges=[
        (f"Part fit margin {fmt_pct(current_eval['fit_margin_pct'])}", "ok" if current_eval['fit_ok'] else "bad"),
        (f"Detection margin {current_eval['detect_margin_px']:.2f} px", "ok" if current_eval['detect_ok'] else "warn"),
        (f"ROI coverage {fmt_pct(current_eval['roi_coverage_pct'])}", "neutral"),
        (
            f"Recommended range {range_info['min']} to {range_info['max']} mm" if range_info['valid'] else "No full-pass distance range",
            "ok" if range_info['valid'] else ("warn" if verdict_class == "warn" else "bad"),
        ),
    ],
)

if current_eval["verdict"] != "ok" or not range_info["valid"]:
    _diag = camera_diagnosis(cam, part_w, part_h, feature_mm, req_px, margin_pct, preferred_distance)

    def _row_best_distance(model_name: str):
        _label, _rng, _ev, _ocam = best_orientation_result(cameras[model_name], part_w, part_h, feature_mm, req_px, margin_pct)
        return int(_ev["distance"]), _rng, _label, _ocam

    _alt_row = None
    if not recommendation_df.empty:
        _recommended = recommendation_df[recommendation_df["Recommendation"] == "Recommended"]
        _candidates = _recommended if not _recommended.empty else recommendation_df
        _different = _candidates[_candidates["Model"] != camera_name]
        if not _different.empty:
            _alt_row = _different.iloc[0]

    st.markdown('<div class="panel"><div class="panel-title">How to improve this setup</div>', unsafe_allow_html=True)
    for _issue in _diag["issues"]:
        st.write(f"- ✕ {_issue}")
    for _suggestion in _diag["suggestions"]:
        st.write(f"- 💡 {_suggestion}")

    if range_info["valid"] and not (range_info["min"] <= preferred_distance <= range_info["max"]):
        st.button(
            f"Use best distance {range_info['best']} mm for {camera_name}",
            on_click=_apply_camera_and_distance,
            args=(camera_name, float(range_info["best"]), camera_orientation),
            key="apply_best_distance_overview",
        )

    _rot_label, _rot_rng, _rot_ev, _rot_ocam = best_orientation_result(cam_base, part_w, part_h, feature_mm, req_px, margin_pct)
    _cur_rng, _cur_best_ev = best_effort_eval(cam, part_w, part_h, feature_mm, req_px, margin_pct)
    if _rot_label != camera_orientation and (
        _orientation_rank(_rot_rng, _rot_ev) > _orientation_rank(_cur_rng, _cur_best_ev)
        or (_rot_rng["valid"] and _rot_ev["px_on_feature"] > _cur_best_ev["px_on_feature"] + 0.01)
    ):
        _rot_verb = "Rotate the camera 90° (HxW)" if _rot_label.startswith("90") else "Rotate the camera back to 0° (WxH)"
        _rot_side_note = "the long FOV side then aligns with the part height" if _rot_label.startswith("90") else "the long FOV side then aligns with the part width"
        if _rot_rng["valid"]:
            st.write(
                f"- 💡 {_rot_verb}: full-pass range {fmt_mm(_rot_rng['min'], 0)} to {fmt_mm(_rot_rng['max'], 0)} "
                f"(best {int(_rot_ev['distance'])} mm, feature {_rot_ev['px_on_feature']:.2f} px) — {_rot_side_note}."
            )
        elif _rot_ev["fit_ok"]:
            st.write(
                f"- 💡 {_rot_verb}: the part fits from {int(_rot_ev['distance'])} mm "
                f"with {_rot_ev['px_on_feature']:.2f} px on the feature (fit margin {_rot_ev['fit_margin_pct']:.1f}%) — better than the current {camera_orientation} orientation."
            )
        else:
            st.write(
                f"- 💡 {_rot_verb} improves the fit margin to {_rot_ev['fit_margin_pct']:.1f}% at {int(_rot_ev['distance'])} mm (still not fitting fully)."
            )
        st.button(
            f"Rotate {camera_name} to {_rot_label} at {int(_rot_ev['distance'])} mm",
            on_click=_apply_camera_and_distance,
            args=(camera_name, float(_rot_ev["distance"]), _rot_label),
            key="apply_rotate_overview",
        )

    if _alt_row is not None:
        _alt_model = str(_alt_row["Model"])
        _alt_dist, _alt_rng, _alt_orient, _alt_ocam = _row_best_distance(_alt_model)
        _alt_ev = evaluate_application(_alt_ocam, _alt_dist, part_w, part_h, feature_mm, req_px, margin_pct)
        _alt_orient_note = f", rotated 90° (HxW)" if _alt_orient.startswith("90") else ""
        if _alt_rng["valid"]:
            st.write(
                f"- ✅ Recommended alternative: **{_alt_model}** ({cameras[_alt_model]['type']}{_alt_orient_note}) — "
                f"full-pass range {fmt_mm(_alt_rng['min'], 0)} to {fmt_mm(_alt_rng['max'], 0)}; "
                f"at {_alt_dist} mm the feature is {_alt_ev['px_on_feature']:.2f} px "
                f"and fit margin {_alt_ev['fit_margin_pct']:.1f}% (part inside FOV incl. margin)."
            )
        elif _alt_ev["fit_ok"]:
            st.write(
                f"- Closest compromise (no camera passes fully): **{_alt_model}** ({cameras[_alt_model]['type']}{_alt_orient_note}) — "
                f"at its closest fitting distance {_alt_dist} mm the part fits (margin {_alt_ev['fit_margin_pct']:.1f}%) "
                f"but the feature is only {_alt_ev['px_on_feature']:.2f} px (need {req_px} px). "
                f"Use it only if you can accept {req_px} → {_alt_ev['px_on_feature']:.2f} px, a larger feature, or a smaller margin."
            )
        else:
            st.write(
                f"- No camera fits this part with margin: the closest is **{_alt_model}** at its largest FOV "
                f"({_alt_dist} mm, fit margin {_alt_ev['fit_margin_pct']:.1f}%, FOV {fmt_pair_mm(_alt_ev['fov_x'], _alt_ev['fov_y'])} "
                f"vs required {fmt_pair_mm(_alt_ev['required_fov_x'], _alt_ev['required_fov_y'])}) — the part is still outside the FOV. "
                f"Reduce part size or fit margin, or use a wide-field camera at a larger distance."
            )
        st.button(
            f"Use {_alt_model} at {_alt_dist} mm{_alt_orient_note}",
            on_click=_apply_camera_and_distance,
            args=(_alt_model, float(_alt_dist), _alt_orient),
            key="apply_alt_camera_overview",
        )
    elif _diag["first_fit"] is not None:
        st.write(
            "- No camera in the current filter passes fully. Try widening the sensor "
            "preference in the sidebar, or lower the required pixels / fit margin above."
        )
    st.markdown('</div>', unsafe_allow_html=True)



with st.expander("Formulas and assumptions"):
    st.markdown(
        """
        <div class="formula">
        <b>FOV interpolation</b>: linear interpolation between the published minimum and maximum installation distance reference values.<br>
        <b>Resolution</b>: mm/px = FOV width ÷ horizontal pixels.<br>
        <b>Feature pixels</b>: feature size × px/mm.<br>
        <b>Practical threshold</b>: 3 px is a common minimum for reliable detection; 5 px is safer for robust inspection; 8–10 px is better for OCR or fine detail.<br>
        <b>Important</b>: real performance still depends on contrast, lighting, focus, depth variation, surface finish, and tool choice.
        </div>
        """,
        unsafe_allow_html=True,
    )


# ============================================================
# TABS
# ============================================================
overview_tab, sizing_tab, visuals_tab, compare_tab, selector_tab, guide_tab, specs_tab, reports_tab = st.tabs(
    [
        "Overview",
        "Application Sizing",
        "FOV & Visuals",
        "Compare Models",
        "Advanced Selector",
        "Setup Guide",
        "Full Technical Specs",
        "Reports & Export",
    ]
)


# ============================================================
# TAB 1 - OVERVIEW
# ============================================================
with overview_tab:
    left, right = st.columns([1.05, 1.2], gap="large")

    with left:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown('<div class="panel-title">Application summary</div>', unsafe_allow_html=True)

        app_df = pd.DataFrame(
            [
                ["Part size", fmt_pair_mm(part_w, part_h)],
                ["Required fit margin", fmt_pct(margin_pct)],
                ["Smallest feature", fmt_mm(feature_mm, 2)],
                ["Required pixels on feature", f"{req_px} px"],
                ["Preferred distance", fmt_mm(preferred_distance, 0)],
                ["Sensor preference", require_color],
            ],
            columns=["Parameter", "Value"],
        )
        st.dataframe(app_df, width="stretch", hide_index=True, height=245)

        st.markdown("##### Engineering verdict")
        st.write(f"- FOV available: **{fmt_pair_mm(current_eval['fov_x'], current_eval['fov_y'])}**")
        st.write(f"- Part fit margin: **{fmt_pct(current_eval['fit_margin_pct'])}**")
        st.write(f"- Feature size on sensor: **{current_eval['px_on_feature']:.2f} px**")
        st.write(f"- Minimum feature for 3 px: **{fmt_mm(current_eval['min_feature_3px'], 3)}**")
        st.write(f"- Minimum feature for 5 px: **{fmt_mm(current_eval['min_feature_5px'], 3)}**")

        if st.button("➕ Log overview decision"):
            log_calculation(
                "Overview",
                {
                    "camera": camera_name,
                    "distance_mm": preferred_distance,
                    "part_w_mm": part_w,
                    "part_h_mm": part_h,
                    "feature_mm": feature_mm,
                    "req_px": req_px,
                    "fit_margin_pct": round(current_eval["fit_margin_pct"], 2),
                    "detect_margin_px": round(current_eval["detect_margin_px"], 2),
                    "verdict": current_eval["verdict"],
                },
            )
            st.success("Overview logged.")
        st.markdown('</div>', unsafe_allow_html=True)

    with right:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown('<div class="panel-title">Recommended cameras for this application</div>', unsafe_allow_html=True)
        if recommendation_df.empty:
            st.warning("No models match the current sensor filter.")
        else:
            st.dataframe(
                recommendation_df.drop(columns=["Score"]),
                width="stretch",
                hide_index=True,
                height=300,
            )
            top_model = recommendation_df.iloc[0]["Model"]
            st.caption(f"Top ranked model for the current inputs: {top_model}")
        st.markdown('</div>', unsafe_allow_html=True)

    extra_left, extra_right = st.columns([1, 1], gap="large")
    with extra_left:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown('<div class="panel-title">Distance sweep</div>', unsafe_allow_html=True)
        sweep_fig = build_distance_sweep_figure(cam, part_w, part_h, feature_mm, req_px, margin_pct, preferred_distance)
        st.plotly_chart(sweep_fig, width="stretch")
        st.markdown('</div>', unsafe_allow_html=True)

    with extra_right:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown('<div class="panel-title">Selected camera quick specs</div>', unsafe_allow_html=True)
        quick_specs = pd.DataFrame(
            [
                ["Model", camera_name],
                ["Type", cam["type"]],
                ["Sensor", cam["sensor"]],
                ["Illumination", cam["illumination"]],
                ["Lighting", cam["lighting"]],
                ["Focus", cam["focus"]],
                ["Programs", cam["programs"]],
                ["Network", cam["network"]],
                ["Transfer", cam["transfer"]],
                ["IP rating", cam["ip_rating"]],
                ["Weight", cam["weight"]],
            ],
            columns=["Parameter", "Value"],
        )
        st.dataframe(quick_specs, width="stretch", hide_index=True, height=360)
        st.markdown('</div>', unsafe_allow_html=True)


# ============================================================
# TAB 2 - APPLICATION SIZING
# ============================================================
with sizing_tab:
    left, right = st.columns([1, 1.2], gap="large")

    with left:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown('<div class="panel-title">Current setup checks</div>', unsafe_allow_html=True)

        c1, c2 = st.columns(2)
        with c1:
            summary_card("Required FOV", fmt_pair_mm(current_eval['required_fov_x'], current_eval['required_fov_y']))
            summary_card("Actual FOV", fmt_pair_mm(current_eval['fov_x'], current_eval['fov_y']))
        with c2:
            summary_card("Feature px", f"{current_eval['px_on_feature']:.2f} px", f"Threshold {req_px} px")
            summary_card("Fit margin", fmt_pct(current_eval['fit_margin_pct']))

        fit_status = "Pass" if current_eval["fit_ok"] else "Fail"
        det_status = "Pass" if current_eval["detect_ok"] else "Fail"
        status_df = pd.DataFrame(
            [
                ["Part fits FOV", fit_status],
                ["Feature detectable", det_status],
                ["Recommended distance range", f"{range_info['min']} to {range_info['max']} mm" if range_info['valid'] else "No full pass range"],
                ["Best working distance", f"{range_info['best']} mm" if range_info['valid'] else "—"],
            ],
            columns=["Check", "Result"],
        )
        st.dataframe(status_df, width="stretch", hide_index=True, height=180)
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown('<div class="panel-title">Suggested engineering actions</div>', unsafe_allow_html=True)
        actions = []
        if not current_eval["fit_ok"]:
            actions.append("Increase FOV by selecting a wider model or increasing mounting distance.")
        if current_eval["fit_ok"] and not current_eval["detect_ok"]:
            actions.append("Reduce distance or move to a narrower field-of-view model to increase pixels on the feature.")
        if current_eval["detect_ok"] and current_eval["fit_margin_pct"] < 10:
            actions.append("Fit margin is low. Add more distance or use a slightly wider model for installation tolerance.")
        if current_eval["detect_ok"] and current_eval["px_on_feature"] < 5:
            actions.append("Detection is acceptable, but 5 px or more is better for robust production conditions.")
        if not actions:
            actions.append("The current setup is solid. Validate lighting, contrast, and mechanical tolerance on the real machine.")
        for item in actions:
            st.write(f"- {item}")
        st.markdown('</div>', unsafe_allow_html=True)

    with right:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown('<div class="panel-title">All-model ranking for current part</div>', unsafe_allow_html=True)
        if recommendation_df.empty:
            st.info("No recommendations available.")
        else:
            st.dataframe(recommendation_df, width="stretch", hide_index=True, height=420)
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown('<div class="panel-title">Detection threshold guide</div>', unsafe_allow_html=True)
        threshold_df = pd.DataFrame(
            {
                "Inspection type": ["Presence / absence", "Basic position", "Reliable detection", "Robust edge / contour", "OCR / small detail"],
                "Typical threshold": ["1–2 px", "2–3 px", "3 px", "5 px", "8–10 px"],
            }
        )
        st.dataframe(threshold_df, width="stretch", hide_index=True, height=215)
        st.markdown('</div>', unsafe_allow_html=True)


# ============================================================
# TAB 3 - FOV & VISUALS
# ============================================================
with visuals_tab:
    view_style = st.radio(
        "View style",
        ["3D (camera, cone, part)", "2D scaled drawing"],
        horizontal=True,
        key="visuals_style",
    )
    top_left, top_right = st.columns([1, 1], gap="large")
    with top_left:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        if view_style.startswith("3D"):
            st.markdown('<div class="panel-title">3D top view: camera, FOV cone, part and ROI</div>', unsafe_allow_html=True)
            st.plotly_chart(build_top_view_3d_figure(current_eval, part_w, part_h, roi_w, roi_h), width="stretch", key="top_view_3d")
            st.caption("Navy = full FOV and camera, grey slab = part, dashed = ROI. Distance axis is compressed for readability; labels show true mm. Drag to rotate.")
        else:
            st.markdown('<div class="panel-title">Scaled top view: full FOV, part, and ROI</div>', unsafe_allow_html=True)
            overlay_fig = build_fov_overlay_figure(current_eval, part_w, part_h, roi_w, roi_h)
            st.plotly_chart(overlay_fig, width="stretch")
            st.caption("Navy outline = full FOV, grey = part envelope, grey dashed = ROI.")
        st.markdown('</div>', unsafe_allow_html=True)

    with top_right:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        if view_style.startswith("3D"):
            st.markdown('<div class="panel-title">3D side view: mounting distance and viewing cone</div>', unsafe_allow_html=True)
            st.plotly_chart(build_side_view_3d_figure(cam, current_eval, part_w, part_h), width="stretch", key="side_view_3d")
            st.caption("Camera on the left, viewing cone to the part plane on the right. Drag to rotate; distance values are true mm, axis compressed.")
        else:
            st.markdown('<div class="panel-title">Side view installation sketch</div>', unsafe_allow_html=True)
            side_fig = build_side_view_figure(cam, current_eval, part_w)
            st.plotly_chart(side_fig, width="stretch")
            st.caption("Simple installation drawing showing mounting distance and viewing cone.")
        st.markdown('</div>', unsafe_allow_html=True)

    bottom_left, bottom_right = st.columns([1, 1], gap="large")
    with bottom_left:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown('<div class="panel-title">ROI metrics</div>', unsafe_allow_html=True)
        roi_df = pd.DataFrame(
            [
                ["ROI size", fmt_pair_mm(roi_w, roi_h)],
                ["ROI width in pixels", f"{roi_w * current_eval['pxpm_h']:.0f} px"],
                ["ROI height in pixels", f"{roi_h * current_eval['pxpm_v']:.0f} px"],
                ["ROI coverage of full FOV", fmt_pct((roi_w * roi_h) / (current_eval['fov_x'] * current_eval['fov_y']) * 100)],
            ],
            columns=["Metric", "Value"],
        )
        st.dataframe(roi_df, width="stretch", hide_index=True, height=175)
        st.markdown('</div>', unsafe_allow_html=True)

    with bottom_right:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown('<div class="panel-title">Resolution limits at this distance</div>', unsafe_allow_html=True)
        lim_df = pd.DataFrame(
            {
                "Threshold": ["1 px", "3 px", "5 px", "8 px", "10 px"],
                "Minimum feature (H)": [
                    fmt_mm(current_eval['min_feature_1px'], 3),
                    fmt_mm(current_eval['min_feature_3px'], 3),
                    fmt_mm(current_eval['min_feature_5px'], 3),
                    fmt_mm(current_eval['mmpp_h'] * 8, 3),
                    fmt_mm(current_eval['mmpp_h'] * 10, 3),
                ],
            }
        )
        st.dataframe(lim_df, width="stretch", hide_index=True, height=215)
        st.markdown('</div>', unsafe_allow_html=True)


# ============================================================
# TAB 4 - COMPARE MODELS
# ============================================================
with compare_tab:
    c1, c2, c3 = st.columns([1, 1, 1], gap="large")
    with c1:
        cam_a_name = st.selectbox("Camera A", list(cameras.keys()), index=list(cameras.keys()).index(camera_name))
    with c2:
        default_b = 0 if camera_name != list(cameras.keys())[0] else 1
        cam_b_name = st.selectbox("Camera B", list(cameras.keys()), index=default_b)
    with c3:
        mode = st.radio("Comparison mode", ["At same distance", "At target FOV width"], horizontal=False)

    cam_a = oriented_cam(cameras[cam_a_name], rotation90)
    cam_b = oriented_cam(cameras[cam_b_name], rotation90)

    if mode == "At same distance":
        cmp_min = int(max(cam_a["min_dist"], cam_b["min_dist"]))
        cmp_max = int(min(cam_a["max_dist"], cam_b["max_dist"]))
        if cmp_min > cmp_max:
            st.warning("These two models do not share a common valid installation distance range.")
            cmp_distance = max(cam_a["min_dist"], cam_b["min_dist"])
        else:
            cmp_distance = st.slider("Comparison distance (mm)", cmp_min, cmp_max, int(clamp(preferred_distance, cmp_min, cmp_max)), step=10)
        res_a = evaluate_application(cam_a, cmp_distance, part_w, part_h, feature_mm, req_px, margin_pct)
        res_b = evaluate_application(cam_b, cmp_distance, part_w, part_h, feature_mm, req_px, margin_pct)
    else:
        target_fov_x = st.number_input("Target FOV width (mm)", min_value=1.0, value=part_w * (1 + margin_pct / 100.0), step=1.0)
        _raw_dist_a = dist_from_fov(target_fov_x, cam_a)
        _raw_dist_b = dist_from_fov(target_fov_x, cam_b)
        dist_a = clamp(_raw_dist_a, cam_a["min_dist"], cam_a["max_dist"])
        dist_b = clamp(_raw_dist_b, cam_b["min_dist"], cam_b["max_dist"])
        for _cmp_name, _raw_d, _camx, _used_d in ((cam_a_name, _raw_dist_a, cam_a, dist_a), (cam_b_name, _raw_dist_b, cam_b, dist_b)):
            if not (_camx["min_dist"] <= _raw_d <= _camx["max_dist"]):
                st.warning(f"Target FOV width {target_fov_x:.0f} mm is not attainable for {_cmp_name} (needs {_raw_d:.0f} mm); showing closest FOV at {_used_d:.0f} mm.")
        res_a = evaluate_application(cam_a, dist_a, part_w, part_h, feature_mm, req_px, margin_pct)
        res_b = evaluate_application(cam_b, dist_b, part_w, part_h, feature_mm, req_px, margin_pct)

    left, right = st.columns(2, gap="large")
    for col, name, camx, resx in [(left, cam_a_name, cam_a, res_a), (right, cam_b_name, cam_b, res_b)]:
        with col:
            st.markdown('<div class="panel">', unsafe_allow_html=True)
            st.markdown(f'<div class="panel-title">{name}</div>', unsafe_allow_html=True)
            top1, top2 = st.columns(2)
            with top1:
                summary_card("Distance", fmt_mm(resx['distance'], 0))
                summary_card("FOV", fmt_pair_mm(resx['fov_x'], resx['fov_y']))
            with top2:
                summary_card("Resolution", fmt_mm_px(resx['mmpp_h']))
                summary_card("Feature px", f"{resx['px_on_feature']:.2f} px")
            compare_df = pd.DataFrame(
                [
                    ["Type", camx["type"]],
                    ["Orientation", camera_orientation],
                    ["Sensor", "Colour" if camx["color"] else "Monochrome"],
                    ["Illumination", camx["illumination"]],
                    ["Fit margin", fmt_pct(resx["fit_margin_pct"])],
                    ["Detection margin", f"{resx['detect_margin_px']:.2f} px"],
                    ["Min feature @ 3 px", fmt_mm(resx['min_feature_3px'], 3)],
                ],
                columns=["Parameter", "Value"],
            )
            st.dataframe(compare_df, width="stretch", hide_index=True, height=220)
            st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.markdown('<div class="panel-title">Comparison chart</div>', unsafe_allow_html=True)
    cmp_fig = go.Figure()
    metrics = ["FOV width (mm)", "FOV height (mm)", "Feature px", "Fit margin (%)"]
    cmp_fig.add_trace(go.Bar(name=cam_a_name, x=metrics, y=[res_a['fov_x'], res_a['fov_y'], res_a['px_on_feature'], res_a['fit_margin_pct']], marker_color="#152738"))
    cmp_fig.add_trace(go.Bar(name=cam_b_name, x=metrics, y=[res_b['fov_x'], res_b['fov_y'], res_b['px_on_feature'], res_b['fit_margin_pct']], marker_color="#7a8b99"))
    cmp_fig.update_layout(height=320, barmode="group", paper_bgcolor="white", plot_bgcolor="white", margin=dict(l=20, r=20, t=10, b=20), legend=dict(orientation="h", y=1.05, x=0))
    st.plotly_chart(cmp_fig, width="stretch")
    st.markdown('</div>', unsafe_allow_html=True)


# ============================================================
# ============================================================
# TAB 5A - ADVANCED SELECTOR
# ============================================================
with selector_tab:
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.markdown('<div class="panel-title">Advanced camera selector — find the camera by part, FOV, or distance</div>', unsafe_allow_html=True)
    st.caption(
        "Part size, feature, required pixels and margin come from the sidebar. "
        "Use a filter, sort the table, then apply the top camera — the sidebar selection and distance update and the whole app recalculates."
    )

    selector_mode = st.radio(
        "Select cameras by",
        ["Part & feature (best fit + detection)", "Target FOV", "Fixed mounting distance"],
        horizontal=True,
        key="selector_mode",
    )
    selector_sensor = st.radio(
        "Sensor",
        ["Any", "Colour only", "Monochrome only"],
        horizontal=True,
        key="selector_sensor",
    )

    def _selector_sensor_ok(c) -> bool:
        if selector_sensor == "Colour only":
            return bool(c["color"])
        if selector_sensor == "Monochrome only":
            return not c["color"]
        return True

    _sel_top = None  # (model, distance_mm, short_reason)

    if selector_mode.startswith("Part"):
        _rows = []
        for _name, _c in cameras.items():
            if not _selector_sensor_ok(_c):
                continue
            _orient, _rng, _ev_best, _oc = best_orientation_result(_c, part_w, part_h, feature_mm, req_px, margin_pct)
            _ev_cur = evaluate_application(_oc, clamp(preferred_distance, _oc["min_dist"], _oc["max_dist"]), part_w, part_h, feature_mm, req_px, margin_pct)
            _ev_cur_verdict = _ev_cur["verdict"].upper() if (_oc["min_dist"] <= preferred_distance <= _oc["max_dist"]) else "OUT OF RANGE"
            _rows.append({
                "Model": _name,
                "Type": _c["type"],
                "Orientation": _orient,
                "Full-pass range": f"{_rng['min']} to {_rng['max']} mm" if _rng["valid"] else "No full pass",
                "Best distance (mm)": int(_ev_best["distance"]),
                "Verdict @ best": _ev_best["verdict"].upper(),
                "FOV @ best (mm)": fmt_pair_mm(_ev_best["fov_x"], _ev_best["fov_y"]),
                "Feature px @ best": round(_ev_best["px_on_feature"], 2),
                "Fit margin @ best (%)": round(_ev_best["fit_margin_pct"], 1),
                "Verdict @ current distance": _ev_cur_verdict,
                "_tier": 0 if _rng["valid"] else (1 if _ev_best["fit_ok"] else 2),
                "_fullpass": bool(_rng["valid"]),
                "_fov_w": _ev_best["fov_x"],
                "_fit_ok": bool(_ev_best["fit_ok"]),
            })
        _sel_df = pd.DataFrame(_rows)
        _only_full = st.checkbox("Only cameras with a full-pass distance range", key="selector_only_fullpass")
        _only_current = st.checkbox("Only cameras that already pass at the current distance", key="selector_only_current")
        _sort_by = st.selectbox(
            "Sort by",
            ["Recommended (full-pass first, then feature px)", "Most pixels on feature", "Largest FOV at best distance", "Smallest FOV that fits", "Shortest best distance"],
            key="selector_sort",
        )
        if not _sel_df.empty:
            if _only_full:
                _sel_df = _sel_df[_sel_df["_fullpass"]]
            if _only_current:
                _sel_df = _sel_df[_sel_df["Verdict @ current distance"] == "OK"]
            _verdict_rank = {"OK": 0, "MARGINAL": 1, "FAIL": 2}
            _sel_df = _sel_df.assign(_vr=_sel_df["Verdict @ best"].map(_verdict_rank).fillna(2))
            if _sort_by.startswith("Most"):
                _sel_df = _sel_df.sort_values(["_tier", "Feature px @ best"], ascending=[True, False])
            elif _sort_by.startswith("Largest"):
                _sel_df = _sel_df.sort_values(["_tier", "_fov_w"], ascending=[True, False])
            elif _sort_by.startswith("Smallest"):
                _sel_df = _sel_df[_sel_df["_fit_ok"]].sort_values(["_tier", "_fov_w"], ascending=[True, True])
            elif _sort_by.startswith("Shortest"):
                _sel_df = _sel_df.sort_values(["_tier", "Best distance (mm)"], ascending=[True, True])
            else:
                _sel_df = _sel_df.sort_values(["_tier", "Feature px @ best"], ascending=[True, False])
            _sel_df = _sel_df.reset_index(drop=True)

        if _sel_df.empty:
            st.warning("No camera matches these filters. Loosen the filters or change part/feature inputs in the sidebar.")
        else:
            st.dataframe(
                _sel_df.drop(columns=[c for c in _sel_df.columns if c.startswith("_")]),
                width="stretch", hide_index=True, height=420,
            )
            _top = _sel_df.iloc[0]
            if bool(_top["_fullpass"]):
                _top_reason = f"full-pass range {_top['Full-pass range']}, {_top['Feature px @ best']} px on the feature at best distance (part fits incl. margin)"
            elif bool(_top["_fit_ok"]):
                _top_reason = f"closest fit (no full pass): part fits incl. margin at {int(_top['Best distance (mm)'])} mm with {_top['Feature px @ best']} px (need {req_px} px)"
            else:
                _top_reason = f"no camera fits this part with margin — largest FOV at {int(_top['Best distance (mm)'])} mm still too small; reduce part/margin or feature requirement"
            if str(_top["Orientation"]).startswith("90"):
                _top_reason += "; rotated 90° (HxW) fits this part better"
            _sel_top = (str(_top["Model"]), float(_top["Best distance (mm)"]), _top_reason, str(_top["Orientation"]))

    elif selector_mode.startswith("Target"):
        _tw_col, _th_col = st.columns(2, gap="large")
        with _tw_col:
            target_fov_w = st.number_input("Target FOV width (mm)", min_value=1.0, value=float(round(current_eval["fov_x"])), step=1.0, key="selector_target_w")
        with _th_col:
            target_fov_h = st.number_input("Target FOV height (mm)", min_value=1.0, value=float(round(current_eval["fov_y"])), step=1.0, key="selector_target_h")
        _only_attainable = st.checkbox("Only cameras that can reach this FOV within their distance range", value=True, key="selector_target_attainable")
        _rows = []
        for _name, _c in cameras.items():
            if not _selector_sensor_ok(_c):
                continue
            _best_target = None
            for _label, _rot in (("0° (WxH)", False), ("90° rotated (HxW)", True)):
                _oc = oriented_cam(_c, _rot)
                # Ciljni FOV mora pokriti OBJE osi: potrebna razdalja je vecja od obeh inverzij.
                _inv_w = dist_from_fov_axis(target_fov_w, _oc["min_fov_x"], _oc["max_fov_x"], _oc["min_dist"], _oc["max_dist"])
                _inv_h = dist_from_fov_axis(target_fov_h, _oc["min_fov_y"], _oc["max_fov_y"], _oc["min_dist"], _oc["max_dist"])
                _d_req = max(_inv_w, _inv_h)
                # Zaokrozi navzgor na nastavljivo vrednost drsnika (korak 10 od min_dist),
                # da apply ne spremeni verdict-a.
                _d_grid = int(_oc["min_dist"] + math.ceil(max(0.0, _d_req - _oc["min_dist"]) / 10) * 10)
                _att_try = _d_grid <= _oc["max_dist"]
                _ev_try = evaluate_application(_oc, clamp(_d_grid, _oc["min_dist"], _oc["max_dist"]), part_w, part_h, feature_mm, req_px, margin_pct)
                _err_try = (abs(_ev_try["fov_x"] - target_fov_w) / target_fov_w + abs(_ev_try["fov_y"] - target_fov_h) / target_fov_h) * 50
                _key_try = (0 if _att_try else 1, _err_try, -_ev_try["px_on_feature"])
                if _best_target is None or _key_try < _best_target[0]:
                    _best_target = (_key_try, _label, _d_grid, _att_try, _ev_try, _err_try)
            _, _orient, _d_raw, _attainable, _ev, _err = _best_target
            _rows.append({
                "Model": _name,
                "Type": _c["type"],
                "Orientation": _orient,
                "Required distance (mm)": int(round(_d_raw)),
                "Attainable": "Yes" if _attainable else "No",
                "FOV at distance (mm)": fmt_pair_mm(_ev["fov_x"], _ev["fov_y"]),
                "FOV match error (%)": round(_err, 1),
                "Feature px": round(_ev["px_on_feature"], 2),
                "Verdict (part/feature)": _ev["verdict"].upper(),
                "_err": _err,
                "_attainable": bool(_attainable),
            })
        _sel_df = pd.DataFrame(_rows)
        if _only_attainable and not _sel_df.empty:
            _sel_df = _sel_df[_sel_df["_attainable"]]
        if _sel_df.empty:
            st.warning("No camera can reach this target FOV within its mounting-distance range. Try a smaller or larger FOV.")
        else:
            _sel_df = _sel_df.sort_values(["_attainable", "_err", "Feature px"], ascending=[False, True, False]).reset_index(drop=True)
            st.dataframe(
                _sel_df.drop(columns=[c for c in _sel_df.columns if c.startswith("_")]),
                width="stretch", hide_index=True, height=420,
            )
            _top = _sel_df.iloc[0]
            if bool(_top["_attainable"]):
                _sel_top = (str(_top["Model"]), float(_top["Required distance (mm)"]),
                            f"covers the target FOV at {_top['Required distance (mm)']} mm (match error {_top['FOV match error (%)']}%, verdict for this part {_top['Verdict (part/feature)']})",
                            str(_top["Orientation"]))

    else:  # Fixed mounting distance
        fixed_dist = st.number_input(
            "Mounting distance (mm)", min_value=10.0, max_value=5000.0,
            value=float(preferred_distance), step=10.0, key="selector_fixed_distance",
        )
        _rows = []
        for _name, _c in cameras.items():
            if not _selector_sensor_ok(_c):
                continue
            _in_range = _c["min_dist"] <= fixed_dist <= _c["max_dist"]
            _eval_dist = slider_grid_distance(fixed_dist, _c)
            _best_fixed = None
            for _label, _rot in (("0° (WxH)", False), ("90° rotated (HxW)", True)):
                _oc = oriented_cam(_c, _rot)
                _ev_try = evaluate_application(_oc, _eval_dist, part_w, part_h, feature_mm, req_px, margin_pct)
                _verdict_try = _ev_try["verdict"].upper() if _in_range else "OUT OF RANGE"
                _rank_try = {"OK": 0, "MARGINAL": 1, "FAIL": 2}.get(_verdict_try, 3)
                _key_try = (_rank_try, 0 if _ev_try["fit_ok"] else 1, -_ev_try["px_on_feature"], -_ev_try["fit_margin_pct"])
                if _best_fixed is None or _key_try < _best_fixed[0]:
                    _best_fixed = (_key_try, _label, _ev_try, _verdict_try, _rank_try)
            _, _orient, _ev, _verdict, _rank = _best_fixed
            _rows.append({
                "Model": _name,
                "Type": _c["type"],
                "Orientation": _orient,
                "Distance range": f"{_c['min_dist']} to {_c['max_dist']} mm",
                "Evaluated distance (mm)": int(_eval_dist),
                "In range": "Yes" if _in_range else "No",
                "FOV at distance (mm)": fmt_pair_mm(_ev["fov_x"], _ev["fov_y"]),
                "Feature px": round(_ev["px_on_feature"], 2),
                "Fit margin (%)": round(_ev["fit_margin_pct"], 1),
                "Verdict": _verdict,
                "_rank": _rank,
                "_fit_rank": 0 if (_in_range and _ev["fit_ok"]) else 1,
                "_in_range": bool(_in_range),
            })
        _sel_df = pd.DataFrame(_rows)
        if _sel_df.empty:
            st.warning("No cameras match the sensor filter.")
        else:
            _sel_df = _sel_df.sort_values(["_fit_rank", "_rank", "Feature px"], ascending=[True, True, False]).reset_index(drop=True)
            st.dataframe(
                _sel_df.drop(columns=[c for c in _sel_df.columns if c.startswith("_")]),
                width="stretch", hide_index=True, height=420,
            )
            _top = _sel_df.iloc[0]
            if bool(_top["_in_range"]):
                _sel_top = (str(_top["Model"]), float(_top["Evaluated distance (mm)"]),
                            f"verdict {_top['Verdict']} at {int(_top['Evaluated distance (mm)'])} mm ({_top['Feature px']} px on the feature)",
                            str(_top["Orientation"]))

    if _sel_top is not None:
        st.write(f"**Top pick: {_sel_top[0]}** — {_sel_top[2]}.")
        _sel_orient = _sel_top[3] if len(_sel_top) > 3 else None
        _sel_orient_note = " rotated 90° (HxW)" if (_sel_orient or "").startswith("90") else ""
        st.button(
            f"Use {_sel_top[0]} at {int(_sel_top[1])} mm{_sel_orient_note}",
            on_click=_apply_camera_and_distance,
            args=(_sel_top[0], _sel_top[1], _sel_orient),
            key="apply_selector_top",
        )
    st.markdown('</div>', unsafe_allow_html=True)


# ============================================================
# TAB 5B - SETUP GUIDE (step by step)
# ============================================================
with guide_tab:
    _step_titles = [
        "Part & feature",
        "Fit check (does the part fit the FOV?)",
        "Detection check (pixels on the feature)",
        "Camera & mounting distance",
        "Verify & export",
    ]
    _step = int(st.session_state.setup_step)
    _diag_guide = camera_diagnosis(cam, part_w, part_h, feature_mm, req_px, margin_pct, preferred_distance)

    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.markdown(f'<div class="panel-title">Setup guide — step {_step} of 5: {_step_titles[_step - 1]}</div>', unsafe_allow_html=True)
    st.progress(_step / 5)

    if _step == 1:
        st.write("These values come from the sidebar — adjust them there, then continue.")
        st.dataframe(pd.DataFrame([
            ["Part size", fmt_pair_mm(part_w, part_h)],
            ["Smallest feature", fmt_mm(feature_mm, 2)],
            ["Required pixels on feature", f"{req_px} px"],
            ["Fit margin", fmt_pct(margin_pct)],
        ], columns=["Input", "Value"]), width="stretch", hide_index=True, height=175)
        st.caption("Tip: measure the smallest detail that must be detected reliably — not the nominal size.")
    elif _step == 2:
        st.write(f"- Required FOV (part + margin): **{fmt_pair_mm(current_eval['required_fov_x'], current_eval['required_fov_y'])}**")
        st.write(f"- Available FOV at {fmt_mm(preferred_distance, 0)}: **{fmt_pair_mm(current_eval['fov_x'], current_eval['fov_y'])}**")
        st.write(f"- Fit margin now: **{fmt_pct(current_eval['fit_margin_pct'])}** — {'fits' if current_eval['fit_ok'] else 'does NOT fit'}")
        if _diag_guide["first_fit"] is not None:
            st.write(f"- Closest distance where the part fits with this camera: **{_diag_guide['first_fit']['distance']} mm**")
        else:
            st.write("- This camera can never fit the part (even at maximum distance) — step 4 recommends alternatives.")
    elif _step == 3:
        st.write(
            f"The feature is **{current_eval['px_on_feature']:.2f} px** at {fmt_mm(preferred_distance, 0)} "
            f"(required {req_px} px) — {'detection OK' if current_eval['detect_ok'] else 'NOT enough'}."
        )
        st.dataframe(pd.DataFrame({
            "Threshold": ["1 px", "3 px", "5 px", "8 px", "10 px"],
            "Minimum feature at this distance": [
                fmt_mm(current_eval["min_feature_1px"], 3), fmt_mm(current_eval["min_feature_3px"], 3),
                fmt_mm(current_eval["min_feature_5px"], 3), fmt_mm(current_eval["mmpp_h"] * 8, 3),
                fmt_mm(current_eval["mmpp_h"] * 10, 3),
            ],
        }), width="stretch", hide_index=True, height=215)
        st.caption("Rule of thumb: 3 px minimum, 5 px safer, 8–10 px for OCR / fine detail. Moving closer or a narrower-FOV camera increases px.")
    elif _step == 4:
        if range_info["valid"]:
            st.write(
                f"For **{camera_name}** the full-pass range is **{range_info['min']} to {range_info['max']} mm** "
                f"(best {range_info['best']} mm)."
            )
            if not (range_info["min"] <= preferred_distance <= range_info["max"]):
                st.button(
                    f"Use best distance {range_info['best']} mm for {camera_name}",
                    on_click=_apply_camera_and_distance,
                    args=(camera_name, float(range_info["best"]), camera_orientation),
                    key="apply_guide_best_distance",
                )
        else:
            st.write(f"**{camera_name}** has no full-pass distance range for this part/feature.")
            for _issue in _diag_guide["issues"]:
                st.write(f"- ✕ {_issue}")
        if not recommendation_df.empty:
            _guide_rec = recommendation_df[recommendation_df["Recommendation"] == "Recommended"]
            _guide_candidates = _guide_rec if not _guide_rec.empty else recommendation_df
            _guide_diff = _guide_candidates[_guide_candidates["Model"] != camera_name]
            if not _guide_diff.empty:
                _g_model = str(_guide_diff.iloc[0]["Model"])
                _g_orient, _g_rng, _g_ev, _g_ocam = best_orientation_result(cameras[_g_model], part_w, part_h, feature_mm, req_px, margin_pct)
                _g_dist = int(_g_ev["distance"])
                _g_orient_note = " rotated 90° (HxW)" if _g_orient.startswith("90") else ""
                if _g_rng["valid"]:
                    st.write(f"- Recommended alternative: **{_g_model}** ({cameras[_g_model]['type']}{_g_orient_note}) at {_g_dist} mm (full-pass, part fits with margin).")
                elif _g_ev["fit_ok"]:
                    st.write(f"- Closest compromise: **{_g_model}** ({cameras[_g_model]['type']}{_g_orient_note}) at {_g_dist} mm — part fits there but feature is only {_g_ev['px_on_feature']:.2f} px (need {req_px} px).")
                else:
                    st.write(f"- No camera fits this part with margin; closest is **{_g_model}**{_g_orient_note} at {_g_dist} mm (fit margin {_g_ev['fit_margin_pct']:.1f}%, part still outside FOV).")
                st.button(
                    f"Use {_g_model} at {_g_dist} mm{_g_orient_note}",
                    on_click=_apply_camera_and_distance,
                    args=(_g_model, float(_g_dist), _g_orient),
                    key="apply_guide_alt_camera",
                )
    else:
        _checks = [
            ["Part fits FOV at current distance", "PASS" if current_eval["fit_ok"] else "FAIL"],
            ["Feature pixels >= required", "PASS" if current_eval["detect_ok"] else "FAIL"],
            ["Full-pass distance range exists", "PASS" if range_info["valid"] else "FAIL"],
            ["Current distance inside full-pass range", "PASS" if (range_info["valid"] and range_info["min"] <= preferred_distance <= range_info["max"]) else "FAIL"],
        ]
        st.dataframe(pd.DataFrame(_checks, columns=["Check", "Status"]), width="stretch", hide_index=True, height=175)
        if all(s == "PASS" for _, s in _checks):
            st.success("All checks pass — generate the PDF report in the Reports & Export tab.")
        else:
            st.write("Not all checks pass yet — go back to step 4 and apply the recommended camera/distance, then re-check here.")

    _nav_prev, _nav_next, _nav_spacer = st.columns([1, 1, 4])
    with _nav_prev:
        if st.button("← Back", key="guide_back", disabled=_step <= 1):
            st.session_state.setup_step = _step - 1
            st.rerun()
    with _nav_next:
        if st.button("Next →", key="guide_next", disabled=_step >= 5):
            st.session_state.setup_step = _step + 1
            st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)



# TAB 5 - FULL TECHNICAL SPECS
# ============================================================
with specs_tab:
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.markdown('<div class="panel-title">Full comparison table</div>', unsafe_allow_html=True)
    differences_only = st.checkbox("Show only rows that differ between models", value=False)
    render_specs_html(specs_df, differences_only=differences_only)
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.markdown('<div class="panel-title">Footnotes</div>', unsafe_allow_html=True)
    for note in iv4_specs["footnotes"]:
        st.write(f"- {note}")
    st.markdown('</div>', unsafe_allow_html=True)


# ============================================================
# TAB 6 - REPORTS & EXPORT
# ============================================================
with reports_tab:
    rep_left, rep_right = st.columns([1, 1], gap="large")

    with rep_left:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown('<div class="panel-title">Generate engineering PDF report</div>', unsafe_allow_html=True)
        extra_notes = st.text_area("Additional notes", height=110, value="")

        recommended_range_text = (
            f"{range_info['min']} to {range_info['max']} mm" if range_info["valid"] else "No full pass range"
        )

        report_payload = {
            "created": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "project": project_name,
            "engineer": engineer_name,
            "camera": camera_name,
            "distance": int(preferred_distance),
            "fov": fmt_pair_mm(current_eval["fov_x"], current_eval["fov_y"]),
            "resolution": fmt_mm_px(current_eval["mmpp_h"]),
            "min_feature_3px": fmt_mm(current_eval["min_feature_3px"], 3),
            "verdict_text": verdict_title.replace("✅ ", "").replace("⚠️ ", "").replace("❌ ", ""),
            "application_lines": [
                f"Part size: {fmt_pair_mm(part_w, part_h)}",
                f"Smallest feature: {fmt_mm(feature_mm, 2)}",
                f"Required pixels on feature: {req_px} px",
                f"Required fit margin: {fmt_pct(margin_pct)}",
                f"Recommended range: {recommended_range_text}",
            ],
            "notes_lines": [
                f"Fit margin at selected distance: {fmt_pct(current_eval['fit_margin_pct'])}",
                f"Feature size on sensor: {current_eval['px_on_feature']:.2f} px",
                f"Detection margin: {current_eval['detect_margin_px']:.2f} px",
                f"ROI coverage: {fmt_pct(current_eval['roi_coverage_pct'])}",
            ] + ([extra_notes] if extra_notes.strip() else []),
        }

        # PDF se generira leni — sele ob kliku uporabnika (ROI #2).
        # Dokler se vhodi ne spremenijo, ostane shranjen v session_state.
        payload_fingerprint = repr(sorted(
            (k, v) for k, v in report_payload.items() if k != "created"
        ))
        if st.button("Generate PDF report", key="generate_pdf_report"):
            try:
                st.session_state["pdf_bytes"] = generate_pdf_report(report_payload)
                st.session_state["pdf_fingerprint"] = payload_fingerprint
            except Exception as exc:
                st.session_state.pop("pdf_bytes", None)
                st.session_state.pop("pdf_fingerprint", None)
                st.warning(f"PDF generation failed: {exc}")

        if st.session_state.get("pdf_bytes") and st.session_state.get("pdf_fingerprint") == payload_fingerprint:
            st.download_button(
                "Download PDF report",
                data=st.session_state["pdf_bytes"],
                file_name=f"IV4_Report_{camera_name}_{datetime.now().strftime('%Y%m%d_%H%M')}.pdf",
                mime="application/pdf",
            )
        else:
            st.caption("Klikni »Generate PDF report« za izdelavo PDF-ja. Ob spremembi vnosov se PDF ponovno ustvari šele na nov klik.")
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown('<div class="panel-title">Export current recommendation table</div>', unsafe_allow_html=True)
        if not recommendation_df.empty:
            st.download_button(
                "Download recommendations (.xlsx)",
                data=recommendations_to_xlsx(recommendation_df),
                file_name=f"IV4_Recommendations_{datetime.now().strftime('%Y%m%d_%H%M')}.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            )
            st.download_button(
                "Download recommendations (.csv)",
                data=recommendation_df.to_csv(index=False).encode("utf-8"),
                file_name=f"IV4_Recommendations_{datetime.now().strftime('%Y%m%d_%H%M')}.csv",
                mime="text/csv",
            )
        st.markdown('</div>', unsafe_allow_html=True)

    with rep_right:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown('<div class="panel-title">Session log</div>', unsafe_allow_html=True)
        history_count = len(st.session_state.history)
        if history_count == 0:
            st.info("No entries logged yet. Use the log buttons from the other tabs.")
        else:
            hist_df = pd.DataFrame(st.session_state.history)
            st.dataframe(hist_df, width="stretch", hide_index=True, height=380)
            st.download_button(
                "Download session log (.xlsx)",
                data=generate_excel_log(st.session_state.history),
                file_name=f"IV4_SessionLog_{datetime.now().strftime('%Y%m%d_%H%M')}.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            )
            st.download_button(
                "Download session log (.csv)",
                data=hist_df.to_csv(index=False).encode("utf-8"),
                file_name=f"IV4_SessionLog_{datetime.now().strftime('%Y%m%d_%H%M')}.csv",
                mime="text/csv",
            )
            if st.button("Clear session log"):
                st.session_state.history = []
                st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown('<div class="panel-title">Implementation note</div>', unsafe_allow_html=True)
        st.write("- This version is intentionally light and engineering-focused.")
        st.write("- The full specs table is now easier to compare and supports 'differences only'.")
        st.write("- The app now starts from the part and feature, then recommends a camera and working distance.")
        st.write("- You can later split this single file into modules once the layout is stable.")
        st.markdown('</div>', unsafe_allow_html=True)


# ============================================================
# FOOTER
# ============================================================
st.markdown(f"<div class='footer'>© {datetime.now().year} Dejan Rožič · Keyence IV4 Smart Camera Engineering Tool · Made for fast fit / detectability decisions</div>", unsafe_allow_html=True)
