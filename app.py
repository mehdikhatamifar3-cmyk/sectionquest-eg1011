
import base64
import math
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Tuple

import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle
import streamlit as st


st.set_page_config(
    page_title="SectionQuest",
    page_icon="ðŸ“",
    layout="wide",
    initial_sidebar_state="expanded",
)

APP_DIR = Path(__file__).resolve().parent
LOGO_PATH = APP_DIR / "assets" / "jcu_logo.png"
LOGO_B64 = base64.b64encode(LOGO_PATH.read_bytes()).decode("ascii")

st.markdown(
    """
    <style>
      :root {
        --sq-page: #ffffff;
        --sq-surface: #ffffff;
        --sq-sidebar: #eef2f6;
        --sq-text: #0f172a;
        --sq-muted: #475569;
        --sq-border: #cbd5e1;
        --sq-primary: #005ea8;
        --sq-primary-dark: #004578;
        --sq-focus: #f59e0b;
        --sq-info-bg: #e8f2ff;
        --sq-info-text: #0b4f79;
        --sq-success-bg: #ecfdf3;
        --sq-success-text: #14532d;
        --sq-warning-bg: #fff7e6;
        --sq-warning-text: #78350f;
        --sq-error-bg: #fff1f2;
        --sq-error-text: #881337;
      }

      /* Lock the application to a readable light palette, even when the
         computer, browser or Streamlit installation prefers a dark theme. */
      html, body, [data-testid="stAppViewContainer"], .stApp {
        color-scheme: light !important;
        background: var(--sq-page) !important;
        color: var(--sq-text) !important;
      }

      [data-testid="stAppViewContainer"] > .main,
      [data-testid="stMain"],
      .main {
        background: var(--sq-page) !important;
      }

      .block-container {
        max-width: 1450px;
        padding-top: 1.1rem;
        padding-bottom: 2.2rem;
      }

      /* Default body copy and headings. */
      .stApp p, .stApp li, .stApp label, .stApp span,
      .stApp h1, .stApp h2, .stApp h3, .stApp h4,
      .stApp h5, .stApp h6,
      [data-testid="stMarkdownContainer"],
      [data-testid="stCaptionContainer"] {
        color: var(--sq-text);
      }

      .stApp a {
        color: #005ea8 !important;
        text-decoration-color: #005ea8 !important;
      }

      .stApp a:hover {
        color: #004578 !important;
      }

      [data-testid="stSidebar"] {
        background: var(--sq-sidebar) !important;
        border-right: 1px solid var(--sq-border) !important;
      }

      [data-testid="stSidebar"] > div,
      [data-testid="stSidebar"] [data-testid="stVerticalBlock"] {
        background: transparent !important;
      }

      [data-testid="stSidebar"] .block-container {
        padding-top: 3.2rem;
      }

      [data-testid="stSidebar"] p,
      [data-testid="stSidebar"] label,
      [data-testid="stSidebar"] span,
      [data-testid="stSidebar"] h1,
      [data-testid="stSidebar"] h2,
      [data-testid="stSidebar"] h3,
      [data-testid="stSidebar"] h4 {
        color: var(--sq-text) !important;
      }

      header[data-testid="stHeader"] {
        background: rgba(255, 255, 255, 0.96) !important;
      }

      [data-testid="stToolbar"], [data-testid="stDecoration"] {
        color: var(--sq-text) !important;
      }

      #MainMenu, footer {
        visibility: hidden;
      }

      /* Form controls: do not inherit dark OS/browser colours. */
      div[data-baseweb="input"],
      div[data-baseweb="base-input"],
      div[data-baseweb="select"] > div,
      div[data-baseweb="textarea"],
      [data-testid="stNumberInput"] input,
      [data-testid="stTextInput"] input,
      [data-testid="stTextArea"] textarea,
      [data-testid="stDateInput"] input,
      [data-testid="stTimeInput"] input {
        background: #ffffff !important;
        color: var(--sq-text) !important;
        border-color: #94a3b8 !important;
        -webkit-text-fill-color: var(--sq-text) !important;
        opacity: 1 !important;
      }

      input::placeholder, textarea::placeholder {
        color: #64748b !important;
        opacity: 1 !important;
      }

      input:-webkit-autofill,
      input:-webkit-autofill:hover,
      input:-webkit-autofill:focus {
        -webkit-box-shadow: 0 0 0 1000px #ffffff inset !important;
        -webkit-text-fill-color: var(--sq-text) !important;
      }

      [data-testid="stNumberInput"] label,
      [data-testid="stTextInput"] label,
      [data-testid="stSelectbox"] label,
      [data-testid="stRadio"] label {
        color: var(--sq-text) !important;
        font-weight: 700;
      }

      [data-testid="stNumberInput"] button {
        background: #f1f5f9 !important;
        color: var(--sq-text) !important;
        border-color: #94a3b8 !important;
      }

      [data-testid="stNumberInput"] button svg,
      div[data-baseweb="select"] svg {
        fill: var(--sq-text) !important;
        color: var(--sq-text) !important;
      }

      /* Select menus are rendered in a portal outside the main app tree. */
      [data-baseweb="popover"],
      [data-baseweb="menu"],
      [role="listbox"],
      [role="option"] {
        background: #ffffff !important;
        color: var(--sq-text) !important;
      }

      [role="option"]:hover,
      [role="option"][aria-selected="true"] {
        background: #dbeafe !important;
        color: #0b3a66 !important;
      }

      [role="option"] span,
      [data-baseweb="popover"] span {
        color: inherit !important;
      }

      [data-testid="stRadio"] [role="radiogroup"] label {
        background: transparent !important;
        color: var(--sq-text) !important;
      }

      [data-testid="stRadio"] [role="radio"] {
        border-color: #64748b !important;
        background: #ffffff !important;
      }

      [data-testid="stRadio"] [role="radio"][aria-checked="true"] {
        border-color: var(--sq-primary) !important;
        background: var(--sq-primary) !important;
      }

      /* Tabs. */
      [data-baseweb="tab-list"] {
        background: #f8fafc !important;
        border-bottom: 1px solid var(--sq-border) !important;
      }

      button[data-baseweb="tab"] {
        background: transparent !important;
        color: #334155 !important;
      }

      button[data-baseweb="tab"] p,
      button[data-baseweb="tab"] span {
        color: inherit !important;
      }

      button[data-baseweb="tab"][aria-selected="true"] {
        color: var(--sq-primary-dark) !important;
        font-weight: 700 !important;
      }

      [data-baseweb="tab-highlight"] {
        background: var(--sq-primary) !important;
      }

      /* Buttons retain explicit contrast in all Streamlit themes. */
      .stButton > button,
      .stDownloadButton > button,
      button[kind="secondary"] {
        min-height: 2.45rem;
        border-radius: 8px !important;
        background: #ffffff !important;
        color: #0f3f67 !important;
        border: 1px solid #005ea8 !important;
        font-weight: 700 !important;
      }

      .stButton > button p,
      .stButton > button span,
      .stDownloadButton > button p,
      .stDownloadButton > button span {
        color: inherit !important;
      }

      .stButton > button:hover,
      .stDownloadButton > button:hover,
      button[kind="secondary"]:hover {
        background: #e8f2ff !important;
        color: #003f6b !important;
        border-color: #003f6b !important;
      }

      .stButton > button[kind="primary"],
      button[kind="primary"] {
        background: var(--sq-primary) !important;
        color: #ffffff !important;
        border: 1px solid var(--sq-primary) !important;
      }

      .stButton > button[kind="primary"]:hover,
      button[kind="primary"]:hover {
        background: var(--sq-primary-dark) !important;
        color: #ffffff !important;
        border-color: var(--sq-primary-dark) !important;
      }

      button:disabled, input:disabled,
      [aria-disabled="true"] {
        opacity: 1 !important;
      }

      button:disabled {
        background: #e2e8f0 !important;
        color: #475569 !important;
        border-color: #94a3b8 !important;
      }

      input:disabled {
        background: #f1f5f9 !important;
        color: #475569 !important;
        -webkit-text-fill-color: #475569 !important;
      }

      /* Visible keyboard focus independent of browser defaults. */
      button:focus-visible, input:focus-visible, textarea:focus-visible,
      [role="radio"]:focus-visible, [role="option"]:focus-visible,
      [data-baseweb="select"] > div:focus-within {
        outline: 3px solid var(--sq-focus) !important;
        outline-offset: 2px !important;
        box-shadow: none !important;
      }

      /* Streamlit status messages.  Text remains readable even if Streamlit
         changes the icon or message variant styling in a later release. */
      div[data-testid="stAlert"],
      div[role="alert"] {
        background: #f1f5f9 !important;
        color: var(--sq-text) !important;
        border: 1px solid #94a3b8 !important;
        border-left: 5px solid var(--sq-primary) !important;
        border-radius: 8px !important;
      }

      div[data-testid="stAlert"] p,
      div[data-testid="stAlert"] span,
      div[role="alert"] p,
      div[role="alert"] span {
        color: var(--sq-text) !important;
      }

      /* Mathematics and horizontal rules. */
      .katex, .katex *, .MathJax, .MathJax * {
        color: var(--sq-text) !important;
      }

      hr {
        border-color: var(--sq-border) !important;
      }

      /* App-specific layout and cards. */
      .app-header {
        display: grid;
        grid-template-columns: 230px 1fr 190px;
        gap: 24px;
        align-items: center;
        padding: 16px 10px 20px;
        background: var(--sq-surface);
      }

      .app-header-logo {
        display: flex;
        justify-content: center;
        align-items: center;
      }

      .app-header-logo img {
        width: 210px;
        max-height: 92px;
        object-fit: contain;
      }

      .app-header-title h1 {
        margin: 0;
        font-size: 34px;
        line-height: 1.05;
        color: var(--sq-text) !important;
      }

      .app-header-title p {
        margin: 7px 0 0;
        color: #334155 !important;
        line-height: 1.45;
        font-size: 15px;
      }

      .app-header-author {
        text-align: right;
        color: #334155 !important;
        font-size: 13px;
        line-height: 1.5;
      }

      .app-header-author b {
        color: var(--sq-text) !important;
      }

      .app-divider {
        height: 1px;
        background: #cbd5e1;
        margin: 2px 0 18px;
      }

      .info-banner, .practice-hint {
        background: var(--sq-info-bg) !important;
        border: 1px solid #93c5fd;
        border-left: 5px solid #2563eb;
        border-radius: 9px;
        padding: 11px 13px;
        color: var(--sq-info-text) !important;
        margin: 8px 0 12px;
      }

      .info-banner *, .practice-hint * {
        color: var(--sq-info-text) !important;
      }

      .problem-meta {
        color: #475569 !important;
        font-size: 13px;
        margin: 6px 0 14px;
      }

      .summary-card, .dimension-card, .solution-box {
        border: 1px solid var(--sq-border);
        border-radius: 10px;
        background: var(--sq-surface) !important;
        color: var(--sq-text) !important;
        box-shadow: 0 1px 2px rgba(15, 23, 42, 0.06);
      }

      .summary-card {
        padding: 14px 16px;
      }

      .summary-card h4 {
        margin: 0 0 10px;
      }

      .dimension-card {
        padding: 12px 14px;
        margin-bottom: 10px;
      }

      .solution-box {
        padding: 14px 16px;
        margin-bottom: 12px;
      }

      .summary-card *, .dimension-card *, .solution-box * {
        color: var(--sq-text);
      }

      .hole-note {
        background: var(--sq-error-bg) !important;
        border: 1px solid #fda4af;
        border-left: 5px solid #be123c;
        border-radius: 9px;
        padding: 10px 12px;
        color: var(--sq-error-text) !important;
        margin: 8px 0 12px;
      }

      .hole-note * {
        color: var(--sq-error-text) !important;
      }

      .skill-note {
        color: #475569 !important;
        font-size: 13px;
        margin-top: 10px;
      }

      .badge-line {
        color: var(--sq-text) !important;
        font-size: 14px;
        line-height: 1.8;
      }

      @media (max-width: 980px) {
        .app-header {
          grid-template-columns: 1fr;
          text-align: center;
        }

        .app-header-author {
          text-align: center;
        }

        .app-header-logo img {
          width: 190px;
        }
      }
    </style>
    """,
    unsafe_allow_html=True,
)


