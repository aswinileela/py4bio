"""
Python for Biologists — AI Tutor
Modules 1-10 | Student login | Supabase leaderboard | Lesson + Exercise tabs
"""
import html as _html
import re
import streamlit as st
from streamlit_ace import st_ace
import plotly.graph_objects as go
import pandas as pd
import numpy as np

from data.exercises import MODULES
from data.lessons import LESSONS
from utils.code_runner import run_code, check_answer, friendly_error
from utils.ai_tutor import get_feedback, get_qa_answer, ollama_available
from utils.leaderboard import record_completion, get_leaderboard, get_student_detail

# ─── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Python for Biologists — AI Tutor",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Theme ────────────────────────────────────────────────────────────────────
# Colours below are theme-neutral (translucent tints + inherited text colour), so every
# box stays readable whichever of Streamlit's Light / Dark / System themes is active.
def _theme_type() -> str:
    try:
        t = st.context.theme.type
        return t if t in ("light", "dark") else "dark"
    except Exception:
        return "dark"


IS_DARK = _theme_type() == "dark"
ACE_THEME = "monokai" if IS_DARK else "github"
PLOTLY_TEMPLATE = "plotly_dark" if IS_DARK else "plotly_white"

TEXT_SCALES = [0.85, 1.0, 1.15, 1.3]          # index 1 (100%) is the default look
_idx = min(max(int(st.session_state.get("text_scale_idx", 1)), 0), len(TEXT_SCALES) - 1)
SCALE = TEXT_SCALES[_idx]


def _r(v: float) -> str:
    return f"{v * SCALE:.3f}rem"


def _scaled_css() -> str:
    """Reading sizes, multiplied by the student's chosen text scale."""
    return f"""<style>
[data-testid="stMain"] [data-testid="stMarkdownContainer"] p,
[data-testid="stMain"] [data-testid="stMarkdownContainer"] li{{font-size:{_r(1.18)};line-height:1.75;}}
[data-testid="stMain"] [data-testid="stMarkdownContainer"] code{{font-size:{_r(1.05)};}}
[data-testid="stMain"] [data-testid="stCode"] code, [data-testid="stMain"] [data-testid="stCode"] pre{{font-size:{_r(1.15)} !important;line-height:1.6 !important;}}
[data-testid="stMain"] [data-testid="stMarkdownContainer"] h3{{font-size:{_r(1.7)};}}
[data-testid="stMain"] [data-testid="stMarkdownContainer"] h2{{font-size:{_r(2.0)};}}
.example-note{{font-size:{_r(1.08)} !important;}}
.hint-box{{font-size:{_r(1.1)} !important;}}
.correct-banner,.wrong-banner{{font-size:{_r(1.12)} !important;}}
.error-banner{{font-size:{_r(1.08)} !important;}}
.output-box{{font-size:{_r(1.1)} !important;}}
.intro-box{{font-size:{_r(1.03)} !important;}}
.example-label{{font-size:{_r(.88)} !important;}}
.card-sub{{font-size:{_r(.98)} !important;}}
.mod-pill{{font-size:{_r(.88)} !important;}}
.ex-header{{font-size:{_r(1.4)} !important;}}
.bb-body p,.bb-body li{{font-size:{_r(1.12)} !important;}}
.bb-title{{font-size:{_r(1.05)} !important;}}
[data-testid="stMain"] button p{{font-size:{_r(1.05)};}}
</style>"""


st.markdown(_scaled_css(), unsafe_allow_html=True)
ACE_FONT = max(12, round(20 * SCALE))

