import streamlit as st
import os
import time
from datetime import datetime
from groq import Groq
from dotenv import load_dotenv
from database import init_db, save_check, get_all_checks, get_stats

load_dotenv()
init_db()

st.set_page_config(
    page_title="SehatBot KPK — AI Health Assistant",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Playfair+Display:wght@600;700;800&family=JetBrains+Mono:wght@400;600&display=swap');

:root {
    --bg:          #F5F7FF;
    --surface:     #FFFFFF;
    --border:      #E2E8F8;
    --borderHover: #A5B4FC;

    --indigo:      #4F46E5;
    --indigoDark:  #3730A3;
    --indigoLight: #EEF2FF;
    --indigoGlow:  rgba(79,70,229,0.12);

    --teal:        #0D9488;
    --tealLight:   #F0FDFA;
    --tealGlow:    rgba(13,148,136,0.12);

    --violet:      #7C3AED;
    --violetLight: #F5F3FF;

    --rose:        #E11D48;
    --roseLight:   #FFF1F2;

    --amber:       #D97706;
    --amberLight:  #FFFBEB;

    --emerald:     #059669;
    --emeraldLight:#ECFDF5;

    --text:        #0F172A;
    --textDim:     #334155;
    --textMuted:   #94A3B8;

    --shadow:      0 1px 3px rgba(0,0,0,0.06), 0 4px 16px rgba(0,0,0,0.06);
    --shadowMd:    0 4px 6px rgba(0,0,0,0.05), 0 10px 30px rgba(0,0,0,0.1);
    --shadowLg:    0 20px 60px rgba(79,70,229,0.15);

    --font:        'Inter', sans-serif;
    --display:     'Playfair Display', serif;
    --mono:        'JetBrains Mono', monospace;
    --radius:      16px;
}

*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
html, body, .stApp { background: var(--bg) !important; font-family: var(--font); color: var(--text); }
.main .block-container { padding: 0 2rem 5rem 2rem !important; max-width: 1320px !important; }
#MainMenu, footer, header { visibility: hidden; }

/* ══ SCROLLBAR ══ */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: var(--bg); }
::-webkit-scrollbar-thumb { background: var(--border); border-radius: 3px; }
::-webkit-scrollbar-thumb:hover { background: var(--borderHover); }

/* ══ SIDEBAR ══ */
[data-testid="stSidebar"] {
    background: var(--surface) !important;
    border-right: 1px solid var(--border) !important;
    box-shadow: 4px 0 24px rgba(79,70,229,0.06) !important;
}
[data-testid="stSidebar"] > div { padding: 0 !important; }
[data-testid="stSidebar"] * { color: var(--text) !important; }

.sb-header {
    background: linear-gradient(135deg, #4F46E5 0%, #7C3AED 50%, #0D9488 100%);
    padding: 2rem 1.5rem 1.8rem;
    position: relative; overflow: hidden;
}
.sb-header::before {
    content: '';
    position: absolute; top: -30px; right: -30px;
    width: 120px; height: 120px;
    background: rgba(255,255,255,0.1);
    border-radius: 50%;
}
.sb-header::after {
    content: '';
    position: absolute; bottom: -20px; left: -20px;
    width: 80px; height: 80px;
    background: rgba(255,255,255,0.08);
    border-radius: 50%;
}
.sb-icon-wrap {
    width: 52px; height: 52px;
    background: rgba(255,255,255,0.2);
    backdrop-filter: blur(10px);
    border: 1px solid rgba(255,255,255,0.3);
    border-radius: 14px;
    display: flex; align-items: center; justify-content: center;
    font-size: 1.6rem; margin-bottom: 1rem;
    box-shadow: 0 4px 15px rgba(0,0,0,0.15);
}
.sb-name {
    font-family: var(--display);
    font-size: 1.6rem; font-weight: 800;
    color: #FFFFFF !important; letter-spacing: 1px;
    line-height: 1;
}
.sb-tagline {
    font-size: 0.72rem; color: rgba(255,255,255,0.75) !important;
    margin-top: 4px; letter-spacing: 0.5px;
}

.sb-body { padding: 0; }
.sb-nav { padding: 1rem 1.2rem; border-bottom: 1px solid var(--border); }
.sb-nav-title { font-size: 0.62rem; font-weight: 700; letter-spacing: 2px; text-transform: uppercase; color: var(--textMuted) !important; margin-bottom: 0.6rem; }

.sb-section { padding: 1.2rem; border-bottom: 1px solid var(--border); }
.sb-section-title { font-size: 0.62rem; font-weight: 700; letter-spacing: 2px; text-transform: uppercase; color: var(--textMuted) !important; margin-bottom: 0.9rem; }

.stat-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }
.stat-card {
    background: var(--bg); border: 1px solid var(--border);
    border-radius: 12px; padding: 0.9rem; text-align: center;
    transition: all 0.2s;
}
.stat-card:hover { border-color: var(--borderHover); transform: translateY(-1px); }
.stat-val { font-family: var(--display); font-size: 2rem; font-weight: 800; line-height: 1; }
.stat-val.indigo { color: var(--indigo) !important; }
.stat-val.rose   { color: var(--rose) !important; }
.stat-val.amber  { color: var(--amber) !important; }
.stat-val.emerald{ color: var(--emerald) !important; }
.stat-lbl { font-size: 0.63rem; color: var(--textMuted) !important; margin-top: 3px; text-transform: uppercase; letter-spacing: 1px; font-weight: 600; }