@dataclass
class Part:
    name: str
    kind: str
    x: float
    y: float
    b: float = 0.0
    h: float = 0.0
    r: float = 0.0
    negative: bool = False

    def values(self) -> Dict[str, float]:
        sign = -1.0 if self.negative else 1.0

        if self.kind == "rect":
            area = sign * self.b * self.h
            x_centroid = self.x + self.b / 2
            y_centroid = self.y + self.h / 2
            ix_centroid = sign * self.b * self.h**3 / 12
            iy_centroid = sign * self.h * self.b**3 / 12
        elif self.kind == "circle":
            area = sign * math.pi * self.r**2
            x_centroid = self.x
            y_centroid = self.y
            ix_centroid = sign * math.pi * self.r**4 / 4
            iy_centroid = ix_centroid
        else:
            raise ValueError(f"Unsupported part type: {self.kind}")

        return {
            "A": area,
            "x": x_centroid,
            "y": y_centroid,
            "Ixc": ix_centroid,
            "Iyc": iy_centroid,
        }


PROBLEMS: List[Tuple] = [
    (
        "Single rectangle",
        "Foundation",
        "Identify the dimensions used in the area, centroid and local-inertia formulas.",
        260,
        180,
        [Part("Rectangle 1", "rect", 30, 25, b=180, h=100)],
    ),
    (
        "Two stacked rectangles",
        "Easy",
        "Combine two rectangles with different widths and vertical locations.",
        280,
        230,
        [
            Part("Lower rectangle", "rect", 40, 20, b=190, h=50),
            Part("Upper rectangle", "rect", 75, 70, b=120, h=100),
        ],
    ),
    (
        "L-section",
        "Easy",
        "Divide the L-section into two non-overlapping rectangles.",
        250,
        240,
        [
            Part("Vertical leg", "rect", 20, 20, b=40, h=180),
            Part("Horizontal leg", "rect", 60, 20, b=140, h=40),
        ],
    ),
    (
        "T-section",
        "Moderate",
        "Use the flange and web as two non-overlapping rectangles.",
        280,
        280,
        [
            Part("Flange", "rect", 30, 200, b=220, h=40),
            Part("Web", "rect", 120, 30, b=40, h=170),
        ],
    ),
    (
        "Unsymmetrical step section",
        "Moderate",
        "Calculate both centroid coordinates for a three-part unsymmetrical section.",
        320,
        260,
        [
            Part("Base", "rect", 25, 20, b=250, h=45),
            Part("Left block", "rect", 55, 65, b=70, h=120),
            Part("Right block", "rect", 190, 65, b=55, h=75),
        ],
    ),
    (
        "Rectangle with central hole",
        "Moderate",
        "Introduce negative area using a centred circular hole.",
        320,
        250,
        [
            Part("Plate", "rect", 30, 25, b=250, h=180),
            Part("Central hole", "circle", 155, 115, r=35, negative=True),
        ],
    ),
    (
        "Rectangle with offset hole",
        "Challenging",
        "The offset hole shifts both centroid coordinates.",
        340,
        260,
        [
            Part("Plate", "rect", 25, 20, b=270, h=190),
            Part("Offset hole", "circle", 215, 145, r=38, negative=True),
        ],
    ),
    (
        "Channel section",
        "Challenging",
        "Use three non-overlapping rectangles to form a channel.",
        300,
        320,
        [
            Part("Web", "rect", 35, 30, b=40, h=240),
            Part("Top flange", "rect", 75, 235, b=160, h=35),
            Part("Bottom flange", "rect", 75, 30, b=160, h=35),
        ],
    ),
    (
        "I-section",
        "Advanced",
        "Use three rectangles and apply the parallel-axis theorem carefully.",
        330,
        340,
        [
            Part("Top flange", "rect", 45, 255, b=230, h=35),
            Part("Web", "rect", 140, 70, b=40, h=185),
            Part("Bottom flange", "rect", 45, 35, b=230, h=35),
        ],
    ),
    (
        "Plate with two circular holes",
        "Expert",
        "Combine one positive rectangle with two negative circular areas.",
        380,
        310,
        [
            Part("Outer plate", "rect", 30, 25, b=300, h=220),
            Part("Left hole", "circle", 125, 135, r=42, negative=True),
            Part("Right hole", "circle", 245, 135, r=42, negative=True),
        ],
    ),
]


