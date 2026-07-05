import streamlit as st

def inject_retro_css():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Press+Start+2P&family=VT323&display=swap');

    /* Global style modifications */
    html, body, [class*="css"], .stApp {
        font-family: 'VT323', monospace !important;
        font-size: 20px;
        background-color: #0F2854 !important;
        color: #BCE7F7 !important;
    }

    /* ===== HIDE SIDEBAR COMPLETELY ===== */
    [data-testid="stSidebar"],
    [data-testid="stSidebarNav"],
    [data-testid="collapsedControl"],
    button[kind="header"],
    .css-1d391kg, .css-1lcbmhc, section[data-testid="stSidebar"] {
        display: none !important;
        visibility: hidden !important;
        width: 0px !important;
        max-width: 0px !important;
    }
    /* Remove the extra padding left that sidebar creates */
    .main .block-container {
        padding-left: 2rem !important;
        padding-right: 2rem !important;
        max-width: 100% !important;
        /* padding-top/bottom managed below */
    }

    /* Titles and Headings */
    h1, .retro-title {
        font-family: 'Press Start 2P', monospace !important;
        color: #BCE7F7 !important;
        text-shadow: 4px 4px 0px #1B4A82;
        text-align: center;
        margin-top: 10px;
        margin-bottom: 20px;
        font-size: 28px !important;
        line-height: 1.4 !important;
    }

    h2, h3, .retro-subtitle {
        font-family: 'Press Start 2P', monospace !important;
        color: #4688C4 !important;
        font-size: 16px !important;
        margin-top: 15px;
        margin-bottom: 10px;
        text-shadow: 2px 2px 0px #051430;
    }

    /* Retro Border Containers (Classic NES Box Style) */
    .retro-box {
        border: 4px double #BCE7F7;
        background-color: #1B4A82;
        padding: 20px;
        margin-bottom: 20px;
        box-shadow: 6px 6px 0px #051430;
        image-rendering: pixelated;
    }

    .retro-accent-box {
        border: 4px double #4688C4;
        background-color: #0F2854;
        padding: 15px;
        margin-bottom: 15px;
        box-shadow: 4px 4px 0px #051430;
        image-rendering: pixelated;
    }

    /* 8-bit Buttons styling */
    div.stButton > button {
        background-color: #1B4A82 !important;
        color: #BCE7F7 !important;
        border: 4px solid #BCE7F7 !important;
        border-radius: 0px !important;
        font-family: 'Press Start 2P', monospace !important;
        font-size: 11px !important;
        padding: 12px 20px !important;
        box-shadow: 5px 5px 0px #051430 !important;
        cursor: pointer !important;
        transition: all 0.05s ease !important;
        width: 100% !important;
        text-transform: uppercase !important;
    }

    div.stButton > button:hover {
        background-color: #4688C4 !important;
        color: #BCE7F7 !important;
        box-shadow: 2px 2px 0px #051430 !important;
        transform: translate(3px, 3px) !important;
        border-color: #BCE7F7 !important;
    }

    div.stButton > button:active {
        transform: translate(5px, 5px) !important;
        box-shadow: 0px 0px 0px #000 !important;
    }

    /* Streamlit widgets overrides to match retro style */
    .stTextInput>div>div>input, .stSelectbox>div>div>div, .stNumberInput>div>div>input, .stTextArea>div>div>textarea {
        background-color: #0F2854 !important;
        color: #BCE7F7 !important;
        border: 3px solid #4688C4 !important;
        border-radius: 0px !important;
        font-family: 'VT323', monospace !important;
        font-size: 22px !important;
        box-shadow: inset 3px 3px 0px #051430 !important;
    }

    .stTextInput>div>div>input:focus, .stSelectbox>div>div>div:focus {
        border-color: #BCE7F7 !important;
    }

    /* ===== PROFESSIONAL HORIZONTAL NAVIGATION BAR ===== */
    .retro-navbar {
        display: flex;
        flex-direction: row;
        width: 100%;
        border: 4px double #BCE7F7;
        box-shadow: 6px 6px 0px #051430;
        margin-bottom: 18px;
        overflow: hidden;
        background-color: #0F2854;
    }

    .retro-navbar a {
        flex: 1;
        display: block;
        text-align: center;
        padding: 13px 4px;
        font-family: 'Press Start 2P', monospace;
        font-size: 11px;
        color: #BCE7F7;
        background-color: #1B4A82;
        border-right: 2px solid #4688C4;
        text-decoration: none;
        cursor: pointer;
        transition: background-color 0.08s, color 0.08s;
        letter-spacing: 0.5px;
        text-transform: uppercase;
        box-sizing: border-box;
    }

    .retro-navbar a:last-child {
        border-right: none;
    }

    .retro-navbar a:hover {
        background-color: #2a5ea0;
        color: #ffffff;
    }

    .retro-navbar a.active {
        background-color: #BCE7F7;
        color: #0F2854;
        font-weight: bold;
        box-shadow: inset 0 -4px 0 #4688C4;
    }

    /* ===== EXECUTION ENGINE BAR ===== */
    .retro-engine-bar {
        display: flex;
        align-items: center;
        gap: 20px;
        background-color: #051430;
        border: 3px solid #4688C4;
        padding: 10px 20px;
        margin-bottom: 18px;
        box-shadow: 4px 4px 0px #051430;
    }

    .retro-engine-label {
        font-family: 'Press Start 2P', monospace;
        font-size: 11px;
        color: #4688C4;
        white-space: nowrap;
        text-shadow: 1px 1px 0px #051430;
        letter-spacing: 0.5px;
    }

    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: #0F2854;
    }

    .stTabs [data-baseweb="tab"] {
        background-color: #1B4A82 !important;
        color: #BCE7F7 !important;
        border: 2px solid #4688C4 !important;
        border-radius: 0px !important;
        padding: 6px 15px !important;
        font-family: 'Press Start 2P', monospace !important;
        font-size: 10px !important;
    }

    .stTabs [aria-selected="true"] {
        background-color: #4688C4 !important;
        border-color: #BCE7F7 !important;
    }

    /* Code Blocks / Outputs */
    pre, code, .stCodeBlock {
        background-color: #051430 !important;
        border: 3px solid #4688C4 !important;
        border-radius: 0px !important;
        font-family: 'VT323', monospace !important;
        color: #BCE7F7 !important;
        font-size: 20px !important;
    }

    /* Custom Header and Footer */
    .retro-header {
        font-family: 'VT323', monospace !important;
        background-color: #1B4A82;
        border-bottom: 4px solid #BCE7F7;
        padding: 15px;
        text-align: center;
        font-size: 18px;
        color: #BCE7F7;
        position: sticky;
        top: 0;
        box-shadow: 0px 4px 0px #051430;
        z-index: 999;
    }

    .retro-footer {
        font-family: 'VT323', monospace !important;
        background-color: #1B4A82;
        border-top: 4px solid #BCE7F7;
        padding: 15px;
        text-align: center;
        font-size: 18px;
        color: #BCE7F7;
        position: fixed;
        left: 0;
        bottom: 0;
        width: 100%;
        box-shadow: 0px -4px 0px #051430;
        z-index: 999;
    }
    
    /* Avoid fixed footer overlapping with content */
    .main .block-container {
        padding-bottom: 120px !important;
        padding-left: 2rem !important;
        padding-right: 2rem !important;
        max-width: 100% !important;
    }

    /* Metric displays */
    [data-testid="stMetricValue"] {
        font-family: 'Press Start 2P', monospace !important;
        font-size: 22px !important;
        color: #BCE7F7 !important;
    }

    [data-testid="stMetricLabel"] {
        font-family: 'VT323', monospace !important;
        font-size: 18px !important;
        color: #4688C4 !important;
    }

    /* Checkbox & Radio */
    .stCheckbox label, .stRadioButton label {
        font-family: 'VT323', monospace !important;
        font-size: 22px !important;
        color: #BCE7F7 !important;
    }

    /* Expander */
    .stHeader {
        background-color: #1B4A82 !important;
        border: 2px solid #4688C4 !important;
        border-radius: 0px !important;
    }
    
    /* Scrollbars */
    ::-webkit-scrollbar {
        width: 12px;
    }
    ::-webkit-scrollbar-track {
        background: #0F2854; 
    }
    ::-webkit-scrollbar-thumb {
        background: #1B4A82; 
        border: 3px solid #0F2854;
    }
    ::-webkit-scrollbar-thumb:hover {
        background: #4688C4; 
    }
    </style>
    """, unsafe_allow_html=True)