.tip-row {
    display: flex; gap: 10px; align-items: flex-start;
    padding: 0.6rem 0; border-bottom: 1px solid var(--border);
    font-size: 0.8rem; line-height: 1.5; color: var(--textDim) !important;
}
.tip-row:last-child { border-bottom: none; }

.sb-footer { padding: 1rem 1.2rem; text-align: center; font-size: 0.7rem; color: var(--textMuted) !important; line-height: 1.8; }

/* ══ TOPBAR ══ */
.topbar {
    background: rgba(255,255,255,0.85);
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
    border-bottom: 1px solid var(--border);
    padding: 0.9rem 2rem;
    display: flex; align-items: center; justify-content: space-between;
    margin: 0 -2rem 2.5rem -2rem;
    position: sticky; top: 0; z-index: 100;
    box-shadow: 0 1px 20px rgba(79,70,229,0.08);
}
.live-pill {
    display: inline-flex; align-items: center; gap: 7px;
    background: linear-gradient(135deg, var(--indigoLight), var(--tealLight));
    border: 1px solid var(--borderHover);
    color: var(--indigo) !important; font-size: 0.7rem; font-weight: 700;
    letter-spacing: 1px; text-transform: uppercase;
    padding: 5px 12px; border-radius: 20px;
}
.pulse-dot {
    width: 7px; height: 7px; border-radius: 50%;
    background: var(--emerald); animation: blink 2s infinite;
}
@keyframes blink { 0%,100%{opacity:1} 50%{opacity:0.3} }
.topbar-name { font-family: var(--display); font-size: 1rem; font-weight: 800; color: var(--text) !important; letter-spacing: 0.5px; }
.topbar-sub { font-size: 0.72rem; color: var(--textMuted) !important; }
.model-chip {
    font-family: var(--mono); font-size: 0.65rem; font-weight: 600;
    color: var(--indigo) !important;
    background: var(--indigoLight); border: 1px solid var(--borderHover);
    padding: 5px 12px; border-radius: 8px; letter-spacing: 0.5px;
}