def solve(parts: List[Part]) -> Dict:
    part_values = [part.values() for part in parts]

    total_area = sum(value["A"] for value in part_values)
    total_ax = sum(value["A"] * value["x"] for value in part_values)
    total_ay = sum(value["A"] * value["y"] for value in part_values)

    x_bar = total_ax / total_area
    y_bar = total_ay / total_area

    rows = []
    total_ix = 0.0
    total_iy = 0.0

    for part, value in zip(parts, part_values):
        dx = value["x"] - x_bar
        dy = value["y"] - y_bar

        ix_part = value["Ixc"] + value["A"] * dy**2
        iy_part = value["Iyc"] + value["A"] * dx**2

        rows.append(
            {
                "name": part.name,
                **value,
                "dx": dx,
                "dy": dy,
                "Ix": ix_part,
                "Iy": iy_part,
            }
        )

        total_ix += ix_part
        total_iy += iy_part

    return {
        "A": total_area,
        "Ax": total_ax,
        "Ay": total_ay,
        "xbar": x_bar,
        "ybar": y_bar,
        "Ix": total_ix,
        "Iy": total_iy,
        "rows": rows,
    }


def draw_problem(problem: Tuple, solution: Dict):
    _, _, _, xmax, ymax, parts = problem

    # Set every visible plot colour explicitly so diagrams do not inherit a
    # dark/custom Matplotlib style from the host computer.
    figure_bg = "#ffffff"
    axes_bg = "#ffffff"
    text_colour = "#0f172a"
    grid_colour = "#cbd5e1"
    section_fill = "#dbeafe"
    section_edge = "#0f3f67"
    hole_edge = "#9f1239"
    centroid_colour = "#c2410c"

    with plt.rc_context(
        {
            "figure.facecolor": figure_bg,
            "savefig.facecolor": figure_bg,
            "axes.facecolor": axes_bg,
            "axes.edgecolor": text_colour,
            "axes.labelcolor": text_colour,
            "axes.titlecolor": text_colour,
            "xtick.color": text_colour,
            "ytick.color": text_colour,
            "text.color": text_colour,
            "font.size": 10.0,
        }
    ):
        fig, axis = plt.subplots(figsize=(7.2, 4.9))
        fig.patch.set_facecolor(figure_bg)
        axis.set_facecolor(axes_bg)
        axis.set_aspect("equal")
        axis.set_xlim(0, xmax)
        axis.set_ylim(0, ymax)
        axis.set_xlabel("x (mm)", color=text_colour)
        axis.set_ylabel("y (mm)", color=text_colour)
        axis.tick_params(axis="both", colors=text_colour)
        axis.grid(
            True,
            linewidth=0.6,
            alpha=0.85,
            color=grid_colour,
            zorder=0,
        )
        axis.axhline(0, linewidth=1.2, color=text_colour, zorder=1)
        axis.axvline(0, linewidth=1.2, color=text_colour, zorder=1)

        for spine in axis.spines.values():
            spine.set_color(text_colour)

        for index, part in enumerate(parts, start=1):
            if part.kind == "rect":
                patch = Rectangle(
                    (part.x, part.y),
                    part.b,
                    part.h,
                    facecolor=section_fill,
                    edgecolor=section_edge,
                    linewidth=2,
                    zorder=2,
                )
                axis.add_patch(patch)
                axis.text(
                    part.x + part.b / 2,
                    part.y + part.h / 2,
                    str(index),
                    ha="center",
                    va="center",
                    weight="bold",
                    color=text_colour,
                    zorder=3,
                )
                axis.annotate(
                    f"b = {part.b:g} mm",
                    (part.x + part.b / 2, part.y - 8),
                    ha="center",
                    color=text_colour,
                )
                axis.annotate(
                    f"h = {part.h:g} mm",
                    (part.x - 8, part.y + part.h / 2),
                    ha="right",
                    va="center",
                    rotation=90,
                    color=text_colour,
                )
            else:
                patch = Circle(
                    (part.x, part.y),
                    part.r,
                    facecolor=figure_bg,
                    edgecolor=hole_edge,
                    linewidth=2,
                    hatch="//",
                    zorder=2,
                )
                axis.add_patch(patch)
                axis.text(
                    part.x,
                    part.y,
                    str(index),
                    ha="center",
                    va="center",
                    weight="bold",
                    color=hole_edge,
                    zorder=3,
                )
                axis.annotate(
                    f"r = {part.r:g} mm",
                    (part.x + part.r + 5, part.y),
                    va="center",
                    color=hole_edge,
                )

        axis.plot(
            solution["xbar"],
            solution["ybar"],
            marker="+",
            markersize=15,
            markeredgewidth=2.5,
            color=centroid_colour,
            zorder=4,
        )
        axis.annotate(
            "Composite centroid",
            (solution["xbar"], solution["ybar"]),
            xytext=(8, 10),
            textcoords="offset points",
            weight="bold",
            color=centroid_colour,
        )
        axis.set_title(
            "Given cross-section\norigin O(0,0) is at the lower-left",
            color=text_colour,
            pad=10,
        )
        fig.tight_layout(pad=1.2)
        return fig