st.markdown("""
<style>
/* Blue accent for primary buttons / progress */
button[data-testid="stBaseButton-primary"]{background:#3b6fc4 !important;border:1px solid #5b8bd9 !important;color:#fff !important;}
button[data-testid="stBaseButton-primary"]:hover{background:#2f5aa3 !important;border-color:#7ba3e6 !important;}
[data-testid="stProgress"] [role="progressbar"]{background-color:rgba(128,128,128,.28) !important;border-radius:6px;}
[data-testid="stProgress"] [role="progressbar"] > div{background-color:#3b6fc4 !important;border-radius:6px;}

/* Exercises tab: muted gold (Py4Bio yellow) (top and bottom) */
[class*="st-key-vtab_ex_"] button{background:#b7791f !important;border:1px solid #d69e2e !important;color:#fffbeb !important;font-weight:600;}
[class*="st-key-vtab_ex_"] button:hover{background:#975a16 !important;border-color:#ecc94b !important;}
/* Next Module button: green */
.st-key-next_module button{background:#16a34a !important;border:1px solid #22c55e !important;color:#fff !important;font-weight:600;}
.st-key-next_module button:hover{background:#15803d !important;border-color:#4ade80 !important;}

/* Exercise action buttons: mild tints (readable in light and dark) */
[class*="st-key-run_"] button{background:rgba(34,197,94,.16) !important;border:1px solid rgba(34,197,94,.55) !important;}
[class*="st-key-run_"] button:hover{background:rgba(34,197,94,.30) !important;}
[class*="st-key-hnt_"] button{background:rgba(245,158,11,.16) !important;border:1px solid rgba(245,158,11,.55) !important;}
[class*="st-key-hnt_"] button:hover{background:rgba(245,158,11,.30) !important;}
[class*="st-key-sol_"] button{background:rgba(139,92,246,.16) !important;border:1px solid rgba(139,92,246,.55) !important;}
[class*="st-key-sol_"] button:hover:not(:disabled){background:rgba(139,92,246,.30) !important;}
[class*="st-key-rst_"] button{background:rgba(244,63,94,.12) !important;border:1px solid rgba(244,63,94,.45) !important;}
[class*="st-key-rst_"] button:hover{background:rgba(244,63,94,.25) !important;}
[class*="st-key-sol_"] button:disabled{opacity:.45;}

/* ── Result banners ── */
.correct-banner{background:rgba(34,197,94,.15);border-left:4px solid #22c55e;border-radius:4px;
  padding:12px 16px;margin:10px 0;font-size:.95rem;}
.wrong-banner{background:rgba(239,68,68,.14);border-left:4px solid #ef4444;border-radius:4px;
  padding:12px 16px;margin:10px 0;font-size:.95rem;}
.error-banner{background:rgba(245,158,11,.16);border-left:4px solid #f59e0b;border-radius:4px;
  padding:12px 16px;margin:10px 0;font-size:.9rem;line-height:1.75;}
/* ── AI feedback ── */
.ai-box{background:rgba(59,130,246,.12);border:1px solid rgba(59,130,246,.40);border-left:4px solid #3b82f6;
  border-radius:4px;padding:16px 20px;margin:12px 0;line-height:1.75;}
/* ── Code output ── */
.output-box{background:rgba(128,128,128,.14);border:1px solid rgba(128,128,128,.35);border-radius:4px;padding:12px 16px;
  font-family:"Fira Code","Consolas",monospace;font-size:1.1rem;
  white-space:pre-wrap;margin:8px 0;}
/* ── Hints ── */
.hint-box{background:rgba(217,119,6,.14);border-left:4px solid #d97706;border-radius:4px;
  padding:10px 14px;font-size:.9rem;margin:6px 0;}
/* ── Exercise header ── */
.ex-header{font-size:1.2rem;font-weight:600;margin-bottom:6px;
  padding-bottom:8px;border-bottom:1px solid rgba(128,128,128,.35);}
/* ── Lesson sections ── */
.lesson-section{background:rgba(128,128,128,.09);border-radius:8px;padding:18px 22px;margin:12px 0;
  border:1px solid rgba(128,128,128,.28);line-height:1.7;}
.intro-box{background:rgba(59,130,246,.10);border-left:5px solid #3b82f6;border-radius:8px;
  padding:16px 22px;margin:8px 0 14px 0;line-height:1.75;font-size:1.03rem;}
.example-label{font-size:.75rem;opacity:.7;font-weight:600;text-transform:uppercase;
  letter-spacing:.07em;margin-bottom:4px;}
.example-note{background:rgba(34,197,94,.12);border-left:3px solid #22c55e;border-radius:3px;
  padding:8px 12px;font-size:.85rem;margin-top:6px;}
[data-testid="stMain"] h3{border-bottom:1px solid rgba(128,128,128,.28);padding-bottom:.35rem;}
/* ── Module hero header ── */
.mod-hero{display:flex;gap:18px;align-items:center;padding:18px 22px;border-radius:12px;margin:4px 0 14px 0;
  background:linear-gradient(90deg,rgba(59,130,246,.20),rgba(34,197,94,.10));
  border:1px solid rgba(128,128,128,.30);}
.mod-hero-icon{font-size:2.4rem;line-height:1;}
.mod-hero h1{font-size:1.55rem;font-weight:700;margin:0 0 8px 0;line-height:1.25;padding:0;}
.mod-pills{display:flex;flex-wrap:wrap;gap:8px;}
.mod-pill{font-size:.78rem;font-weight:600;padding:3px 11px;border-radius:999px;
  background:rgba(128,128,128,.18);border:1px solid rgba(128,128,128,.30);}
.mod-bar{height:6px;border-radius:6px;background:rgba(128,128,128,.25);margin:0 0 14px 0;overflow:hidden;}
.mod-bar > div{height:100%;background:linear-gradient(90deg,#3b82f6,#22c55e);border-radius:6px;}
/* ── Intro cards (objectives / aims) ── */
.card-title{font-size:1.05rem;font-weight:700;margin:0 0 2px 0;}
.card-sub{font-size:.82rem;opacity:.7;margin:0 0 8px 0;}
/* ── Login page ── */
.page-title{font-size:2.4rem;font-weight:700;letter-spacing:-0.02em;margin-bottom:0.25rem;}
.page-subtitle{font-size:1rem;opacity:.7;margin-bottom:2rem;}
.feature-card{background:rgba(128,128,128,.10);border:1px solid rgba(128,128,128,.30);border-radius:6px;
  padding:16px;text-align:center;}
.feature-card .fc-icon{font-size:1.4rem;margin-bottom:6px;}
.feature-card .fc-text{opacity:.75;font-size:.8rem;}
/* ── Sidebar brand ── */
.brand{font-size:1.25rem;font-weight:700;letter-spacing:-0.01em;line-height:1.3;}
.brand-course{font-size:.7rem;font-weight:600;color:#3b82f6;text-transform:uppercase;
  letter-spacing:.1em;margin-bottom:4px;}
.brand-sub{font-size:.8rem;opacity:.7;margin-top:3px;}
.theme-tip{font-size:.75rem;opacity:.75;line-height:1.5;margin-top:8px;}
/* ── Section labels ── */
.section-label{font-size:.65rem;font-weight:700;opacity:.6;text-transform:uppercase;
  letter-spacing:.1em;margin:12px 0 6px 0;}
.mod-active{border-left:3px solid #2563eb;padding-left:6px;font-weight:600;}
.ex-grid-label{font-size:.7rem;font-weight:700;opacity:.6;text-transform:uppercase;
  letter-spacing:.1em;margin-bottom:8px;}
.ex-card-done{background:rgba(34,197,94,.15);border:1px solid #22c55e;border-radius:6px;
  padding:12px;text-align:left;font-size:.85rem;margin-bottom:6px;}
.ex-card-active{background:rgba(59,130,246,.15);border:1px solid #3b82f6;border-radius:6px;
  padding:12px;text-align:left;font-size:.85rem;margin-bottom:6px;}
.ex-card{background:rgba(128,128,128,.10);border:1px solid rgba(128,128,128,.30);border-radius:6px;
  padding:12px;text-align:left;font-size:.85rem;margin-bottom:6px;}
/* ── BioBot colour-coded reply cards ── */
.bb-head{font-size:1.05rem;font-weight:700;margin:14px 0 6px 0;opacity:.85;}
.bb-card{border-radius:8px;padding:10px 16px;margin:8px 0;border:1px solid;border-left-width:6px;}
.bb-title{font-weight:700;font-size:1.05rem;margin-bottom:2px;}
.bb-body p{margin:4px 0;font-size:1.12rem;line-height:1.65;}
.bb-body ul{margin:4px 0 4px 20px;padding:0;}
.bb-body li{font-size:1.12rem;line-height:1.65;margin:2px 0;}
.bb-body code{font-size:1.02rem;}
.bb-amber{background:rgba(245,158,11,.14);border-color:rgba(245,158,11,.55);}
.bb-blue{background:rgba(59,130,246,.12);border-color:rgba(59,130,246,.55);}
.bb-green{background:rgba(34,197,94,.14);border-color:rgba(34,197,94,.55);}
.bb-violet{background:rgba(139,92,246,.13);border-color:rgba(139,92,246,.55);}
.bb-rose{background:rgba(244,63,94,.12);border-color:rgba(244,63,94,.50);}
.bb-teal{background:rgba(20,184,166,.13);border-color:rgba(20,184,166,.55);}
/* ── Ask BioBot expander ── */
[class*="st-key-askbb_exp_"] [data-testid="stExpander"]{background:rgba(236,72,153,.10);
  border:1px solid rgba(236,72,153,.40);border-left:5px solid #ec4899;border-radius:8px;}
</style>
""", unsafe_allow_html=True)