/* ══ HERO ══ */
.hero {
    background: linear-gradient(135deg, #4F46E5 0%, #6D28D9 40%, #0D9488 100%);
    border-radius: 20px;
    padding: 2.2rem 2.8rem;
    margin-bottom: 2rem;
    position: relative; overflow: hidden;
    box-shadow: var(--shadowLg);
}
.hero::before {
    content: '';
    position: absolute; top: -100px; right: -100px;
    width: 400px; height: 400px;
    background: radial-gradient(circle, rgba(255,255,255,0.1) 0%, transparent 65%);
    border-radius: 50%;
}
.hero::after {
    content: '';
    position: absolute; bottom: -80px; left: 30%;
    width: 300px; height: 300px;
    background: radial-gradient(circle, rgba(13,148,136,0.25) 0%, transparent 65%);
    border-radius: 50%;
}
.hero-tag {
    display: inline-flex; align-items: center; gap: 8px;
    background: rgba(255,255,255,0.15);
    border: 1px solid rgba(255,255,255,0.25);
    color: rgba(255,255,255,0.9) !important;
    font-family: var(--mono); font-size: 0.7rem; letter-spacing: 2px; text-transform: uppercase;
    padding: 6px 14px; border-radius: 20px; margin-bottom: 1.5rem;
}
.hero-tag-dot { width: 6px; height: 6px; border-radius: 50%; background: #34D399; }

.hero-title {
    font-family: var(--display);
    font-size: 2.0rem;
    font-weight: 700; line-height: 1.3;
    color: #FFFFFF !important; letter-spacing: 0.3px;
    margin-bottom: 1rem;
}
.hero-title .accent { color: #A7F3D0 !important; }
.hero-title .accent2 { color: #C4B5FD !important; }

.hero-sub {
    font-size: 0.95rem; color: rgba(255,255,255,0.82) !important;
    max-width: 560px; line-height: 1.75; margin-bottom: 1.8rem;
}

.hero-pills { display: flex; gap: 10px; flex-wrap: wrap; margin-bottom: 2rem; }
.hero-pill {
    display: inline-flex; align-items: center; gap: 7px;
    background: rgba(255,255,255,0.12);
    border: 1px solid rgba(255,255,255,0.2);
    color: rgba(255,255,255,0.9) !important;
    font-size: 0.8rem; font-weight: 600;
    padding: 7px 14px; border-radius: 20px;
}

.hero-kpi-row {
    display: flex; gap: 0; flex-wrap: wrap;
    background: rgba(255,255,255,0.1);
    border: 1px solid rgba(255,255,255,0.18);
    border-radius: 16px; overflow: hidden;
    width: fit-content; backdrop-filter: blur(10px);
}
.kpi-item { padding: 1rem 2rem; border-right: 1px solid rgba(255,255,255,0.15); text-align: center; }
.kpi-item:last-child { border-right: none; }
.kpi-num { font-family: var(--display); font-size: 1.9rem; font-weight: 800; color: #FFFFFF !important; line-height: 1; }
.kpi-lbl { font-size: 0.65rem; color: rgba(255,255,255,0.65) !important; margin-top: 4px; text-transform: uppercase; letter-spacing: 1px; font-weight: 600; }

/* ══ SECTION LABELS ══ */
.sec-label {
    display: flex; align-items: center; gap: 10px;
    font-family: var(--mono); font-size: 0.65rem; font-weight: 600;
    color: var(--textMuted) !important; letter-spacing: 3px; text-transform: uppercase;
    margin-bottom: 1rem;
}
.sec-label::before { content: ''; width: 4px; height: 16px; background: linear-gradient(to bottom, var(--indigo), var(--teal)); border-radius: 2px; }
.sec-label::after { content: ''; flex: 1; height: 1px; background: var(--border); }

/* ══ PANELS ══ */
.panel {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 20px;
    padding: 2rem; margin-bottom: 1.5rem;
    box-shadow: var(--shadow);
    transition: all 0.25s;
}
.panel:hover { box-shadow: var(--shadowMd); border-color: var(--borderHover); }

.panel-title {
    font-family: var(--display); font-size: 1rem; font-weight: 800;
    color: var(--text) !important; letter-spacing: 0.5px; margin-bottom: 1.4rem;
    display: flex; align-items: center; gap: 8px;
}

/* ══ FORM ══ */
.stTextArea textarea, .stTextInput input {
    background: var(--bg) !important; color: var(--text) !important;
    border: 1.5px solid var(--border) !important; border-radius: 12px !important;
    font-family: var(--font) !important; font-size: 0.95rem !important;
    transition: all 0.2s !important; padding: 12px !important;
}
.stTextArea textarea:focus, .stTextInput input:focus {
    border-color: var(--indigo) !important;
    box-shadow: 0 0 0 4px var(--indigoGlow) !important;
    background: #FFFFFF !important;
}
.stSelectbox > div > div, .stNumberInput > div > div > input {
    background: var(--bg) !important; color: var(--text) !important;
    border: 1.5px solid var(--border) !important; border-radius: 12px !important;
}
label {
    color: var(--textMuted) !important; font-size: 0.7rem !important;
    font-weight: 700 !important; letter-spacing: 1.5px !important;
    text-transform: uppercase !important;
}

/* ══ VOICE BOX ══ */
.voice-box {
    background: linear-gradient(135deg, var(--indigoLight), var(--tealLight));
    border: 2px dashed var(--borderHover);
    border-radius: 14px; padding: 1.5rem;
    text-align: center; margin: 0.8rem 0;
}
.voice-icon { font-size: 2.5rem; margin-bottom: 0.5rem; }
.voice-text { font-size: 0.85rem; color: var(--textDim) !important; line-height: 1.6; }

/* ══ ANALYZE BUTTON ══ */
.stButton > button {
    background: linear-gradient(135deg, var(--indigo) 0%, var(--violet) 50%, var(--teal) 100%) !important;
    color: #FFFFFF !important; border: none !important; border-radius: 12px !important;
    font-family: var(--font) !important; font-size: 0.95rem !important;
    font-weight: 700 !important; letter-spacing: 0.5px !important;
    padding: 1rem 2rem !important; width: 100% !important;
    margin-top: 0.8rem !important;
    box-shadow: 0 4px 20px rgba(79,70,229,0.4) !important;
    transition: all 0.3s !important;
}
.stButton > button:hover {
    box-shadow: 0 8px 35px rgba(79,70,229,0.55), 0 2px 8px rgba(0,0,0,0.15) !important;
    transform: translateY(-2px) !important;
}
.stButton > button:active { transform: translateY(0) !important; }

/* ══ STEP GUIDE ══ */
.step {
    display: flex; gap: 14px; align-items: flex-start;
    padding: 1rem 0; border-bottom: 1px solid var(--border);
}
.step:last-child { border-bottom: none; padding-bottom: 0; }
.step-badge {
    width: 34px; height: 34px; flex-shrink: 0;
    border-radius: 10px; display: flex; align-items: center; justify-content: center;
    font-family: var(--mono); font-size: 0.75rem; font-weight: 700;
}
.step-badge.s1 { background: var(--indigoLight); color: var(--indigo) !important; border: 1.5px solid var(--borderHover); }
.step-badge.s2 { background: var(--violetLight); color: var(--violet) !important; border: 1.5px solid #DDD6FE; }
.step-badge.s3 { background: var(--tealLight);   color: var(--teal) !important;   border: 1.5px solid #99F6E4; }
.step-badge.s4 { background: var(--amberLight);  color: var(--amber) !important;  border: 1.5px solid #FDE68A; }
.step-badge.s5 { background: var(--emeraldLight);color: var(--emerald) !important;border: 1.5px solid #6EE7B7; }
.step-info .st { font-size: 0.9rem; font-weight: 700; color: var(--text) !important; margin-bottom: 3px; }
.step-info .sd { font-size: 0.79rem; color: var(--textMuted) !important; line-height: 1.5; }

/* ══ SEVERITY CARDS ══ */
.sev-row { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 10px; margin-top: 1rem; }
.sev-card {
    border-radius: 14px; padding: 1.1rem; text-align: center;
    border: 1.5px solid; transition: transform 0.2s;
}
.sev-card:hover { transform: translateY(-2px); }
.sev-card.e { background: linear-gradient(135deg, #FFF1F2, #FFE4E6); border-color: #FECDD3; }
.sev-card.s { background: linear-gradient(135deg, #FFFBEB, #FEF3C7); border-color: #FDE68A; }
.sev-card.m { background: linear-gradient(135deg, #ECFDF5, #D1FAE5); border-color: #6EE7B7; }
.sev-em { font-size: 1.6rem; }
.sev-nm { font-family: var(--mono); font-size: 0.65rem; font-weight: 700; letter-spacing: 1.5px; margin-top: 7px; }
.sev-ds { font-size: 0.7rem; color: var(--textMuted) !important; margin-top: 3px; }
.sev-card.e .sev-nm { color: var(--rose) !important; }
.sev-card.s .sev-nm { color: var(--amber) !important; }
.sev-card.m .sev-nm { color: var(--emerald) !important; }

/* ══ RESULT BOX ══ */
.result-card {
    border-radius: 20px; padding: 2.2rem;
    margin: 1.8rem 0; box-shadow: var(--shadowMd);
    position: relative; overflow: hidden;
}
.result-card::before {
    content: ''; position: absolute;
    top: 0; left: 0; right: 0; height: 4px;
}
.result-card.emergency {
    background: linear-gradient(135deg, #FFF1F2, #FFF5F5);
    border: 1.5px solid #FECDD3;
}
.result-card.emergency::before { background: linear-gradient(90deg, var(--rose), #FB7185); }
.result-card.serious {
    background: linear-gradient(135deg, #FFFBEB, #FEFCE8);
    border: 1.5px solid #FDE68A;
}
.result-card.serious::before { background: linear-gradient(90deg, var(--amber), #FBBF24); }
.result-card.minor {
    background: linear-gradient(135deg, #ECFDF5, #F0FDF4);
    border: 1.5px solid #6EE7B7;
}
.result-card.minor::before { background: linear-gradient(90deg, var(--emerald), #34D399); }

.result-level {
    font-family: var(--display); font-size: 1.6rem; font-weight: 700;
    letter-spacing: 0.5px; line-height: 1.2; margin-bottom: 6px;
}
.result-action { font-size: 0.9rem; color: var(--textDim) !important; font-weight: 600; margin-bottom: 1.5rem; }
.result-divider { height: 1px; background: var(--border); margin-bottom: 1.2rem; }
.result-body {
    font-size: 0.93rem; color: var(--textDim) !important;
    line-height: 1.95; white-space: pre-wrap;
}

/* ══ HISTORY ══ */
.hist-card {
    display: flex; align-items: center; gap: 14px;
    background: var(--surface); border: 1px solid var(--border);
    border-radius: 14px; padding: 0.9rem 1.3rem;
    margin-bottom: 0.7rem; box-shadow: var(--shadow);
    transition: all 0.2s;
}
.hist-card:hover { border-color: var(--borderHover); box-shadow: var(--shadowMd); transform: translateX(3px); }
.hist-time { font-family: var(--mono); font-size: 0.7rem; color: var(--textMuted) !important; flex-shrink: 0; }
.hist-sym { font-size: 0.84rem; color: var(--textDim) !important; flex: 1; }
.badge {
    font-family: var(--mono); font-size: 0.62rem; font-weight: 700;
    letter-spacing: 1px; text-transform: uppercase;
    padding: 4px 11px; border-radius: 20px; flex-shrink: 0;
    border: 1.5px solid;
}
.badge.emergency { background: #FFF1F2; color: var(--rose) !important;    border-color: #FECDD3; }
.badge.serious   { background: #FFFBEB; color: var(--amber) !important;   border-color: #FDE68A; }
.badge.minor     { background: #ECFDF5; color: var(--emerald) !important; border-color: #6EE7B7; }

/* ══ ADMIN ══ */
.admin-row {
    display: flex; align-items: flex-start; gap: 14px;
    padding: 1.1rem 1.3rem; background: var(--surface);
    border: 1px solid var(--border); border-radius: 14px;
    margin-bottom: 0.7rem; box-shadow: var(--shadow);
    transition: all 0.2s;
}
.admin-row:hover { border-color: var(--borderHover); }
.admin-id { font-family: var(--mono); font-size: 0.72rem; color: var(--textMuted) !important; flex-shrink: 0; padding-top: 2px; }
.admin-info { flex: 1; font-size: 0.83rem; color: var(--textDim) !important; line-height: 1.7; }
.admin-info b { color: var(--text) !important; }

/* ══ DISCLAIMER ══ */
.disclaimer {
    text-align: center; font-size: 0.75rem; color: var(--textMuted) !important;
    padding: 1.8rem; border: 1px solid var(--border);
    margin-top: 2rem; line-height: 1.9;
    background: var(--surface); border-radius: 18px; box-shadow: var(--shadow);
}

hr { border-color: var(--border) !important; margin: 1.5rem 0 !important; }
</style>
""", unsafe_allow_html=True)

# ── Session state ──
for k, v in [("history", []), ("page", "main")]:
    if k not in st.session_state: st.session_state[k] = v

# ══════════════════════════════════════════════════════════════
# SIDEBAR
# ══════════════════════════════════════════════════════════════
with st.sidebar:
    st.markdown("""
    <div class='sb-header'>
        <div class='sb-icon-wrap'>🩺</div>
        <div class='sb-name'>SehatBot</div>
        <div class='sb-tagline'>KPK · AI-Powered Health Assistant</div>
    </div>""", unsafe_allow_html=True)

    st.markdown("<div class='sb-section'>", unsafe_allow_html=True)
    st.markdown("<div class='sb-section-title'>🌐 Language / ژبه / زبان</div>", unsafe_allow_html=True)
    language = st.selectbox("lang", ["English", "Urdu / اردو", "Pashto / پښتو"], label_visibility="collapsed")
    st.markdown("</div>", unsafe_allow_html=True)

    stats = get_stats()
    st.markdown(f"""
    <div class='sb-section'>
        <div class='sb-section-title'>📊 Database Stats</div>
        <div class='stat-grid'>
            <div class='stat-card'>
                <div class='stat-val indigo'>{stats['total']}</div>
                <div class='stat-lbl'>Total</div>
            </div>
            <div class='stat-card'>
                <div class='stat-val rose'>{stats['emergency']}</div>
                <div class='stat-lbl'>Emergency</div>
            </div>
            <div class='stat-card'>
                <div class='stat-val amber'>{stats['serious']}</div>
                <div class='stat-lbl'>Serious</div>
            </div>
            <div class='stat-card'>
                <div class='stat-val emerald'>{stats['minor']}</div>
                <div class='stat-lbl'>Minor</div>
            </div>
        </div>
    </div>""", unsafe_allow_html=True)

    st.markdown("""
    <div class='sb-section'>
        <div class='sb-section-title'>💡 Health Tips</div>
        <div class='tip-row'><span>🚰</span><span>Drink 8 glasses of water every day to stay hydrated</span></div>
        <div class='tip-row'><span>😴</span><span>7–8 hours of sleep strengthens your immune system</span></div>
        <div class='tip-row'><span>🚨</span><span>Call <b style='color:#E11D48'>1122</b> for any life-threatening emergency</span></div>
        <div class='tip-row'><span>💊</span><span>Never self-medicate — always consult a real doctor</span></div>
        <div class='tip-row'><span>🏃</span><span>30 minutes of walking daily prevents many diseases</span></div>
    </div>""", unsafe_allow_html=True)

    st.markdown("<div class='sb-nav'>", unsafe_allow_html=True)
    st.markdown("<div class='sb-nav-title'>Navigation</div>", unsafe_allow_html=True)
    if st.button("🏠  Patient View"):
        st.session_state.page = "main"
        st.rerun()
    if st.button("🔐  Admin Dashboard"):
        st.session_state.page = "admin"
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("""
    <div class='sb-footer'>
        Built with ❤️ by <b style='color:#4F46E5'>Mashal Khan</b><br>
        PSEB Intern · Wibbow Technologies<br>
        <span style='color:#CBD5E1'>Groq · Llama 3.3 · 70B · Whisper</span>
    </div>""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
# ADMIN PAGE
# ══════════════════════════════════════════════════════════════
if st.session_state.page == "admin":
    st.markdown("""
    <div class='topbar'>
        <div style='display:flex;align-items:center;gap:16px'>
            <div class='live-pill'>🔐 Admin Mode</div>
            <div>
                <div class='topbar-name'>Admin Dashboard</div>
                <div class='topbar-sub'>Secure patient records viewer</div>
            </div>
        </div>
        <div class='model-chip'>SEHATBOT · DB VIEW</div>
    </div>""", unsafe_allow_html=True)

    pwd = st.text_input("Enter Admin Password", type="password", placeholder="Password required to view records...")
    ADMIN_PASSWORD = "sehatbot2024"

    if pwd == ADMIN_PASSWORD:
        stats = get_stats()
        st.markdown(f"""
        <div style='display:flex;gap:1rem;margin-bottom:2rem;flex-wrap:wrap'>
            <div class='stat-card' style='flex:1;min-width:130px'>
                <div class='stat-val indigo'>{stats['total']}</div>
                <div class='stat-lbl'>Total Checks</div>
            </div>
            <div class='stat-card' style='flex:1;min-width:130px'>
                <div class='stat-val rose'>{stats['emergency']}</div>
                <div class='stat-lbl'>Emergency</div>
            </div>
            <div class='stat-card' style='flex:1;min-width:130px'>
                <div class='stat-val amber'>{stats['serious']}</div>
                <div class='stat-lbl'>Serious</div>
            </div>
            <div class='stat-card' style='flex:1;min-width:130px'>
                <div class='stat-val emerald'>{stats['minor']}</div>
                <div class='stat-lbl'>Minor</div>
            </div>
        </div>""", unsafe_allow_html=True)

        st.markdown("<div class='sec-label'>All Patient Records</div>", unsafe_allow_html=True)
        rows = get_all_checks()
        if not rows:
            st.info("No records yet. Records appear after patients use the app.")
        else:
            for row in rows:
                rid, ts, age, gender, duration, lang, symptoms, existing, level, result = row
                cond_str = f" · {existing}" if existing else ""
                st.markdown(f"""
                <div class='admin-row'>
                    <div class='admin-id'>#{rid}</div>
                    <div class='admin-info'>
                        <b>{ts}</b> — {age}yr {gender} — {lang} — {duration}{cond_str}<br>
                        <b>Symptoms:</b> {symptoms[:120]}{"..." if len(symptoms)>120 else ""}<br>
                        <b>Result:</b> {result[:200]}{"..." if len(result)>200 else ""}
                    </div>
                    <span class='badge {level}'>{level.upper()}</span>
                </div>""", unsafe_allow_html=True)
    elif pwd:
        st.error("❌ Wrong password.")
    else:
        st.info("ℹ️ Enter admin password to view patient records.")
    st.stop()

# ══════════════════════════════════════════════════════════════
# MAIN PAGE — TOPBAR
# ══════════════════════════════════════════════════════════════
st.markdown("""
<div class='topbar'>
    <div style='display:flex;align-items:center;gap:16px'>
        <div class='live-pill'><div class='pulse-dot'></div> Live AI</div>
        <div>
            <div class='topbar-name'>SehatBot KPK</div>
            <div class='topbar-sub'>AI Symptom Analysis · English · اردو · پښتو</div>
        </div>
    </div>
    <div class='model-chip'>LLAMA 3.3 · 70B</div>
</div>""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
# HERO
# ══════════════════════════════════════════════════════════════
st.markdown("""
<div class='hero'>
    <div style='display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:2rem'>
        <div style='flex:1; min-width:280px'>
            <div class='hero-tag'>
                <div class='hero-tag-dot'></div>
                KPK AI Healthcare Initiative &nbsp;·&nbsp; Free &nbsp;·&nbsp; 24/7
            </div>
            <div class='hero-title'>
                Intelligent Symptom Analysis<br>
                <span class='accent'>for KPK Healthcare</span>
            </div>
            <div class='hero-sub'>
                A clinical-grade AI assistant that evaluates patient symptoms in
                <b style='color:#A7F3D0'>English</b>,
                <b style='color:#C4B5FD'>Urdu</b>, and
                <b style='color:#FDE68A'>Pashto</b> — delivering structured medical
                guidance instantly, 24 hours a day.
            </div>
            <div class='hero-pills'>
                <div class='hero-pill'>🎤 Voice Input</div>
                <div class='hero-pill'>🌐 3 Languages</div>
                <div class='hero-pill'>💾 Auto Save</div>
                <div class='hero-pill'>🔐 Admin Panel</div>
            </div>
        </div>
        <div class='hero-kpi-row'>
            <div class='kpi-item'><div class='kpi-num'>24/7</div><div class='kpi-lbl'>Available</div></div>
            <div class='kpi-item'><div class='kpi-num'>3</div><div class='kpi-lbl'>Languages</div></div>
            <div class='kpi-item'><div class='kpi-num'>70B</div><div class='kpi-lbl'>AI Model</div></div>
            <div class='kpi-item'><div class='kpi-num'>1122</div><div class='kpi-lbl'>Emergency</div></div>
        </div>
    </div>
</div>""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
# MAIN LAYOUT
# ══════════════════════════════════════════════════════════════
left, right = st.columns([1.15, 0.85], gap="large")

with left:
    st.markdown("<div class='sec-label'>Patient Input</div>", unsafe_allow_html=True)
    st.markdown("<div class='panel'>", unsafe_allow_html=True)
    st.markdown("<div class='panel-title'>📋 Enter Your Information</div>", unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    with c1: age = st.number_input("Age", min_value=1, max_value=120, value=25)
    with c2: gender = st.selectbox("Gender", ["Male", "Female", "Other"])
    with c3: duration = st.selectbox("Duration", ["Since Today", "2–3 Days", "1 Week", "1+ Month"])

    method = st.radio("Input Method", ["⌨️ Type", "🎤 Voice"], horizontal=True, label_visibility="collapsed")
    symptoms = ""

    if method == "⌨️ Type":
        ph = {
            "English": "Example: I have sharp chest pain, difficulty breathing and sweating since 2 hours...",
            "Urdu / اردو": "مثال: مجھے دو گھنٹے سے سینے میں تیز درد اور سانس لینے میں دشواری ہے...",
            "Pashto / پښتو": "مثال: زما د دوو ساعتونو راهيسې سينه درد کوي او ساه اخستل ستونزمن دي..."
        }
        symptoms = st.text_area("Describe Symptoms / علامات / نښې", placeholder=ph.get(language, ""), height=165)
    else:
        st.markdown("""
        <div class='voice-box'>
            <div class='voice-icon'>🎤</div>
            <div class='voice-text'>
                <b>Upload a voice recording of your symptoms</b><br>
                Speak naturally in English, Urdu or Pashto<br>
                Supported: MP3, WAV, M4A, OGG
            </div>
        </div>""", unsafe_allow_html=True)
        audio = st.file_uploader("Upload Audio", type=["mp3","wav","m4a","ogg"], label_visibility="collapsed")
        if audio:
            st.audio(audio)
            api_key = os.getenv("GROQ_API_KEY")
            if api_key:
                with st.spinner("🎧 Transcribing voice..."):
                    try:
                        client = Groq(api_key=api_key)
                        t = client.audio.transcriptions.create(
                            file=(audio.name, audio.read()),
                            model="whisper-large-v3",
                            language="en" if language == "English" else None
                        )
                        symptoms = t.text
                        st.success(f"✅ Transcribed: *{symptoms}*")
                    except Exception as e:
                        st.error(f"❌ Transcription failed: {str(e)}")

    existing = st.text_input("Existing Conditions (optional)", placeholder="e.g. Diabetes, Blood Pressure, Heart Disease, Pregnant...")
    st.markdown("</div>", unsafe_allow_html=True)
    btn = st.button("⚡  ANALYZE MY SYMPTOMS")

with right:
    st.markdown("<div class='sec-label'>How It Works</div>", unsafe_allow_html=True)
    st.markdown("<div class='panel'>", unsafe_allow_html=True)
    st.markdown("<div class='panel-title'>⚡ 5 Simple Steps</div>", unsafe_allow_html=True)
    st.markdown("""
    <div class='step'><div class='step-badge s1'>01</div><div class='step-info'><div class='st'>Enter or Speak Symptoms</div><div class='sd'>Type or upload voice in English, Urdu or Pashto</div></div></div>
    <div class='step'><div class='step-badge s2'>02</div><div class='step-info'><div class='st'>AI Instantly Analyzes</div><div class='sd'>Llama 3.3 70B processes using medical knowledge</div></div></div>
    <div class='step'><div class='step-badge s3'>03</div><div class='step-info'><div class='st'>Get Severity Level</div><div class='sd'>Emergency 🔴, Serious 🟡, or Minor 🟢 with conditions</div></div></div>
    <div class='step'><div class='step-badge s4'>04</div><div class='step-info'><div class='st'>Follow Clear Steps</div><div class='sd'>Numbered actions — exactly what to do right now</div></div></div>
    <div class='step'><div class='step-badge s5'>05</div><div class='step-info'><div class='st'>Saved to Database</div><div class='sd'>Check stored securely for doctor review in admin panel</div></div></div>
    """, unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<div class='sec-label'>Severity Guide</div>", unsafe_allow_html=True)
    st.markdown("""
    <div class='sev-row'>
        <div class='sev-card e'><div class='sev-em'>🔴</div><div class='sev-nm'>Emergency</div><div class='sev-ds'>Call 1122 immediately</div></div>
        <div class='sev-card s'><div class='sev-em'>🟡</div><div class='sev-nm'>Serious</div><div class='sev-ds'>See doctor today</div></div>
        <div class='sev-card m'><div class='sev-em'>🟢</div><div class='sev-nm'>Minor</div><div class='sev-ds'>Home care is fine</div></div>
    </div>""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
# ANALYSIS
# ══════════════════════════════════════════════════════════════
if btn:
    if not symptoms.strip():
        st.warning("⚠️ Please describe your symptoms before analyzing.")
    else:
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            st.error("❌ GROQ_API_KEY not found in .env file.")
        else:
            with st.spinner("🤖 Analyzing with Llama 3.3 70B..."):
                time.sleep(0.3)
                try:
                    client = Groq(api_key=api_key)
                    lang_note = {"Urdu / اردو": "Respond entirely in Urdu.", "Pashto / پښتو": "Respond entirely in Pashto."}.get(language, "Respond in English.")
                    cond_note = f"\nExisting conditions: {existing}" if existing.strip() else ""

                    prompt = f"""You are SehatBot — a professional AI medical assistant for KPK, Pakistan.
Analyze carefully. Respond in EXACTLY this format:

LEVEL: [EMERGENCY or SERIOUS or MINOR]

🔍 ASSESSMENT:
[2-3 sentences — what symptoms likely indicate and why this severity]

⚠️ POSSIBLE CONDITIONS:
[2-3 specific conditions with one-line explanation each]

✅ WHAT TO DO NOW:
[5 numbered specific actionable steps]

💊 HOME CARE TIPS:
[If MINOR: 3-4 practical home tips. If EMERGENCY or SERIOUS: write "Seek immediate medical care — do not attempt home treatment."]

⚕️ MEDICAL DISCLAIMER:
[One sentence: this is AI guidance — consult a real doctor]

Patient: {age} years old, {gender}, symptoms since {duration}
Symptoms: {symptoms}{cond_note}
{lang_note}"""

                    resp = client.chat.completions.create(
                        model="llama-3.3-70b-versatile",
                        messages=[{"role": "user", "content": prompt}],
                        max_tokens=1400, temperature=0.15
                    )
                    result = resp.choices[0].message.content
                    ru = result.upper()

                    if "LEVEL: EMERGENCY" in ru:
                        level, css = "emergency", "emergency"
                        label, action, color = "🔴 EMERGENCY", "Go to hospital immediately — Call 1122 now", "#E11D48"
                    elif "LEVEL: SERIOUS" in ru:
                        level, css = "serious", "serious"
                        label, action, color = "🟡 SERIOUS", "Visit a doctor or hospital today — Do not delay", "#D97706"
                    else:
                        level, css = "minor", "minor"
                        label, action, color = "🟢 MINOR", "Can be managed at home — Monitor carefully", "#059669"

                    save_check(age, gender, duration, language, symptoms, existing, level, result)

                    st.session_state.history.insert(0, {
                        "time": datetime.now().strftime("%H:%M"),
                        "sym": symptoms[:50] + "…" if len(symptoms) > 50 else symptoms,
                        "level": level, "label": label
                    })
                    st.session_state.history = st.session_state.history[:6]

                    st.markdown(f"""
                    <div class='result-card {css}'>
                        <div class='result-level' style='color:{color}'>{label}</div>
                        <div class='result-action'>{action}</div>
                        <div class='result-divider'></div>
                        <div class='result-body'>{result}</div>
                    </div>""", unsafe_allow_html=True)

                    if level == "emergency":
                        st.error("🚨 CALL 1122 NOW — Go to the nearest emergency room immediately!")

                    st.success("✅ This check has been saved to the database.")

                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")

# ══════════════════════════════════════════════════════════════
# HISTORY
# ══════════════════════════════════════════════════════════════
if st.session_state.history:
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("<div class='sec-label'>Recent Checks This Session</div>", unsafe_allow_html=True)
    for h in st.session_state.history:
        st.markdown(f"""
        <div class='hist-card'>
            <div class='hist-time'>{h['time']}</div>
            <div class='hist-sym'>{h['sym']}</div>
            <div class='badge {h["level"]}'>{h['label']}</div>
        </div>""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
# DISCLAIMER
# ══════════════════════════════════════════════════════════════
st.markdown("""
<div class='disclaimer'>
    ⚕️ <b>Medical Disclaimer:</b> SehatBot is an AI-powered guidance tool only.
    It does not replace professional medical advice, diagnosis, or treatment.
    Always consult a qualified doctor. In emergencies call
    <b style='color:#E11D48'>1122</b> immediately.<br><br>
    یہ آلہ صرف رہنمائی کے لیے ہے — یہ ڈاکٹر کا متبادل نہیں — ہنگامی صورت میں 1122 پر کال کریں<br>
    <span style='font-size:0.7rem;color:#CBD5E1'>دا وسیله یوازې د لارښوونې لپاره ده — د بیړني حالت کې 1122 ته زنګ ووهئ</span>
</div>""", unsafe_allow_html=True)