def close_enough(user_value: float, correct_value: float, tolerance: float = 0.01) -> bool:
    return abs(user_value - correct_value) <= tolerance * max(1.0, abs(correct_value))


def award_xp(check_id: str, xp: int) -> None:
    if check_id not in st.session_state.completed_checks:
        st.session_state.completed_checks.add(check_id)
        st.session_state.xp += xp


def render_header() -> None:
    st.markdown(
        f"""
        <div class="app-header">
          <div class="app-header-logo">
            <img src="data:image/png;base64,{LOGO_B64}" alt="James Cook University Australia">
          </div>
          <div class="app-header-title">
            <h1>SectionQuest</h1>
            <p>
              Interactive centroid, composite-area and second-moment-of-area
              practice for EG1011 Statics and Dynamics.
            </p>
          </div>
          <div class="app-header-author">
            Designed for EG1011<br>
            <b>Dr Mehdi Khatamifar</b><br>
            James Cook University
          </div>
        </div>
        <div class="app-divider"></div>
        """,
        unsafe_allow_html=True,
    )


def part_formula_hint(part: Part) -> None:
    if part.kind == "rect":
        st.markdown(
            f"""
            <div class="practice-hint">
              Use <b>b = {part.b:g} mm</b>, <b>h = {part.h:g} mm</b>,
              <b>x<sub>L</sub> = {part.x:g} mm</b> and
              <b>y<sub>B</sub> = {part.y:g} mm</b>.
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.latex(
            rf"A_i=bh=({part.b:g})({part.h:g})"
        )
        col_1, col_2 = st.columns(2)
        with col_1:
            st.latex(
                rf"x_i=x_L+\frac{{b}}{{2}}"
                rf"={part.x:g}+\frac{{{part.b:g}}}{{2}}"
            )
        with col_2:
            st.latex(
                rf"y_i=y_B+\frac{{h}}{{2}}"
                rf"={part.y:g}+\frac{{{part.h:g}}}{{2}}"
            )
    else:
        st.markdown(
            f"""
            <div class="hole-note">
              This is a hole. Use <b>negative area</b> and
              <b>negative local second moments</b>.<br>
              Use r = {part.r:g} mm, x<sub>c</sub> = {part.x:g} mm and
              y<sub>c</sub> = {part.y:g} mm.
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.latex(
            rf"A_i=-\pi r^2=-\pi({part.r:g})^2"
        )
        col_1, col_2 = st.columns(2)
        with col_1:
            st.latex(rf"x_i=x_c={part.x:g}\ \mathrm{{mm}}")
        with col_2:
            st.latex(rf"y_i=y_c={part.y:g}\ \mathrm{{mm}}")


if "xp" not in st.session_state:
    st.session_state.xp = 0

if "completed_checks" not in st.session_state:
    st.session_state.completed_checks = set()

if "show_solution" not in st.session_state:
    st.session_state.show_solution = False


# Sidebar: match BeamQuest structure.
st.sidebar.title("Mode")
activity = st.sidebar.radio(
    "Choose activity",
    ["Practice", "Self-test"],
    help="Practice shows substitution guidance. Self-test hides detailed hints.",
)

st.sidebar.markdown("---")
st.sidebar.subheader("Practice setup")
level_number = st.sidebar.selectbox(
    "Level",
    options=list(range(1, 11)),
    index=0,
)

problem_name = PROBLEMS[level_number - 1][0]
st.sidebar.selectbox(
    "Problem",
    options=[problem_name],
    index=0,
)

st.sidebar.markdown("---")
st.sidebar.subheader("Progress")
st.sidebar.caption("XP")
st.sidebar.markdown(f"## {st.session_state.xp}")

if st.session_state.xp >= 180:
    badges = "ðŸ† Mastery"
elif st.session_state.xp >= 120:
    badges = "â­ Excellent"
elif st.session_state.xp >= 60:
    badges = "âœ… Good"
elif st.session_state.xp > 0:
    badges = "ðŸ›  Developing"
else:
    badges = "None yet"

st.sidebar.write(f"Badges: {badges}")

recommended_skills = [
    "identify rectangle dimensions",
    "combine signed areas",
    "find part centroids",
    "calculate composite centroid",
    "apply the parallel-axis theorem",
    "handle negative areas",
    "check x and y distances",
    "calculate channel sections",
    "calculate I-sections",
    "combine multiple holes",
]
st.sidebar.markdown(
    f'<div class="skill-note">Recommended next skill: '
    f'{recommended_skills[level_number - 1]}</div>',
    unsafe_allow_html=True,
)


problem = PROBLEMS[level_number - 1]
problem_title, difficulty, description, _, _, parts = problem
solution = solve(parts)

render_header()

# Current problem row, matching BeamQuest.
problem_col, diagram_col = st.columns([0.72, 1.28], gap="large")

with problem_col:
    st.markdown("## Current problem")
    st.markdown(f"**{problem_title}**")
    st.markdown(
        f'<div class="problem-meta">Level {level_number} | Difficulty: {difficulty}</div>',
        unsafe_allow_html=True,
    )
    st.write(description)

    if st.button("â†» Reset this problem"):
        keys_to_remove = [
            key
            for key in list(st.session_state.keys())
            if key.startswith(f"L{level_number}_")
        ]
        for key in keys_to_remove:
            del st.session_state[key]
        st.session_state.show_solution = False
        st.rerun()

with diagram_col:
    st.markdown("**Current cross-section**")
    st.pyplot(draw_problem(problem, solution), width="stretch")

st.markdown('<div class="app-divider"></div>', unsafe_allow_html=True)

tab_problem, tab_parts, tab_centroid, tab_inertia, tab_solution = st.tabs(
    [
        "1. Problem",
        "2. Part areas & centroids",
        "3. Composite centroid",
        "4. Iâ‚“ and Iáµ§",
        "5. Solution",
    ]
)


with tab_problem:
    left, right = st.columns([1.35, 0.75], gap="large")

    with left:
        st.markdown(f"## {problem_title}")

        if activity == "Practice":
            st.markdown(
                f"""
                <div class="info-banner">
                  {description} Follow the numbered parts and keep the same origin
                  for every coordinate.
                </div>
                """,
                unsafe_allow_html=True,
            )

        st.markdown("### Given cross-section")
        st.pyplot(draw_problem(problem, solution), width="stretch")

    with right:
        st.markdown("## Problem summary")
        st.markdown('<div class="summary-card">', unsafe_allow_html=True)
        st.write(f"**Level:** {level_number}")
        st.write(f"**Difficulty:** {difficulty}")
        st.write(f"**Number of component parts:** {len(parts)}")
        st.write("**Origin:** lower-left of the coordinate system")
        st.write("**Required:**")
        st.markdown(
            "- part areas and centroids\n"
            "- composite centroid\n"
            "- local second moments\n"
            "- final centroidal Iâ‚“ and Iáµ§"
        )
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("## Given dimensions")
        for index, part in enumerate(parts, start=1):
            st.markdown('<div class="dimension-card">', unsafe_allow_html=True)
            st.markdown(f"**Part {index}: {part.name}**")
            if part.kind == "rect":
                st.write(
                    f"xL = {part.x:g} mm, yB = {part.y:g} mm, "
                    f"b = {part.b:g} mm, h = {part.h:g} mm"
                )
            else:
                st.write(
                    f"Centre = ({part.x:g}, {part.y:g}) mm, "
                    f"r = {part.r:g} mm"
                )
                st.markdown(
                    '<span style="color:#9f1239;font-weight:700;">'
                    'Hole: use negative A, Iâ‚“,c and Iáµ§,c.</span>',
                    unsafe_allow_html=True,
                )
            st.markdown("</div>", unsafe_allow_html=True)


with tab_parts:
    st.markdown("## Part areas and centroid coordinates")

    if activity == "Practice":
        st.markdown(
            """
            <div class="info-banner">
              First identify the correct geometry formula. Then substitute the
              dimensions shown for that numbered part.
            </div>
            """,
            unsafe_allow_html=True,
        )

    for index, (part, row) in enumerate(zip(parts, solution["rows"]), start=1):
        st.markdown(f"### Part {index}: {part.name}")

        if activity == "Practice":
            part_formula_hint(part)
        else:
            if part.kind == "rect":
                st.latex(r"A_i=bh")
                col_1, col_2 = st.columns(2)
                with col_1:
                    st.latex(r"x_i=x_L+\frac{b}{2}")
                with col_2:
                    st.latex(r"y_i=y_B+\frac{h}{2}")
            else:
                st.latex(r"A_i=-\pi r^2")
                col_1, col_2 = st.columns(2)
                with col_1:
                    st.latex(r"x_i=x_c")
                with col_2:
                    st.latex(r"y_i=y_c")

        input_col_1, input_col_2, input_col_3 = st.columns(3)
        with input_col_1:
            user_area = st.number_input(
                "Aáµ¢ (mmÂ²)",
                value=0.0,
                step=1.0,
                format="%.3f",
                key=f"L{level_number}_part_{index}_A",
            )
        with input_col_2:
            user_x = st.number_input(
                "xáµ¢ (mm)",
                value=0.0,
                step=1.0,
                format="%.3f",
                key=f"L{level_number}_part_{index}_x",
            )
        with input_col_3:
            user_y = st.number_input(
                "yáµ¢ (mm)",
                value=0.0,
                step=1.0,
                format="%.3f",
                key=f"L{level_number}_part_{index}_y",
            )

        if st.button(
            f"Check Part {index}",
            key=f"L{level_number}_check_part_{index}",
        ):
            if (
                close_enough(user_area, row["A"])
                and close_enough(user_x, row["x"])
                and close_enough(user_y, row["y"])
            ):
                st.success("Correct.")
                award_xp(f"L{level_number}_part_{index}", 15)
            else:
                st.warning(
                    f"Check the substitutions. Expected "
                    f"Aáµ¢ = {row['A']:.3f} mmÂ², "
                    f"xáµ¢ = {row['x']:.3f} mm and "
                    f"yáµ¢ = {row['y']:.3f} mm."
                )

        st.markdown("---")


with tab_centroid:
    st.markdown("## Composite centroid")

    if activity == "Practice":
        st.markdown(
            """
            <div class="info-banner">
              Use signed areas. A circular hole contributes negative A,
              negative AÂ·x and negative AÂ·y.
            </div>
            """,
            unsafe_allow_html=True,
        )

    formula_col_1, formula_col_2 = st.columns(2)
    with formula_col_1:
        st.latex(r"\bar{x}=\frac{\sum A_i x_i}{\sum A_i}")
    with formula_col_2:
        st.latex(r"\bar{y}=\frac{\sum A_i y_i}{\sum A_i}")

    if activity == "Practice":
        st.markdown(
            f"""
            <div class="practice-hint">
              Use Î£A = <b>{solution['A']:.3f} mmÂ²</b>,
              Î£(Aáµ¢xáµ¢) = <b>{solution['Ax']:.3f} mmÂ³</b> and
              Î£(Aáµ¢yáµ¢) = <b>{solution['Ay']:.3f} mmÂ³</b>.
            </div>
            """,
            unsafe_allow_html=True,
        )

    input_col_1, input_col_2 = st.columns(2)
    with input_col_1:
        user_xbar = st.number_input(
            "Composite xÌ„ (mm)",
            value=0.0,
            step=1.0,
            format="%.3f",
            key=f"L{level_number}_xbar",
        )
    with input_col_2:
        user_ybar = st.number_input(
            "Composite È³ (mm)",
            value=0.0,
            step=1.0,
            format="%.3f",
            key=f"L{level_number}_ybar",
        )

    if st.button(
        "Check composite centroid",
        key=f"L{level_number}_check_centroid",
    ):
        if (
            close_enough(user_xbar, solution["xbar"])
            and close_enough(user_ybar, solution["ybar"])
        ):
            st.success("Correct centroid.")
            award_xp(f"L{level_number}_centroid", 25)
        else:
            st.warning(
                "Recheck the signed first moments and make sure all coordinates "
                "use the same origin."
            )


with tab_inertia:
    st.markdown("## Local and composite second moments of area")

    if activity == "Practice":
        st.markdown(
            """
            <div class="info-banner">
              For Iâ‚“, cube the vertical dimension and use vertical offset
              (yáµ¢ âˆ’ È³). For Iáµ§, cube the horizontal dimension and use horizontal
              offset (xáµ¢ âˆ’ xÌ„).
            </div>
            """,
            unsafe_allow_html=True,
        )

    for index, (part, row) in enumerate(zip(parts, solution["rows"]), start=1):
        st.markdown(f"### Part {index}: {part.name}")

        if part.kind == "rect":
            formula_col_1, formula_col_2 = st.columns(2)
            with formula_col_1:
                st.latex(r"I_{x,c}=\frac{bh^3}{12}")
            with formula_col_2:
                st.latex(r"I_{y,c}=\frac{hb^3}{12}")

            if activity == "Practice":
                st.markdown(
                    f"""
                    <div class="practice-hint">
                      For Iâ‚“,c use b = {part.b:g} mm and h = {part.h:g} mm.<br>
                      For Iáµ§,c use h = {part.h:g} mm and b = {part.b:g} mm.
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                substitution_col_1, substitution_col_2 = st.columns(2)
                with substitution_col_1:
                    st.latex(
                        rf"I_{{x,c}}=\frac{{({part.b:g})({part.h:g})^3}}{{12}}"
                    )
                with substitution_col_2:
                    st.latex(
                        rf"I_{{y,c}}=\frac{{({part.h:g})({part.b:g})^3}}{{12}}"
                    )
        else:
            formula_col_1, formula_col_2 = st.columns(2)
            with formula_col_1:
                st.latex(r"I_{x,c}=-\frac{\pi r^4}{4}")
            with formula_col_2:
                st.latex(r"I_{y,c}=-\frac{\pi r^4}{4}")

            if activity == "Practice":
                st.markdown(
                    f"""
                    <div class="hole-note">
                      Use r = {part.r:g} mm and retain the negative sign because
                      this geometry is removed from the section.
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                substitution_col_1, substitution_col_2 = st.columns(2)
                with substitution_col_1:
                    st.latex(
                        rf"I_{{x,c}}=-\frac{{\pi({part.r:g})^4}}{{4}}"
                    )
                with substitution_col_2:
                    st.latex(
                        rf"I_{{y,c}}=-\frac{{\pi({part.r:g})^4}}{{4}}"
                    )

        local_col_1, local_col_2 = st.columns(2)
        with local_col_1:
            user_ixc = st.number_input(
                "Iâ‚“,c (mmâ´)",
                value=0.0,
                step=1.0,
                format="%.3f",
                key=f"L{level_number}_part_{index}_Ixc",
            )
        with local_col_2:
            user_iyc = st.number_input(
                "Iáµ§,c (mmâ´)",
                value=0.0,
                step=1.0,
                format="%.3f",
                key=f"L{level_number}_part_{index}_Iyc",
            )

        if st.button(
            f"Check local inertias â€” Part {index}",
            key=f"L{level_number}_check_local_{index}",
        ):
            if (
                close_enough(user_ixc, row["Ixc"])
                and close_enough(user_iyc, row["Iyc"])
            ):
                st.success("Correct local second moments.")
                award_xp(f"L{level_number}_local_{index}", 15)
            else:
                st.warning(
                    f"Expected Iâ‚“,c = {row['Ixc']:.3f} mmâ´ and "
                    f"Iáµ§,c = {row['Iyc']:.3f} mmâ´."
                )

        if activity == "Practice":
            st.markdown("**Parallel-axis substitution**")
            pa_col_1, pa_col_2 = st.columns(2)
            with pa_col_1:
                st.latex(
                    rf"I_{{x,{index}}}=I_{{x,c}}+A_i(y_i-\bar{{y}})^2"
                )
                st.latex(
                    rf"={row['Ixc']:.3f}+({row['A']:.3f})"
                    rf"({row['y']:.3f}-{solution['ybar']:.3f})^2"
                )
            with pa_col_2:
                st.latex(
                    rf"I_{{y,{index}}}=I_{{y,c}}+A_i(x_i-\bar{{x}})^2"
                )
                st.latex(
                    rf"={row['Iyc']:.3f}+({row['A']:.3f})"
                    rf"({row['x']:.3f}-{solution['xbar']:.3f})^2"
                )

        st.markdown("---")

    st.markdown("### Final centroidal second moments")

    total_formula_col_1, total_formula_col_2 = st.columns(2)
    with total_formula_col_1:
        st.latex(
            r"I_x=\sum\left[I_{x,c}+A_i(y_i-\bar{y})^2\right]"
        )
    with total_formula_col_2:
        st.latex(
            r"I_y=\sum\left[I_{y,c}+A_i(x_i-\bar{x})^2\right]"
        )

    final_col_1, final_col_2 = st.columns(2)
    with final_col_1:
        user_ix = st.number_input(
            "Final Iâ‚“ (mmâ´)",
            value=0.0,
            step=1.0,
            format="%.3f",
            key=f"L{level_number}_Ix",
        )
    with final_col_2:
        user_iy = st.number_input(
            "Final Iáµ§ (mmâ´)",
            value=0.0,
            step=1.0,
            format="%.3f",
            key=f"L{level_number}_Iy",
        )

    if st.button(
        "Check final Iâ‚“ and Iáµ§",
        type="primary",
        key=f"L{level_number}_check_final",
    ):
        if (
            close_enough(user_ix, solution["Ix"])
            and close_enough(user_iy, solution["Iy"])
        ):
            st.success("Excellent. Both final values are correct.")
            award_xp(f"L{level_number}_final", 40)
        else:
            st.warning(
                "Recheck the parallel-axis distances, signs and final summation."
            )


with tab_solution:
    st.markdown("## Worked solution")

    solution_visible = activity == "Practice" or st.session_state.show_solution

    if activity == "Self-test" and not st.session_state.show_solution:
        st.info(
            "The worked solution is hidden in Self-test mode. Reveal it only "
            "after completing your attempt."
        )
        if st.button("Reveal worked solution"):
            st.session_state.show_solution = True
            st.rerun()

    if solution_visible:
        st.markdown("### Part calculations")

        for index, (part, row) in enumerate(zip(parts, solution["rows"]), start=1):
            st.markdown('<div class="solution-box">', unsafe_allow_html=True)
            st.markdown(f"**Part {index}: {part.name}**")

            if part.kind == "rect":
                st.latex(
                    rf"A_i=bh=({part.b:g})({part.h:g})"
                    rf"={row['A']:.3f}\ \mathrm{{mm}}^2"
                )
                coordinate_col_1, coordinate_col_2 = st.columns(2)
                with coordinate_col_1:
                    st.latex(
                        rf"x_i={part.x:g}+\frac{{{part.b:g}}}{{2}}"
                        rf"={row['x']:.3f}\ \mathrm{{mm}}"
                    )
                with coordinate_col_2:
                    st.latex(
                        rf"y_i={part.y:g}+\frac{{{part.h:g}}}{{2}}"
                        rf"={row['y']:.3f}\ \mathrm{{mm}}"
                    )

                local_col_1, local_col_2 = st.columns(2)
                with local_col_1:
                    st.latex(
                        rf"I_{{x,c}}=\frac{{({part.b:g})({part.h:g})^3}}{{12}}"
                        rf"={row['Ixc']:.3f}\ \mathrm{{mm}}^4"
                    )
                with local_col_2:
                    st.latex(
                        rf"I_{{y,c}}=\frac{{({part.h:g})({part.b:g})^3}}{{12}}"
                        rf"={row['Iyc']:.3f}\ \mathrm{{mm}}^4"
                    )
            else:
                st.latex(
                    rf"A_i=-\pi({part.r:g})^2"
                    rf"={row['A']:.3f}\ \mathrm{{mm}}^2"
                )
                coordinate_col_1, coordinate_col_2 = st.columns(2)
                with coordinate_col_1:
                    st.latex(rf"x_i={row['x']:.3f}\ \mathrm{{mm}}")
                with coordinate_col_2:
                    st.latex(rf"y_i={row['y']:.3f}\ \mathrm{{mm}}")

                local_col_1, local_col_2 = st.columns(2)
                with local_col_1:
                    st.latex(
                        rf"I_{{x,c}}=-\frac{{\pi({part.r:g})^4}}{{4}}"
                        rf"={row['Ixc']:.3f}\ \mathrm{{mm}}^4"
                    )
                with local_col_2:
                    st.latex(
                        rf"I_{{y,c}}=-\frac{{\pi({part.r:g})^4}}{{4}}"
                        rf"={row['Iyc']:.3f}\ \mathrm{{mm}}^4"
                    )

            st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("### Composite centroid")
        centroid_col_1, centroid_col_2 = st.columns(2)
        with centroid_col_1:
            st.latex(
                rf"\bar{{x}}=\frac{{{solution['Ax']:.3f}}}"
                rf"{{{solution['A']:.3f}}}"
                rf"={solution['xbar']:.3f}\ \mathrm{{mm}}"
            )
        with centroid_col_2:
            st.latex(
                rf"\bar{{y}}=\frac{{{solution['Ay']:.3f}}}"
                rf"{{{solution['A']:.3f}}}"
                rf"={solution['ybar']:.3f}\ \mathrm{{mm}}"
            )

        st.markdown("### Final second moments")
        final_solution_col_1, final_solution_col_2 = st.columns(2)
        with final_solution_col_1:
            st.latex(
                rf"I_x={solution['Ix']:.3f}\ \mathrm{{mm}}^4"
            )
        with final_solution_col_2:
            st.latex(
                rf"I_y={solution['Iy']:.3f}\ \mathrm{{mm}}^4"
            )