# ─── Session state ────────────────────────────────────────────────────────────
def _init():
    defaults = {
        "student_name": "",
        "current_page": "learning",
        "current_module_idx": 0,
        "current_ex_idx": {},   # {mod_id: exercise_index}
        "completed": set(),
        "attempts": {},
        "hint_level": {},
        "last_result": {},
        "show_solution": set(),
        "groq_api_key": "",
        "active_module_view": "tutorial",  # "tutorial" or "exercises"
        "askbb_answer": {},
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v


def _secret(name: str) -> str:
    try:
        return str(st.secrets.get(name, "") or "")
    except Exception:
        return ""


def _groq_key() -> str:
    """The key BioBot uses: a student-entered key, else the course key from Streamlit secrets.
    The course key is never placed in a widget, so students cannot read it from the page."""
    return st.session_state.groq_api_key or _secret("GROQ_API_KEY")


if _secret("GROQ_MODEL"):
    import os as _os
    _os.environ.setdefault("GROQ_MODEL", _secret("GROQ_MODEL"))

_init()
TOTAL_EX = sum(len(m["exercises"]) for m in MODULES)


# ─── Login ────────────────────────────────────────────────────────────────────
def render_login():
    st.markdown("<br>", unsafe_allow_html=True)
    c1, c2, c3 = st.columns([1, 2, 1])
    with c2:
        _l, _m, _r = st.columns([1, 4, 1])
        with _m:
            st.image("assets/logo.jpg", width="stretch")
        st.markdown(
            '<div class="page-title" style="text-align:center;font-size:3.2rem;margin-top:-8px;">'
            'Python for Biologists</div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            f'<div class="page-subtitle">'
            f'AI-powered interactive learning &nbsp;·&nbsp; {len(MODULES)} modules &nbsp;·&nbsp; {TOTAL_EX} exercises'
            f'</div>',
            unsafe_allow_html=True,
        )
        st.divider()

        cols = st.columns(4)
        for col, (icon, txt) in zip(cols, [
            ("&#128218;", "Lesson + Examples"),
            ("&#129302;", "AI Tutor Feedback"),
            ("&#128202;", "Biology Visualizations"),
            ("&#127941;", "Class Leaderboard"),
        ]):
            col.markdown(
                f'<div class="feature-card">'
                f'<div class="fc-icon">{icon}</div>'
                f'<div class="fc-text">{txt}</div>'
                f'</div>',
                unsafe_allow_html=True,
            )

        st.markdown("<br>", unsafe_allow_html=True)
        name = st.text_input("Your full name:", placeholder="e.g. Jane Smith", key="name_input")

        if st.button("Start Learning", width="stretch", type="primary"):
            name = name.strip()
            if not name:
                st.warning("Please enter your name first.")
            else:
                # Check if name already exists in the leaderboard
                try:
                    from utils.leaderboard import get_leaderboard
                    board = get_leaderboard()
                    existing_names = [s["student_name"].lower() for s in board]
                    if name.lower() in existing_names:
                        # Find the exact stored name
                        real_name = next(s["student_name"] for s in board
                                         if s["student_name"].lower() == name.lower())
                        # Restore completed exercises from leaderboard
                        try:
                            from utils.leaderboard import get_student_detail
                            past = get_student_detail(real_name)
                            st.session_state.completed = {
                                r["exercise_id"] for r in past if r.get("exercise_id")
                            }
                        except Exception:
                            pass
                        st.info(
                            f"Welcome back, **{real_name}**! Your previous progress has been restored.",
                        )
                        st.session_state.student_name = real_name
                        st.rerun()
                    else:
                        st.session_state.student_name = name
                        st.rerun()
                except Exception:
                    st.session_state.student_name = name
                    st.rerun()


# ─── Sidebar ──────────────────────────────────────────────────────────────────
def render_sidebar():
    with st.sidebar:
        st.image("assets/logo.jpg", width="stretch")
        st.markdown(
            '<div class="brand-course">Python for Biologists</div>'
            '<div class="brand">AI-Powered Course</div>'
            f'<div class="brand-sub">Student: {st.session_state.student_name}</div>',
            unsafe_allow_html=True,
        )
        st.divider()

        # Progress
        done = len(st.session_state.completed)
        pct = int(done / TOTAL_EX * 100) if TOTAL_EX else 0
        st.markdown(f'<div class="section-label">Your Progress</div>', unsafe_allow_html=True)
        st.progress(pct / 100, text=f"{done} / {TOTAL_EX} exercises completed ({pct}%)")
        st.divider()
        st.markdown('<div class="section-label">Text size</div>', unsafe_allow_html=True)
        tc1, tc2, tc3 = st.columns([1, 1, 1])
        if tc1.button("A−", key="txt_smaller", width="stretch", help="Smaller text",
                      disabled=_idx == 0):
            st.session_state.text_scale_idx = _idx - 1
            st.rerun()
        tc2.markdown(f"<div style='text-align:center;padding-top:6px;font-weight:600;'>"
                     f"{int(SCALE * 100)}%</div>", unsafe_allow_html=True)
        if tc3.button("A+", key="txt_larger", width="stretch", help="Larger text",
                      disabled=_idx == len(TEXT_SCALES) - 1):
            st.session_state.text_scale_idx = _idx + 1
            st.rerun()
        st.divider()


        # Navigation
        st.markdown('<div class="section-label">Navigation</div>', unsafe_allow_html=True)
        lrn_type = "primary" if st.session_state.current_page == "learning" else "secondary"
        lb_type  = "primary" if st.session_state.current_page == "leaderboard" else "secondary"
        if st.button("Course Modules", width="stretch", type=lrn_type):
            st.session_state.current_page = "learning"; st.rerun()
        if st.button("Class Leaderboard", width="stretch", type=lb_type):
            st.session_state.current_page = "leaderboard"; st.rerun()

        if st.session_state.current_page == "learning":
            st.divider()
            st.markdown('<div class="section-label">Modules — click to open</div>', unsafe_allow_html=True)
            for i, mod in enumerate(MODULES):
                mod_done = sum(1 for ex in mod["exercises"] if ex["id"] in st.session_state.completed)
                active = (i == st.session_state.current_module_idx)
                # Extract short title after the colon, e.g. "Module 1: Introduction" → "Introduction"
                title_short = mod["title"].split(":", 1)[1].strip() if ":" in mod["title"] else mod["title"]
                label = f"{'► ' if active else ''}M{i+1}: {title_short}  ({mod_done}/{len(mod['exercises'])})"
                btn_t = "primary" if active else "secondary"
                if st.button(label, key=f"nav_{i}", width="stretch", type=btn_t):
                    st.session_state.current_module_idx = i
                    st.session_state.current_page = "learning"
                    st.session_state.active_module_view = "tutorial"
                    st.session_state.scroll_top = True
                    st.rerun()

        # ── Exercise shortcuts for current module ─────────────────────────────
        if st.session_state.current_page == "learning":
            cur_mod = MODULES[st.session_state.current_module_idx]
            cur_mod_id = cur_mod["id"]
            st.divider()
            st.markdown('<div class="section-label">Exercises — current module</div>',
                        unsafe_allow_html=True)
            cur_ex_idx = st.session_state.current_ex_idx.get(cur_mod_id, 0)
            for i, ex in enumerate(cur_mod["exercises"]):
                is_done = ex["id"] in st.session_state.completed
                is_active = (i == cur_ex_idx and
                             st.session_state.active_module_view == "exercises")
                tick = " ✓" if is_done else ""
                btn_t = "primary" if is_active else "secondary"
                if st.button(f"Ex {i+1}: {ex['title']}{tick}", key=f"sb_ex_{ex['id']}",
                             width="stretch", type=btn_t):
                    st.session_state.current_ex_idx[cur_mod_id] = i
                    st.session_state.active_module_view = "exercises"
                    st.rerun()

        st.divider()
        st.markdown('<div class="section-label">BioBot AI Tutor</div>', unsafe_allow_html=True)
        if _secret("GROQ_API_KEY"):
            st.success("BioBot is active", icon="✅")
        else:
            api = st.text_input("Groq API Key (optional)", value=st.session_state.groq_api_key,
                                type="password", label_visibility="visible",
                                help="Free key at console.groq.com — BioBot then uses Groq cloud")
            if api != st.session_state.groq_api_key:
                st.session_state.groq_api_key = api
            if st.session_state.groq_api_key:
                st.success("BioBot active — Groq", icon="✅")
            elif ollama_available():
                st.success("BioBot active — Ollama (local)", icon="✅")
                st.caption("Running locally via Ollama — no API key needed")
            else:
                st.warning("BioBot offline — no AI feedback", icon="⚠️")
                st.caption("Add a free Groq key above, or run: `ollama serve`")
        st.divider()
        st.markdown('''<div class="theme-tip">🌗 <strong>Light / Dark mode:</strong> click the <strong>⋮</strong> menu (top-right) → <strong>Settings</strong> → choose <em>Light</em>, <em>Dark</em> or <em>Use system setting</em>.</div>''', unsafe_allow_html=True)
        if st.button("Log out", width="stretch"):
            st.session_state.student_name = ""; st.rerun()


# ─── Lesson renderer ──────────────────────────────────────────────────────────
def _md_html(text: str) -> str:
    """Escape BioBot text, then render `code`, **bold**, *italic* and '- ' bullet lists."""
    out, in_list = [], False
    for raw in text.strip().splitlines():
        line = _html.escape(raw.strip())
        line = re.sub(r"`([^`]+)`", r"<code>\1</code>", line)
        line = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", line)
        line = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", line)
        if re.match(r"^(-|\*|•)\s+", line):
            if not in_list:
                out.append("<ul>")
                in_list = True
            out.append("<li>" + re.sub(r"^(-|\*|•)\s+", "", line) + "</li>")
            continue
        if in_list:
            out.append("</ul>")
            in_list = False
        if line:
            out.append(f"<p>{line}</p>")
    if in_list:
        out.append("</ul>")
    return "".join(out)


def _render_biobot(text: str):
    """Show BioBot's reply as colour-coded cards (one per section)."""
    from utils.ai_tutor import parse_feedback
    if text.startswith(("BioBot", "Groq error", "Ollama error")):
        st.warning(text, icon="🤖")
        return
    cards = parse_feedback(text)
    st.markdown('<div class="bb-head">🤖 BioBot says</div>', unsafe_allow_html=True)
    if not cards:                                   # unstructured reply: still show it nicely
        st.markdown(f'<div class="bb-card bb-blue"><div class="bb-body">{_md_html(text)}</div></div>',
                    unsafe_allow_html=True)
        return
    for title, icon, colour, body in cards:
        st.markdown(
            f'<div class="bb-card bb-{colour}"><div class="bb-title">{icon} {title}</div>'
            f'<div class="bb-body">{_md_html(body)}</div></div>',
            unsafe_allow_html=True,
        )


def _note_html(text: str) -> str:
    """Notes are shown inside an HTML box: escape them, then render `code` and **bold**."""
    t = _html.escape(text)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", t)
    return t


def _split_intro(text: str):
    """Split an intro into (lead_markdown, [(title, subtitle, bullets_markdown), ...])."""
    blocks = [b.strip() for b in re.split(r"\n\s*\n", text.strip()) if b.strip()]
    is_list = lambda b: all(re.match(r"^\s*([-*]|\d+\.)\s+", ln) for ln in b.splitlines())
    is_label = lambda b: (not is_list(b) and len(b) < 220 and "\n" not in b
                          and (b.rstrip().endswith(":") or re.fullmatch(r"\*\*[^*]+\*\*", b)))
    lead, cards, i = [], [], 0
    while i < len(blocks):
        b = blocks[i]
        if i + 1 < len(blocks) and is_list(blocks[i + 1]) and is_label(b):
            label = re.sub(r"\*\*", "", b).rstrip(":").strip()
            head, _, rest = label.partition(" - ")
            low = head.lower()
            if low.startswith("aim"):
                title, sub = "🧭 Aims", rest
            elif "objective" in low:
                title, sub = ("🎯 Learning objectives" if low.startswith("learning") else "🎯 Objectives"), rest
            else:
                title, sub = "🎯 What you will learn", ""
            if len(head) > 60 and b not in lead:   # a full sentence, not just a label
                lead.append(b)
                sub = ""
            cards.append((title, sub.strip(), blocks[i + 1]))
            i += 2
        else:
            lead.append(b)
            i += 1
    return "\n\n".join(lead), cards


def _render_intro(text: str):
    lead, cards = _split_intro(text)
    if lead:
        st.markdown(f'<div class="intro-box">\n\n{lead}\n\n</div>', unsafe_allow_html=True)
    if cards:
        cols = st.columns(len(cards)) if len(cards) <= 2 else [st.container() for _ in cards]
        for col, (title, sub, bullets) in zip(cols, cards):
            with col:
                with st.container(border=True):
                    st.markdown(f'<div class="card-title">{title}</div>'
                                + (f'<div class="card-sub">{sub}</div>' if sub else ""),
                                unsafe_allow_html=True)
                    st.markdown(bullets)


def render_lesson(mod: dict):
    lesson = LESSONS.get(mod["id"])
    if not lesson:
        st.info("Lesson content coming soon for this module.", icon="📖")
        return

    # Intro
    _render_intro(lesson["intro"])
    st.divider()

    for _si, section in enumerate(lesson["sections"]):
        if section["heading"] == "Exercises":
            continue  # skip — the Exercises button below handles navigation
        st.markdown(f"### {section['heading']}")
        st.markdown(
            f'<div class="lesson-section">\n\n{section["content"]}\n\n</div>',
            unsafe_allow_html=True,
        )

        for _ei, ex in enumerate(section.get("examples", [])):
            st.markdown(f'<div class="example-label">Try it — {ex["title"]}</div>',
                        unsafe_allow_html=True)
            # Runnable code block
            ex_key = f"lesson_{mod['id']}_{_si}_{_ei}"
            if ex_key not in st.session_state:
                st.session_state[ex_key] = ex["code"]

            code = st_ace(
                value=st.session_state[ex_key],
                language="python",
                theme=ACE_THEME,
                key=f"ace_{ex_key}",
                height=max(int(160 * SCALE), int(((ex["code"].count("\n") + 3) * 25 + 30) * SCALE)),
                font_size=ACE_FONT,
                tab_size=4,
                show_gutter=True,
                show_print_margin=False,
                auto_update=True,
            )
            if code:
                st.session_state[ex_key] = code

            run_key = f"run_{ex_key}"
            if st.button("Run example", key=run_key):
                res = run_code(code or st.session_state[ex_key])
                if res["error"]:
                    fe = friendly_error(res["error"])
                    st.markdown(f'<div class="error-banner">{fe}<br><br>'
                                f'<details><summary>Full error</summary><pre>{_html.escape(res["error"])}</pre></details></div>',
                                unsafe_allow_html=True)
                elif res["output"]:
                    st.markdown(f'<div class="output-box">{_html.escape(res["output"])}</div>',
                                unsafe_allow_html=True)
                elif not res.get("images"):
                    st.info("Ran without error, no output produced.", icon="ℹ️")
                if not res["error"]:
                    for _img in res.get("images", []):
                        st.image(_img)

            if ex.get("note"):
                st.markdown(f'<div class="example-note">💡 {_note_html(ex["note"])}</div>',
                            unsafe_allow_html=True)
            st.markdown("")  # spacer

    st.divider()
    st.markdown('<div class="intro-box">\n\nReady? Click the **Exercises** button below to practise what you have just learned.\n\n</div>',
                unsafe_allow_html=True)


# ─── Visualisations ───────────────────────────────────────────────────────────
def _bar_nuc(seq, title):
    bases, colors = ["A","T","G","C"], ["#2ecc71","#e74c3c","#3498db","#f39c12"]
    counts = [seq.upper().count(b) for b in bases]
    fig = go.Figure(go.Bar(x=bases, y=counts, marker_color=colors,
                           text=counts, textposition="outside"))
    fig.update_layout(title=title, template=PLOTLY_TEMPLATE, height=260,
                      margin=dict(t=40,b=20,l=20,r=20), showlegend=False)
    return fig

def _bar_gc(seqs, labels):
    gc = [round((s.upper().count("G")+s.upper().count("C"))/len(s)*100,1) if s else 0 for s in seqs]
    fig = go.Figure(go.Bar(x=labels, y=gc,
                           marker_color=["#2ecc71" if v>=50 else "#e74c3c" for v in gc],
                           text=[f"{v}%" for v in gc], textposition="outside"))
    fig.update_layout(title="GC Content (%)", yaxis_title="GC %",
                      template=PLOTLY_TEMPLATE, height=260, margin=dict(t=40,b=20,l=20,r=20))
    return fig

def _manhattan(snps, pvals):
    nlp = [-np.log10(p) for p in pvals]
    threshold = -np.log10(0.05)
    colors = ["#e74c3c" if v >= threshold else "#3498db" for v in nlp]
    fig = go.Figure(go.Bar(x=snps, y=nlp, marker_color=colors,
                           text=[f"{v:.2f}" for v in nlp], textposition="outside"))
    fig.add_hline(y=threshold, line_dash="dash", line_color="#f39c12",
                  annotation_text="p=0.05 threshold")
    fig.update_layout(title="Mini Manhattan Plot", yaxis_title="-log10(p)",
                      template=PLOTLY_TEMPLATE, height=280, margin=dict(t=40,b=20,l=20,r=20))
    return fig

VIZ_MAP = {
    "m2_e6": lambda: st.plotly_chart(_bar_nuc(
        "ACTGATCGATTACGTATAGTATTTGCTATCATACATATATATCGATGCGTTCAT",
        "Nucleotide Composition"), width="stretch"),
    "m5_e3": lambda: st.plotly_chart(_bar_gc(
        ["AACTCGTCATCTAC","CGCACCTCGCCA","ATAGCAAGAATTAC"],
        ["AACTCGTCATCTAC","CGCACCTCGCCA","ATAGCAAGAATTAC"]),
        width="stretch"),
    "m6_e4": lambda: st.plotly_chart(_bar_gc(
        ["ATGCGC","AATTCC","GCGCGC","ATATAT"],
        ["ATGCGC","AATTCC","GCGCGC","ATATAT"]),
        width="stretch"),
    "m9_e4": lambda: st.plotly_chart(_manhattan(
        ["rs1234","rs5678","rs9101","rs1121","rs3141"],
        [0.001, 0.32, 0.045, 0.87, 0.003]), width="stretch"),
    "m9_e5": lambda: st.plotly_chart(_manhattan(
        ["rs1234","rs5678","rs9101","rs1121","rs3141"],
        [0.001, 0.32, 0.045, 0.87, 0.003]), width="stretch"),
}


# ─── Single exercise ──────────────────────────────────────────────────────────
def render_exercise(mod: dict, ex: dict, ex_num: int = 1):
    ex_id = ex["id"]
    is_done = ex_id in st.session_state.completed
    attempts = st.session_state.attempts.get(ex_id, 0)
    _ai_available = bool(_groq_key()) or ollama_available()

    badge = " — Completed" if is_done else ""
    st.markdown(
        f'<div class="ex-header">Exercise {ex_num}: {ex["title"]}{badge}</div>',
        unsafe_allow_html=True,
    )
    st.markdown(ex["question"])

    if ex_id in VIZ_MAP:
        with st.expander("Biology Visualization", expanded=False):
            VIZ_MAP[ex_id]()

    st.divider()
    st.markdown("**Write your code below:**")

    code_key = f"code_{ex_id}"
    if code_key not in st.session_state:
        st.session_state[code_key] = ex["starter_code"]

    code = st_ace(
        value=st.session_state[code_key],
        language="python", theme=ACE_THEME,
        key=f"ace_{ex_id}", height=int(300 * SCALE), font_size=ACE_FONT,
        tab_size=4, show_gutter=True, show_print_margin=False,
        auto_update=True,
    )
    if code:
        st.session_state[code_key] = code

    col_run, col_check, col_hint, col_sol, col_reset = st.columns(5)
    run_clicked   = col_run.button("Run",    key=f"run_{ex_id}",  width="stretch")
    check_clicked = col_check.button("Submit", key=f"chk_{ex_id}", width="stretch", type="primary")
    hint_clicked  = col_hint.button("Hint",  key=f"hnt_{ex_id}",  width="stretch")
    sol_clicked   = col_sol.button(
        "Show Solution", key=f"sol_{ex_id}", width="stretch",
        disabled=(attempts < 3), help="Unlocks after 3 attempts",
    )
    reset_clicked = col_reset.button(
        "Reset", key=f"rst_{ex_id}", width="stretch",
        help="Clear your result and retry from starter code",
    )

    # ── Reset ─────────────────────────────────────────────────────────────────
    if reset_clicked:
        st.session_state.completed.discard(ex_id)
        st.session_state.last_result.pop(ex_id, None)
        st.session_state.hint_level.pop(ex_id, None)
        st.session_state.show_solution.discard(ex_id)
        st.session_state.askbb_answer.pop(ex_id, None)
        st.session_state[code_key] = ex["starter_code"]
        st.rerun()

    # ── Run ───────────────────────────────────────────────────────────────────
    if run_clicked:
        cur = code or st.session_state.get(code_key, "")
        res = run_code(cur)
        if res["error"]:
            # Persist the error + AI feedback (does NOT count as an attempt)
            ai_fb = None
            if True:   # rule-based feedback always works; the AI layer is added when available
                backend_label = "Groq" if _groq_key() else "Ollama (local)"
                with st.spinner("BioBot is analysing your code... 🤖"):
                    try:
                        ai_fb = get_feedback(
                            exercise_title=ex["title"],
                            exercise_description=ex["question"],
                            student_code=cur,
                            student_output=res["output"],
                            error_message=res["error"],
                            is_correct=False,
                            expected_description=ex["expected_description"],
                            topic=ex["topic"],
                            api_key=_groq_key(),
                            reference_solution=ex["solution"],
                            expected_output=ex.get("expected_output") or "",
                            check_type=ex["check_type"],
                            hints=ex["hints"],
                            use_llm=_ai_available,
                        )
                    except Exception as e:
                        ai_fb = f"BioBot could not respond: {e}"
            st.session_state.last_result[ex_id] = {
                "output": res["output"],
                "images": res.get("images", []),
                "error": res["error"],
                "correct": False,
                "ai_feedback": ai_fb,
                "last_code": cur,
                "is_run": True,   # flag: not a formal submission
            }
        elif res["output"]:
            st.markdown("**Output:**")
            st.markdown(f'<div class="output-box">{_html.escape(res["output"])}</div>', unsafe_allow_html=True)
        elif not res.get("images"):
            st.info("Code ran without error but produced no output.", icon="ℹ️")
        if not res["error"]:
            for _img in res.get("images", []):
                st.image(_img)

    # ── Submit ────────────────────────────────────────────────────────────────
    if check_clicked:
        cur = code or st.session_state.get(code_key, "")
        if not cur.strip() or cur.strip() == ex["starter_code"].strip():
            st.warning("Write some code before submitting!", icon="✏️")
        else:
            attempt_num = attempts + 1
            st.session_state.attempts[ex_id] = attempt_num
            res = run_code(cur)
            had_error = bool(res["error"])

            correct = False
            if not had_error:
                correct = check_answer(res["output"], ex.get("expected_output") or "", ex["check_type"])

            if correct and ex_id not in st.session_state.completed:
                st.session_state.completed.add(ex_id)
                record_completion(
                    student_name=st.session_state.student_name,
                    exercise_id=ex_id,
                    module_id=mod["id"],
                    module_title=mod["title"],
                    exercise_title=ex["title"],
                    attempts=attempt_num,
                )

            # AI feedback — fires whenever Groq key is set OR Ollama is running locally
            ai_fb = None
            if True:   # rule-based feedback always works; the AI layer is added when available
                backend_label = "Groq" if _groq_key() else "Ollama (local)"
                with st.spinner("BioBot is checking your answer... 🤖"):
                    try:
                        ai_fb = get_feedback(
                            exercise_title=ex["title"],
                            exercise_description=ex["question"],
                            student_code=cur,
                            student_output=res["output"],
                            error_message=res["error"],
                            is_correct=correct,
                            expected_description=ex["expected_description"],
                            topic=ex["topic"],
                            api_key=_groq_key(),
                            reference_solution=ex["solution"],
                            expected_output=ex.get("expected_output") or "",
                            check_type=ex["check_type"],
                            hints=ex["hints"],
                            use_llm=_ai_available,
                        )
                    except Exception as e:
                        ai_fb = f"BioBot is currently unavailable: {e}"

            st.session_state.last_result[ex_id] = {
                "output": res["output"],
                "images": res.get("images", []),
                "error": res["error"],
                "correct": correct,
                "ai_feedback": ai_fb,
                "last_code": cur,
            }

    # ── Display result ────────────────────────────────────────────────────────
    last = st.session_state.last_result.get(ex_id)
    if last:
        if last["error"]:
            fe = friendly_error(last["error"])
            st.error(fe)
            with st.expander("Full traceback"):
                st.code(last["error"], language=None)
        elif last["output"]:
            st.markdown("**Output:**")
            st.markdown(f'<div class="output-box">{_html.escape(last["output"])}</div>', unsafe_allow_html=True)
        if not last["error"]:
            for _img in last.get("images", []):
                st.image(_img)

        is_run_only = last.get("is_run", False)
        if last["error"] or not last["correct"]:
            if not last["error"] and not is_run_only:
                st.markdown(
                    '<div class="wrong-banner"><strong>Incorrect</strong> — that is not quite right yet. Review the question and try again.</div>',
                    unsafe_allow_html=True,
                )
            if not last.get("ai_feedback") and not _ai_available:
                st.markdown(
                    f'<div class="hint-box"><strong>Tip:</strong> '
                    f'Re-read the question carefully. The expected result is: '
                    f'<em>{ex["expected_description"]}</em>. '
                    f'Use the Hint button if you need guidance.</div>',
                    unsafe_allow_html=True,
                )
        elif last["correct"]:
            st.markdown(
                '<div class="correct-banner"><strong>Correct!</strong> Well done.</div>',
                unsafe_allow_html=True,
            )

        if last.get("ai_feedback"):
            _render_biobot(last["ai_feedback"])

    # ── Hints ─────────────────────────────────────────────────────────────────
    if hint_clicked:
        cur_h = st.session_state.hint_level.get(ex_id, -1)
        if cur_h + 1 < len(ex["hints"]):
            st.session_state.hint_level[ex_id] = cur_h + 1

    cur_h = st.session_state.hint_level.get(ex_id, -1)
    for i in range(cur_h + 1):
        st.markdown(
            f'<div class="hint-box"><strong>Hint {i+1}:</strong> {ex["hints"][i]}</div>',
            unsafe_allow_html=True,
        )

    # ── Ask BioBot ─────────────────────────────────────────────────────────
    if _ai_available:
        with st.container(key=f"askbb_exp_{ex_id}"):
            with st.expander("🤖 Ask BioBot a question about this exercise"):
                ask_q = st.text_input(
                    "Type your question:",
                    key=f"askbb_q_{ex_id}",
                    max_chars=300,
                    placeholder="e.g. What does .split() do?",
                )
                ask_clicked = st.button("Ask", key=f"askbb_{ex_id}", type="secondary")
                if ask_clicked and ask_q and ask_q.strip():
                    with st.spinner("BioBot is thinking..."):
                        try:
                            ans = get_qa_answer(
                                question=ask_q.strip(),
                                exercise_title=ex["title"],
                                exercise_description=ex["question"],
                                student_code=code or st.session_state.get(code_key, ""),
                                topic=ex["topic"],
                                api_key=_groq_key(),
                            )
                        except Exception as e:
                            ans = f"## ANSWER\nBioBot could not respond: {e}"
                        st.session_state.askbb_answer[ex_id] = ans
        bb_ans = st.session_state.askbb_answer.get(ex_id)
        if bb_ans:
            _render_biobot(bb_ans)

    # ── Solution ──────────────────────────────────────────────────────────────
    if sol_clicked:
        st.session_state.show_solution.add(ex_id)
    if ex_id in st.session_state.show_solution:
        with st.expander("Model Solution", expanded=True):
            st.code(ex["solution"], language="python")

    att = st.session_state.attempts.get(ex_id, 0)
    if att:
        st.caption(f"Attempts: {att}  ·  Solution unlocks after 3 attempts.")


# ─── Module overview ──────────────────────────────────────────────────────────
def render_view_toggle(mod_id, where):
    """Tutorial / Exercises switch. Shown at top and bottom of each module."""
    vcol1, vcol2, _spacer = st.columns([1, 1, 4])
    if vcol1.button("Tutorial & Examples",
                    type="primary" if st.session_state.active_module_view == "tutorial" else "secondary",
                    width="stretch", key=f"vtab_tut_{where}_{mod_id}"):
        st.session_state.active_module_view = "tutorial"
        st.session_state.scroll_top = True
        st.rerun()
    if vcol2.button("Exercises",
                    type="primary" if st.session_state.active_module_view == "exercises" else "secondary",
                    width="stretch", key=f"vtab_ex_{where}_{mod_id}"):
        st.session_state.active_module_view = "exercises"
        st.session_state.scroll_top = True
        st.rerun()


def _scroll_to_top_if_needed():
    if st.session_state.pop("scroll_top", False):
        import streamlit.components.v1 as components
        components.html(
            "<script>const d=window.parent.document;"
            "for (const sel of ['section.main','[data-testid=\"stMain\"]','[data-testid=\"stAppViewContainer\"]'])"
            "{const e=d.querySelector(sel); if(e) e.scrollTo({top:0});}</script>",
            height=0,
        )


# ─── Learning page ────────────────────────────────────────────────────────────
def render_learning():
    _scroll_to_top_if_needed()
    mod = MODULES[st.session_state.current_module_idx]
    exercises = mod["exercises"]
    idx = st.session_state.current_module_idx
    mod_id = mod["id"]
    done_in_mod = sum(1 for ex in exercises if ex["id"] in st.session_state.completed)

    # Page header: icon, title, pills and a module progress bar
    n_lesson_sections = sum(1 for sec in LESSONS.get(mod_id, {}).get("sections", [])
                            if sec["heading"] not in ("Further Reading", "Exercises"))
    pct_mod = int(100 * done_in_mod / len(exercises)) if exercises else 0
    st.markdown(
        f'<div class="mod-hero"><div class="mod-hero-icon">{mod.get("icon", "")}</div><div>'
        f'<h1>{mod["title"]}</h1><div class="mod-pills">'
        f'<span class="mod-pill">Module {idx + 1} of {len(MODULES)}</span>'
        f'<span class="mod-pill">{n_lesson_sections} lesson sections</span>'
        f'<span class="mod-pill">{done_in_mod} / {len(exercises)} exercises done</span>'
        f'</div></div></div>'
        f'<div class="mod-bar"><div style="width:{pct_mod}%"></div></div>',
        unsafe_allow_html=True,
    )

    # ── View toggle (replaces st.tabs so sidebar can control it) ─────────────
    render_view_toggle(mod_id, "top")
    st.divider()

    if st.session_state.active_module_view == "tutorial":
        render_lesson(mod)
    else:
        # Initialise selected exercise for this module
        if mod_id not in st.session_state.current_ex_idx:
            st.session_state.current_ex_idx[mod_id] = 0
        ex_idx = st.session_state.current_ex_idx[mod_id]

        # ── Clickable exercise picker grid ────────────────────────────────────
        st.markdown('<div class="ex-grid-label">Select an exercise</div>',
                    unsafe_allow_html=True)
        ncols = min(len(exercises), 3)
        cols = st.columns(ncols)
        for i, ex in enumerate(exercises):
            is_done = ex["id"] in st.session_state.completed
            is_active = (i == ex_idx)
            tick = " ✓" if is_done else ""
            label = f"Ex {i+1}: {ex['title']}{tick}"
            btn_type = "primary" if is_active else "secondary"
            if cols[i % ncols].button(label, key=f"pick_{ex['id']}",
                                       width="stretch", type=btn_type):
                st.session_state.current_ex_idx[mod_id] = i
                st.rerun()

        # ── Module complete banner ────────────────────────────────────────────
        all_done = done_in_mod == len(exercises)
        if all_done:
            next_mod = MODULES[idx + 1]["title"] if idx + 1 < len(MODULES) else None
            st.markdown(
                f'<div class="correct-banner" style="font-size:1rem;padding:16px 20px;">'
                f'<strong>Module complete!</strong> You finished all {len(exercises)} exercises in this module.'
                + (f' Click <em>Next Module</em> below to continue to: {next_mod}.' if next_mod else
                   ' You have completed the entire course — congratulations!')
                + '</div>',
                unsafe_allow_html=True,
            )

        st.divider()

        # ── Show the selected exercise ────────────────────────────────────────
        render_exercise(mod, exercises[ex_idx], ex_num=ex_idx + 1)

    # Bottom: view switch (so students needn't scroll up) + module navigation
    st.divider()
    render_view_toggle(mod_id, "bottom")
    st.markdown("")
    c1, c2, c3 = st.columns([1, 2, 1])
    if idx > 0 and c1.button("← Previous Module", width="stretch"):
        st.session_state.current_module_idx -= 1
        st.session_state.active_module_view = "tutorial"
        st.session_state.scroll_top = True
        st.rerun()
    c2.markdown(f"<div style='text-align:center;color:#64748b;'>"
                f"Module {idx+1} of {len(MODULES)}</div>", unsafe_allow_html=True)
    if idx < len(MODULES) - 1 and c3.button("Next Module →", width="stretch", key="next_module"):
        st.session_state.current_module_idx += 1
        st.session_state.active_module_view = "tutorial"
        st.session_state.scroll_top = True
        st.rerun()


# ─── Leaderboard ──────────────────────────────────────────────────────────────
def render_leaderboard():
    st.markdown("## Class Leaderboard")
    st.divider()

    with st.spinner("Loading scores..."):
        board = get_leaderboard()

    if not board:
        st.info(
            "No scores recorded yet. Complete exercises to appear here!\n\n"
            "*(For a shared class leaderboard, add SUPABASE_URL and SUPABASE_KEY to Streamlit secrets.)*",
            icon="📊",
        )
        return

    col1, col2, col3 = st.columns(3)
    col1.metric("Students", len(board))
    col2.metric("Avg Completion", f"{round(sum(s['pct'] for s in board)/len(board),1)}%")
    col3.metric("Top Student", board[0]["student_name"])
    st.divider()

    medals = {0: "🥇", 1: "🥈", 2: "🥉"}
    rows = []
    for rank, s in enumerate(board):
        rows.append({
            "Rank": medals.get(rank, str(rank + 1)),
            "Name": s["student_name"],
            "Completed": f"{s['completed']}/{s['total']}",
            "Progress %": s["pct"],
            "Modules Done": s["modules_done"],
            "Last Active": s["last_active"],
        })
    st.dataframe(
        pd.DataFrame(rows), width="stretch", hide_index=True,
        column_config={
            "Progress %": st.column_config.ProgressColumn(
                "Progress %", min_value=0, max_value=100, format="%.1f%%")
        },
    )

    st.divider()
    st.markdown("### Student Detail")
    selected = st.selectbox("Select student:", [s["student_name"] for s in board])
    if selected:
        detail = get_student_detail(selected)
        if detail:
            st.dataframe(pd.DataFrame([{
                "Module": r.get("module_title","").split(":",1)[-1].strip(),
                "Exercise": r.get("exercise_title",""),
                "Attempts": r.get("attempts","—"),
                "Completed": (r.get("completed_at","")[:10] if r.get("completed_at") else "—"),
            } for r in detail]), width="stretch", hide_index=True)

    st.divider()
    st.markdown("### Class Progress by Module")
    try:
        from utils.leaderboard import _load_local, _get_supabase_client
        from collections import Counter, defaultdict
        client = _get_supabase_client()
        raw = []
        if client:
            resp = client.table("student_progress").select("*").execute()
            raw = resp.data or []
        else:
            raw = _load_local()
        if raw:
            # Per-module completion chart
            mod_counts = Counter(
                r.get("module_title", "Unknown").split(":", 1)[-1].strip() for r in raw
            )
            mdf = pd.DataFrame(
                [{"Module": k, "Completions": v} for k, v in mod_counts.items()]
            ).sort_values("Completions", ascending=False)
            fig = go.Figure(go.Bar(
                x=mdf["Module"], y=mdf["Completions"],
                marker_color="#2563eb", text=mdf["Completions"], textposition="outside",
            ))
            fig.update_layout(
                template=PLOTLY_TEMPLATE, height=320,
                margin=dict(t=20, b=60, l=20, r=20),
                xaxis_tickangle=-30,
            )
            st.plotly_chart(fig, width="stretch")

            # Struggling exercises — highest average attempts per completion
            st.divider()
            st.markdown("### Exercises Students Find Hardest")
            st.caption("Ranked by average number of attempts before completion.")
            ex_attempts = defaultdict(list)
            for r in raw:
                ex_title = r.get("exercise_title", "Unknown")
                mod_title = r.get("module_title", "").split(":", 1)[-1].strip()
                attempts_val = r.get("attempts", 1)
                ex_attempts[(mod_title, ex_title)].append(attempts_val)

            struggle_rows = []
            for (mod_t, ex_t), att_list in ex_attempts.items():
                struggle_rows.append({
                    "Module": mod_t,
                    "Exercise": ex_t,
                    "Students Completed": len(att_list),
                    "Avg Attempts": round(sum(att_list) / len(att_list), 1),
                    "Max Attempts": max(att_list),
                })
            if struggle_rows:
                sdf = pd.DataFrame(struggle_rows).sort_values("Avg Attempts", ascending=False)
                st.dataframe(
                    sdf, width="stretch", hide_index=True,
                    column_config={
                        "Avg Attempts": st.column_config.NumberColumn(
                            "Avg Attempts", format="%.1f"
                        ),
                    },
                )
    except Exception as _lb_err:
        st.caption(f"Could not load module breakdown: {_lb_err}")


# ─── Main ─────────────────────────────────────────────────────────────────────
def main():
    if not st.session_state.student_name:
        render_login()
        return
    render_sidebar()
    if st.session_state.current_page == "leaderboard":
        render_leaderboard()
    else:
        render_learning()


if __name__ == "__main__":
    main()
