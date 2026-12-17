"""Vermont river high-water dashboard."""
from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

DATA = Path(__file__).parent / "03_vermont_river_high_water_2023_2026.csv"
df = pd.read_csv(DATA)
df["time"] = pd.to_datetime(
    df["reading_time_local"].str.replace(" EDT", "", regex=False),
    format="mixed",
)

st.set_page_config(
    page_title="Vermont River Watch",
    page_icon="🌊",
    layout="wide",
)
st.session_state.setdefault("dark_mode", True)
dark_mode = st.session_state["dark_mode"]

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@700;800&display=swap');

    .stApp {
        background:
            radial-gradient(ellipse at 78% 12%, rgba(32, 139, 151, 0.22), transparent 38%),
            linear-gradient(155deg, #071722 0%, #0b2b3d 58%, #0d4653 100%);
        background-size: 180% 180%;
        animation: ocean-drift 110s ease-in-out infinite alternate;
        color: #edf7f7;
        font-family: "DM Sans", sans-serif;
        position: relative;
        timeline-scope: --river-scroll;
    }
    @keyframes ocean-drift {
        from { background-position: 0% 0%, 0% 0%; }
        to { background-position: 100% 100%, 100% 100%; }
    }
    .stApp::before, .stApp::after {
        content: "";
        position: fixed;
        left: -8%;
        bottom: -140px;
        width: 116%;
        height: 280px;
        border-radius: 48% 52% 0 0 / 38% 42% 0 0;
        pointer-events: none;
        z-index: 0;
    }
    .stApp::before {
        background: rgba(31, 135, 145, 0.20);
        animation: wave-drift 48s ease-in-out infinite alternate;
    }
    .stApp::after {
        bottom: -190px;
        background: rgba(63, 180, 174, 0.13);
        animation: wave-drift 65s ease-in-out infinite alternate-reverse;
    }
    @keyframes wave-drift {
        from { transform: translateX(-2%) rotate(-2deg); }
        to { transform: translateX(2%) rotate(2deg); }
    }
    @keyframes wave-parallax {
        from { translate: 0 0; }
        to { translate: 0 -72px; }
    }
    @supports (animation-timeline: scroll(root block)) and (timeline-scope: --river-scroll) {
        [data-testid="stMain"] {
            scroll-timeline: --river-scroll block;
        }
        .stApp::before {
            animation:
                wave-drift 48s ease-in-out infinite alternate,
                wave-parallax 1s linear both;
            animation-timeline: auto, --river-scroll;
            animation-range: normal, 0% 100%;
        }
        .stApp::after {
            animation:
                wave-drift 65s ease-in-out infinite alternate-reverse,
                wave-parallax 1s linear both;
            animation-timeline: auto, --river-scroll;
            animation-range: normal, 0% 100%;
        }
    }
    @media (prefers-reduced-motion: reduce) {
        .stApp, .stApp::before, .stApp::after {
            animation: none;
        }
    }
    [data-testid="stAppViewContainer"] {
        position: relative;
        z-index: 1;
    }
    [data-testid="stSidebar"] {
        background: rgba(7, 25, 37, 0.96);
        border-right: 1px solid rgba(164, 213, 215, 0.16);
    }
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
        color: #c2d8dc;
    }
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
        color: #edf7f7 !important;
    }
    [data-testid="stAppViewContainer"] label {
        color: #d6e8eb !important;
    }
    .block-container {
        max-width: 1180px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }
    h1, h2, h3 {
        font-family: "Manrope", sans-serif;
        color: #f2fbfb;
    }
    h1 {
        font-size: 2.35rem;
        letter-spacing: -0.04em;
        margin-bottom: 0.15rem;
    }
    .river-hero {
        position: relative;
        min-height: 184px;
        display: flex;
        align-items: center;
        overflow: hidden;
        margin: 4px 0 16px;
        padding: 26px 30px;
        border: 1px solid rgba(154, 222, 222, 0.25);
        border-radius: 20px;
        background:
            linear-gradient(105deg, rgba(8, 34, 49, 0.98) 0%, rgba(12, 65, 77, 0.92) 64%, rgba(15, 101, 105, 0.78) 100%);
        box-shadow: 0 16px 38px rgba(0, 0, 0, 0.20);
    }
    .river-hero::after {
        content: "";
        position: absolute;
        right: 12%;
        bottom: -100px;
        width: 360px;
        height: 190px;
        border-radius: 50%;
        background: rgba(67, 196, 184, 0.15);
        filter: blur(2px);
    }
    .river-hero-copy {
        position: relative;
        z-index: 2;
        max-width: 660px;
    }
    .river-eyebrow {
        display: flex;
        align-items: center;
        gap: 9px;
        margin-bottom: 10px;
        color: #87d9d0;
        font-size: 0.72rem;
        font-weight: 700;
        letter-spacing: 0.14em;
        text-transform: uppercase;
    }
    .river-pulse {
        width: 8px;
        height: 8px;
        border-radius: 50%;
        background: #64dbc5;
        box-shadow: 0 0 0 5px rgba(100, 219, 197, 0.13), 0 0 14px rgba(100, 219, 197, 0.7);
    }
    .river-hero-title {
        margin: 0;
        color: #f2fbfb;
        font-family: "Manrope", sans-serif;
        font-size: clamp(1.9rem, 3.8vw, 2.8rem);
        font-weight: 800;
        letter-spacing: -0.045em;
        line-height: 1.12;
    }
    .river-hero-subtitle {
        margin-top: 9px;
        color: #c1e0e0;
        font-size: 1rem;
    }
    .river-hero-art {
        position: absolute;
        z-index: 1;
        right: 18px;
        bottom: 8px;
        width: min(34%, 300px);
        height: auto;
        opacity: 0.88;
    }
    .river-hero-tag {
        position: absolute;
        right: 22px;
        top: 18px;
        z-index: 2;
        color: #9dc9ca;
        font-size: 0.63rem;
        font-weight: 700;
        letter-spacing: 0.1em;
        text-transform: uppercase;
    }
    [data-testid="stCaptionContainer"] {
        color: #b6d0d5;
    }
    [data-testid="stMetric"] {
        background: rgba(11, 40, 56, 0.78);
        border: 1px solid rgba(164, 213, 215, 0.20);
        border-radius: 14px;
        padding: 16px 18px 12px;
        box-shadow: 0 8px 26px rgba(0, 0, 0, 0.16);
        backdrop-filter: blur(8px);
    }
    [data-testid="stMetricLabel"] {
        color: #b6d0d5;
        font-weight: 600;
    }
    [data-testid="stMetricValue"] {
        color: #f2fbfb;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }
    .stTabs [data-baseweb="tab"] {
        height: 42px;
        background: rgba(205, 235, 234, 0.10);
        border-radius: 8px;
        padding: 0 18px;
        color: #c9dfe1;
    }
    .stTabs [aria-selected="true"] {
        background: rgba(76, 184, 173, 0.22);
        color: #f2fbfb;
    }
    [data-testid="stPills"] [role="group"] {
        gap: 7px;
        flex-wrap: wrap;
    }
    [data-testid="stPills"] button {
        min-height: 38px;
        padding: 6px 12px;
        border: 1px solid rgba(151, 212, 213, 0.24);
        border-radius: 999px;
        background: rgba(201, 235, 233, 0.08);
        color: #d6e8eb;
        transition: background 160ms ease, border-color 160ms ease;
    }
    [data-testid="stPills"] button[aria-pressed="true"] {
        border-color: #efbd65;
        background: rgba(200, 145, 54, 0.23);
        box-shadow: 0 0 0 2px rgba(239, 189, 101, 0.08);
        color: #fff3d4;
    }
    .info-card {
        background: rgba(21, 83, 91, 0.55);
        border: 1px solid rgba(119, 205, 195, 0.20);
        border-left: 4px solid #5cc5b7;
        border-radius: 10px;
        padding: 14px 18px;
        color: #d7eceb;
        margin: 8px 0 18px;
    }
    .status-card {
        background: rgba(117, 78, 28, 0.32);
        border: 1px solid rgba(245, 196, 103, 0.48);
        border-left: 4px solid #f0b858;
        border-radius: 10px;
        padding: 15px 18px;
        margin-top: 8px;
        color: #ffe9bb;
        box-shadow: 0 8px 22px rgba(0, 0, 0, 0.12);
    }
    .status-card.safe {
        background: rgba(30, 94, 77, 0.34);
        border-color: rgba(111, 205, 165, 0.34);
        border-left-color: #6fcda5;
        color: #d4f3e5;
    }
    @media (max-width: 700px) {
        .river-hero {
            min-height: 170px;
            padding: 22px;
        }
        .river-hero-art {
            right: -25px;
            width: 48%;
            opacity: 0.38;
        }
        .river-hero-tag {
            display: none;
        }
    }
    [data-testid="stDataFrame"] {
        border: 1px solid rgba(164, 213, 215, 0.20);
        border-radius: 12px;
        overflow: hidden;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

if not dark_mode:
    st.markdown(
        """
        <style>
        .stApp {
            background:
                radial-gradient(ellipse at 78% 12%, rgba(68, 173, 171, 0.16), transparent 40%),
                linear-gradient(155deg, #f8fcfb 0%, #eaf5f3 58%, #d7efed 100%);
            color: #173642;
        }
        .stApp::before {
            background: rgba(45, 154, 157, 0.15);
        }
        .stApp::after {
            background: rgba(81, 187, 172, 0.12);
        }
        [data-testid="stSidebar"] {
            background: rgba(243, 250, 248, 0.97);
            border-right-color: rgba(41, 104, 108, 0.18);
        }
        [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
        [data-testid="stSidebar"] h2,
        [data-testid="stSidebar"] label,
        [data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
            color: #294c53 !important;
        }
        [data-testid="stAppViewContainer"] label {
            color: #31555b !important;
        }
        h1, h2, h3 {
            color: #173642;
        }
        [data-testid="stCaptionContainer"] {
            color: #526f73;
        }
        .river-hero {
            border-color: rgba(44, 125, 127, 0.22);
            background: linear-gradient(105deg, #e1f3f0 0%, #cbe8e5 64%, #b8dfdc 100%);
            box-shadow: 0 16px 38px rgba(31, 86, 87, 0.12);
        }
        .river-hero::after {
            background: rgba(65, 174, 163, 0.18);
        }
        .river-eyebrow {
            color: #287b75;
        }
        .river-pulse {
            background: #299c8d;
            box-shadow: 0 0 0 5px rgba(41, 156, 141, 0.13), 0 0 14px rgba(41, 156, 141, 0.45);
        }
        .river-hero-title {
            color: #143b48;
        }
        .river-hero-subtitle {
            color: #41666b;
        }
        .river-hero-tag {
            color: #426d70;
        }
        .river-hero-art {
            filter: brightness(0.78) saturate(0.9);
        }
        [data-testid="stMetric"] {
            background: rgba(255, 255, 255, 0.88);
            border-color: rgba(54, 117, 118, 0.18);
            box-shadow: 0 8px 26px rgba(31, 86, 87, 0.09);
        }
        [data-testid="stMetricLabel"] {
            color: #587176;
        }
        [data-testid="stMetricValue"] {
            color: #173642;
        }
        .stTabs [data-baseweb="tab"] {
            background: rgba(49, 118, 116, 0.09);
            color: #355a5d;
        }
        .stTabs [aria-selected="true"] {
            background: rgba(46, 147, 132, 0.18);
            color: #154e4c;
        }
        .info-card {
            background: rgba(218, 241, 236, 0.92);
            border-color: rgba(57, 141, 132, 0.20);
            border-left-color: #299c8d;
            color: #315a5c;
        }
        .status-card {
            background: #fff3d8;
            border-color: #e7c77f;
            border-left-color: #d29a32;
            color: #674910;
            box-shadow: 0 8px 22px rgba(81, 66, 26, 0.08);
        }
        .status-card.safe {
            background: #e5f4e9;
            border-color: #b6d9c0;
            border-left-color: #4a9d72;
            color: #285d43;
        }
        [data-testid="stPills"] button {
            border-color: rgba(43, 112, 115, 0.20);
            background: rgba(50, 132, 126, 0.08);
            color: #315c60;
        }
        [data-testid="stPills"] button[aria-pressed="true"] {
            border-color: #c28a2e;
            background: #26363b !important;
            color: #d1d5db !important;
        }
        [data-testid="stPills"] button[aria-pressed="true"] * {
            color: #d1d5db !important;
        }
        .variable-label {
            min-height: 34px;
            margin-top: 2px;
            padding: 5px 3px;
            border-bottom: 2px solid rgba(151, 212, 213, 0.22);
            color: #a9c5ca;
            font-size: 0.72rem;
            font-weight: 600;
            line-height: 1.2;
            text-align: center;
        }
        .variable-label.active {
            border-bottom-color: #efbd65;
            color: #fff3d4;
        }
        [data-testid="stDataFrame"] {
            border-color: rgba(54, 117, 118, 0.18);
        }
        [data-testid="stAppViewContainer"] * {
            color: #000 !important;
        }
        [data-testid="stPills"] button[aria-pressed="true"],
        [data-testid="stPills"] button[aria-pressed="true"] * {
            color: #d1d5db !important;
        }
        .variable-label {
            border-bottom-color: rgba(43, 112, 115, 0.18);
            color: #46666b;
        }
        .variable-label:not(.active) {
            border-bottom-color: #000;
            border-radius: 6px;
            background: #000;
            color: #f2f2f2 !important;
        }
        .variable-label.active {
            border-bottom-color: #bd862a;
            color: #172f35;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

with st.sidebar:
    st.toggle(
        "Dark mode",
        key="dark_mode",
        help="Switch between deep-water dark mode and a daylight river-map palette.",
    )
    st.markdown("## River Watch")
    st.caption("Explore historical high-water readings")
    available_rivers = sorted(df["river"].unique())
    selected_rivers = st.pills(
        "River gauges",
        available_rivers,
        selection_mode="multi",
        default=available_rivers,
        help="Choose one or more rivers to compare. Each river keeps its own color.",
        format_func=lambda river: f"🌊 {river}",
        key="selected_rivers",
        width="stretch",
        wrap=True,
    )
    years = sorted(df["summer_year"].unique())
    year = st.pills(
        "High-water summer",
        years,
        selection_mode="single",
        default=years[-1],
        format_func=lambda value: f"💧 {value}",
        key="selected_year",
        width="stretch",
        wrap=True,
    )
    st.divider()
    st.markdown(
        """
        **How to read this**

        Gauge height is in feet. The gauge-height chart marks each river's own flood stage.

        **Note:** Summer 2025 readings begin June 1, suggesting the highest water probably occurred in May.
        """,
        )

if not selected_rivers:
    st.info("Select at least one river gauge in the sidebar to explore its readings.")
    st.stop()

shown = df[
    df["river"].isin(selected_rivers) & (df["summer_year"] == year)
].sort_values("time")
shown["at_or_above_flood_stage"] = (
    shown["gage_height_ft"] >= shown["flood_stage_ft"]
)
readings_above = int(shown["at_or_above_flood_stage"].sum())
gauges_at_flood_stage = int(
    shown.loc[shown["at_or_above_flood_stage"], "river"].nunique()
)

measurements = {
    "Gauge height": ("gage_height_ft", "Gauge height (feet)", ".2f"),
    "Streamflow": (
        "streamflow_cfs",
        "Streamflow (cubic feet per second)",
        ",.0f",
    ),
    "Flood stage": ("flood_stage_ft", "Flood stage (feet)", ".1f"),
}
river_colors = {
    "Lamoille River": ("#59b8ff", "rgba(89, 184, 255, 0.16)"),
    "Otter Creek": ("#ffc66d", "rgba(255, 198, 109, 0.16)"),
    "White River": ("#d5a0ff", "rgba(213, 160, 255, 0.16)"),
    "Winooski River": ("#4bd2c2", "rgba(75, 210, 194, 0.16)"),
}

st.markdown(
    """
    <div class="river-hero">
      <div class="river-hero-copy">
        <div class="river-eyebrow"><span class="river-pulse"></span> Vermont River Watch</div>
        <h1 class="river-hero-title">How do Vermont rivers rise and fall?</h1>
        <div class="river-hero-subtitle">Follow high water from the gauge to the flood stage.</div>
      </div>
      <svg class="river-hero-art" viewBox="0 0 320 180" role="img" aria-label="Illustration of a river gauge">
        <path d="M6 50 C52 12 96 16 132 48 S214 84 310 36" fill="none" stroke="#91d8d0" stroke-opacity=".22" stroke-width="2"/>
        <path d="M2 72 C50 34 94 38 132 70 S216 106 318 58" fill="none" stroke="#91d8d0" stroke-opacity=".2" stroke-width="2"/>
        <path d="M3 96 C53 59 94 61 134 94 S218 130 318 82" fill="none" stroke="#91d8d0" stroke-opacity=".18" stroke-width="2"/>
        <path d="M12 146 C69 117 105 137 149 112 S229 103 310 132" fill="none" stroke="#348f9a" stroke-width="25" stroke-linecap="round"/>
        <path d="M12 146 C69 117 105 137 149 112 S229 103 310 132" fill="none" stroke="#63d5c7" stroke-opacity=".9" stroke-width="4" stroke-linecap="round"/>
        <path d="M244 24 V105" stroke="#d8eeee" stroke-opacity=".8" stroke-width="4" stroke-linecap="round"/>
        <path d="M236 38 H252 M236 54 H248 M236 70 H252 M236 86 H248" stroke="#d8eeee" stroke-opacity=".72" stroke-width="3" stroke-linecap="round"/>
        <circle cx="244" cy="106" r="7" fill="#ffc66d" stroke="#fff1d2" stroke-width="2"/>
      </svg>
      <div class="river-hero-tag">Historical gauge readings · 2023–2026</div>
    </div>
    """,
    unsafe_allow_html=True,
)
if len(selected_rivers) == 1:
    selected_gauge = shown.iloc[0]
    selection_label = (
        f"{selected_gauge['river']} at {selected_gauge['community']}  •  "
        f"USGS gauge {selected_gauge['station_id']}"
    )
else:
    selection_label = f"{len(selected_rivers)} river gauges selected"
st.caption(
    f"{selection_label}  •  {shown['time'].min():%b %d}–"
    f"{shown['time'].max():%b %d, %Y}"
)

st.markdown(
    f'<div class="info-card">'
    f'This view covers high-water readings from <b>{year}</b>. '
    f"When viewing gauge height, the dashed lines mark each gauge's own flood stage. "
    f'Gauge heights use different reference points, so they are not directly comparable '
    f'between rivers.'
    f'</div>',
    unsafe_allow_html=True,
)

metric_cols = st.columns(4)
if len(selected_rivers) == 1:
    peak_row = shown.loc[shown["gage_height_ft"].idxmax()]
    peak_height = float(peak_row["gage_height_ft"])
    peak_flow = float(peak_row["streamflow_cfs"])
    peak_time = peak_row["time"]
    flood_stage = float(peak_row["flood_stage_ft"])
    net_change = float(shown["gage_height_ft"].iloc[-1] - shown["gage_height_ft"].iloc[0])
    metric_cols[0].metric("Peak gauge height", f"{peak_height:.2f} ft")
    metric_cols[1].metric("Peak streamflow", f"{peak_flow:,.0f} cfs")
    metric_cols[2].metric("Readings at/above flood stage", readings_above)
    metric_cols[3].metric("Net change", f"{net_change:+.2f} ft")

    status_class = "status-card" if peak_height >= flood_stage else "status-card safe"
    status_text = (
        "Flood stage reached"
        if peak_height >= flood_stage
        else "Flood stage not reached"
    )
    st.markdown(
        f'<div class="{status_class}"><b>{status_text}</b> — '
        f"The peak was <b>{peak_height - flood_stage:+.2f} feet</b> relative to flood stage "
        f"on {peak_time:%B %d at %-I:%M %p}.</div>",
        unsafe_allow_html=True,
    )
else:
    metric_cols[0].metric("River gauges selected", len(selected_rivers))
    metric_cols[1].metric("Gauges reaching flood stage", gauges_at_flood_stage)
    metric_cols[2].metric("Readings at/above flood stage", readings_above)
    metric_cols[3].metric("Total readings", len(shown))

chart_tab, table_tab = st.tabs(["Wave charts", "Data"])

with chart_tab:
    st.subheader("Explore a measurement")
    control_cols = st.columns([1.5, 2])
    measurement_options = list(measurements)
    measure_index = control_cols[0].slider(
        "Show one variable",
        min_value=0,
        max_value=len(measurement_options) - 1,
        value=0,
        step=1,
        format="%d",
    )
    measure = measurement_options[measure_index]
    label_cols = control_cols[0].columns(len(measurement_options))
    for index, option in enumerate(measurement_options):
        short_label = {
            "Gauge height": "Gauge height · ft",
            "Streamflow": "Streamflow · cfs",
            "Flood stage": "Flood stage · ft",
        }[option]
        active_class = " active" if index == measure_index else ""
        label_cols[index].markdown(
            f'<div class="variable-label{active_class}">{short_label}</div>',
            unsafe_allow_html=True,
        )
    date_range = control_cols[1].select_slider(
        "Reading window",
        options=shown["time"].drop_duplicates().sort_values().tolist(),
        value=(shown["time"].min(), shown["time"].max()),
        format_func=lambda value: value.strftime("%b %d · %I:%M %p"),
    )
    chart_rows = shown[
        shown["time"].between(date_range[0], date_range[1])
    ].copy()
    value_column, axis_title, number_format = measurements[measure]

    wave_fig = go.Figure()
    for selected_river in selected_rivers:
        river_rows = chart_rows[chart_rows["river"] == selected_river]
        if river_rows.empty:
            continue
        wave_color, fill_color = river_colors[selected_river]
        wave_fig.add_trace(
            go.Scatter(
                x=river_rows["time"],
                y=river_rows[value_column],
                mode="lines+markers",
                name=selected_river,
                line={
                    "color": wave_color,
                    "width": 3.5,
                    "shape": "spline",
                    "smoothing": 0.9,
                },
                marker={
                    "color": wave_color,
                    "size": 5,
                    "line": {
                        "color": "#173b46" if not dark_mode else "#e6f4f4",
                        "width": 1,
                    },
                },
                fill="tozeroy",
                fillcolor=fill_color,
                hovertemplate=(
                    f"{selected_river}<br>%{{x|%b %d, %-I:%M %p}}"
                    f"<br>%{{y:{number_format}}} "
                    f"{axis_title.split('(')[-1].rstrip(')')}<extra></extra>"
                ),
            )
        )
    if measure == "Gauge height":
        for selected_river in selected_rivers:
            river_rows = chart_rows[chart_rows["river"] == selected_river]
            if river_rows.empty:
                continue
            stage = float(river_rows["flood_stage_ft"].iloc[0])
            stage_color = river_colors[selected_river][0]
            wave_fig.add_hline(
                y=stage,
                line_dash="dash",
                line_color=stage_color,
                annotation_text=f"{selected_river} flood stage",
                annotation_position="top left",
                annotation_font_color=stage_color,
            )
    wave_fig.update_layout(
        title=f"{measure}: selected rivers, {year}",
        xaxis_title="Reading date",
        yaxis_title=axis_title,
        template="plotly_dark" if dark_mode else "plotly_white",
        paper_bgcolor=(
            "rgba(7, 26, 39, 0.64)"
            if dark_mode
            else "rgba(248, 252, 251, 0.80)"
        ),
        plot_bgcolor=(
            "rgba(7, 26, 39, 0.28)"
            if dark_mode
            else "rgba(231, 244, 241, 0.78)"
        ),
        font={
            "color": "#e6f4f4" if dark_mode else "#244b54",
            "family": "DM Sans, sans-serif",
        },
        height=440,
        margin={"l": 24, "r": 24, "t": 70, "b": 24},
        hovermode="x unified",
        showlegend=True,
        legend={"orientation": "h", "y": 1.10, "x": 0},
    )
    grid_color = (
        "rgba(202, 229, 232, 0.12)"
        if dark_mode
        else "rgba(55, 112, 115, 0.14)"
    )
    wave_fig.update_xaxes(showgrid=True, gridcolor=grid_color)
    wave_fig.update_yaxes(showgrid=True, gridcolor=grid_color)
    st.plotly_chart(wave_fig, width="stretch")
    st.caption(
        f"Showing {measure.lower()} from {date_range[0]:%b %d} to "
        f"{date_range[1]:%b %d}. Each river has a consistent color; gauge heights "
        f"are relative to each gauge's own reference point."
    )

with table_tab:
    st.subheader("Readings")
    table = shown[
        [
            "river",
            "community",
            "summer_year",
            "reading_time_local",
            "gage_height_ft",
            "streamflow_cfs",
            "flood_stage_ft",
        ]
    ].copy()
    table.columns = [
        "River",
        "Community",
        "Summer",
        "Reading time",
        "Gauge height (ft)",
        "Streamflow (cfs)",
        "Flood stage (ft)",
    ]
    table_colors = (
        {
            "header": "#16465a",
            "header_text": "#effafa",
            "cell": "#0c2938",
            "cell_text": "#e0f0f1",
            "border": "#254657",
            "hover": "#174354",
        }
        if dark_mode
        else {
            "header": "#cce8e4",
            "header_text": "#17404b",
            "cell": "#f7fbfa",
            "cell_text": "#244950",
            "border": "#d2e6e2",
            "hover": "#e2f2ef",
        }
    )
    styled_table = table.style.set_table_styles(
        [
            {
                "selector": "thead th",
                "props": [
                    ("background-color", table_colors["header"]),
                    ("color", table_colors["header_text"]),
                    ("border-color", table_colors["border"]),
                ],
            },
            {
                "selector": "tbody td",
                "props": [
                    ("background-color", table_colors["cell"]),
                    ("color", table_colors["cell_text"]),
                    ("border-color", table_colors["border"]),
                ],
            },
            {
                "selector": "tbody tr:hover td",
                "props": [("background-color", table_colors["hover"])],
            },
        ]
    )
    st.dataframe(styled_table, hide_index=True, width="stretch")

st.caption(
    "Source: USGS river gauge records. These are historical readings, not live flood warnings."
)
