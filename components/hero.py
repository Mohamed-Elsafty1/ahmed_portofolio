"""
components/hero.py
------------------
Animated Hero section using a hybrid approach:
  - Custom HTML blocks for all styled content (avatar, name, bio, stats, CTA)
  - st_lottie components placed via Streamlit columns for dynamic animations
  - CSS keyframe animations for fade-in, slide-up, typing effect, and hover glows
"""

import base64
import streamlit as st
from pathlib import Path
from streamlit_lottie import st_lottie

from utils.animations import (
    inject_animation_css,
    load_lottie_url,
    LOTTIE_WAVE_URL,
    LOTTIE_TECH_URL,
)

_ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"
_PROFILE_IMG = _ASSETS_DIR / "profile.jpeg"


def _profile_img_tag() -> str:
    """Return an <img> tag with the profile photo embedded as base64.

    Falls back to the emoji avatar if the file is not found.

    Returns:
        str: HTML string — either an <img> tag or an emoji span.
    """
    if _PROFILE_IMG.exists():
        encoded = base64.b64encode(_PROFILE_IMG.read_bytes()).decode()
        return (
            f'<img src="data:image/jpeg;base64,{encoded}" '
            'style="width:100%;height:100%;object-fit:cover;'
            'border-radius:50%;display:block;"/>'
        )
    return '<span style="font-size:4rem;">👨\u200d💻</span>'

# ── Hero section CSS ─────────────────────────────────────────────────────────
_HERO_CSS = """
<style>
/* ── Hero outer section ─────────────────────────────────────────────── */
.hero-section {
    background: linear-gradient(135deg,
        #060b18 0%, #0d1230 30%, #14103a 60%, #0a1628 100%);
    border-radius: 28px;
    padding: 2.8rem 2.5rem 2.5rem 2.5rem;
    position: relative;
    overflow: hidden;
    margin-bottom: 1.5rem;
}
.hero-section::before {
    content: '';
    position: absolute;
    top: -80px; left: -80px;
    width: 350px; height: 350px;
    background: radial-gradient(circle, rgba(108,99,255,0.22) 0%, transparent 65%);
    pointer-events: none;
}
.hero-section::after {
    content: '';
    position: absolute;
    bottom: -60px; right: 60px;
    width: 280px; height: 280px;
    background: radial-gradient(circle, rgba(67,184,156,0.14) 0%, transparent 65%);
    pointer-events: none;
}

/* ── Identity column ─────────────────────────────────────────────────── */
.hero-identity {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 0.8rem;
    padding-top: 0.5rem;
}
.hero-photo-ring {
    width: 140px; height: 140px;
    border-radius: 50%;
    background: linear-gradient(135deg, #6C63FF 0%, #43B89C 100%);
    padding: 3px;
    box-shadow: 0 0 40px rgba(108,99,255,0.55), 0 0 80px rgba(67,184,156,0.2);
}
.hero-photo-inner {
    width: 100%; height: 100%;
    border-radius: 50%;
    background: linear-gradient(145deg, #161D2F 0%, #0d1230 100%);
    display: flex;
    align-items: center;
    justify-content: center;
    overflow: hidden;
}
.hero-id-name {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1.35rem;
    font-weight: 800;
    text-align: center;
    background: linear-gradient(135deg, #a78bff 0%, #43B89C 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}
.hero-id-role {
    font-size: 0.75rem;
    color: #8892A4;
    text-align: center;
    line-height: 1.5;
}
.hero-id-badge {
    display: inline-flex;
    align-items: center;
    gap: 0.35rem;
    background: rgba(67,184,156,0.12);
    border: 1px solid rgba(67,184,156,0.3);
    color: #43B89C;
    font-size: 0.72rem;
    font-weight: 600;
    padding: 0.28rem 0.75rem;
    border-radius: 20px;
}

/* ── Vertical divider ─────────────────────────────────────────────────── */
.hero-vdivider {
    width: 1px;
    min-height: 320px;
    background: linear-gradient(180deg,
        transparent 0%, rgba(108,99,255,0.45) 30%,
        rgba(67,184,156,0.45) 70%, transparent 100%);
    margin: 0 auto;
}

/* ── Right content ────────────────────────────────────────────────────── */
.hero-greeting2 {
    font-size: 0.82rem;
    color: #43B89C;
    font-weight: 600;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    margin-bottom: 0.6rem;
}
.hero-bio2 {
    font-size: 0.97rem;
    color: #9aa8bd;
    line-height: 1.8;
    margin-bottom: 1.3rem;
}

/* ── 2x2 Stat micro-cards ─────────────────────────────────────────────── */
.stat-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 0.8rem;
    margin-bottom: 1.4rem;
}
.stat-card {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(108,99,255,0.18);
    border-radius: 14px;
    padding: 0.95rem 1rem;
    display: flex;
    align-items: center;
    gap: 0.8rem;
}
.stat-icon  { font-size: 1.5rem; flex-shrink: 0; filter: drop-shadow(0 0 5px rgba(108,99,255,0.5)); }
.stat-value { font-family:'Space Grotesk',sans-serif; font-size:1.5rem; font-weight:800; color:#7fff6e; line-height:1; }
.stat-label { font-size:0.7rem; color:#b0bec5; margin-top:0.12rem; font-weight:500; }

/* ── CTA Buttons ─────────────────────────────────────────────────────── */
.cta-row { display: flex; gap: 0.8rem; flex-wrap: wrap; }
.cta-primary {
    display: inline-flex; align-items: center; gap: 0.4rem;
    background: linear-gradient(135deg, #6C63FF 0%, #9d4edd 100%);
    color: #fff !important; font-size: 0.87rem; font-weight: 700;
    padding: 0.62rem 1.4rem; border-radius: 30px; text-decoration: none;
    box-shadow: 0 4px 20px rgba(108,99,255,0.4);
}
.cta-secondary {
    display: inline-flex; align-items: center; gap: 0.4rem;
    background: transparent; color: #43B89C !important;
    font-size: 0.87rem; font-weight: 700;
    padding: 0.62rem 1.4rem; border-radius: 30px;
    border: 1.5px solid #43B89C; text-decoration: none;
}
</style>
"""

# ── Stats data ────────────────────────────────────────────────────────────────
_STATS = [
    {"icon": "📱", "value": "5+",  "label": "Apps Built",      "delay": "anim-delay-3"},
    {"icon": "⚡", "value": "1K+", "label": "API Req / Week",  "delay": "anim-delay-4"},
    {"icon": "🗓️", "value": "1+",  "label": "Years Flutter",   "delay": "anim-delay-5"},
    {"icon": "☁️", "value": "99%", "label": "Firebase Uptime", "delay": "anim-delay-6"},
]


def _build_stat_cards() -> str:
    """Return compact HTML for the 2x2 stat micro-card grid.

    Returns:
        str: HTML string for the stat grid.
    """
    cards = "".join(
        (
            f'<div class="stat-card anim-fade-up {s["delay"]}">'
            f'<div class="stat-icon">{s["icon"]}</div>'
            f'<div><div class="stat-value">{s["value"]}</div>'
            f'<div class="stat-label">{s["label"]}</div></div>'
            f'</div>'
        )
        for s in _STATS
    )
    return f'<div class="stat-grid">{cards}</div>'


def render_hero(personal: dict, accomplishments: list[dict]) -> None:
    """Render the fully animated multi-panel Hero section.

    Uses a hybrid approach:
      - Custom HTML for all styled/animated static content
      - st_lottie for dynamic Lottie animations
      - Streamlit columns to integrate both seamlessly

    Args:
        personal        (dict): Personal info from CV data.
        accomplishments (list[dict]): Unused – kept for API compatibility.
    """
    # 1 — Inject all animation CSS + hero layout CSS
    inject_animation_css()
    st.markdown(_HERO_CSS, unsafe_allow_html=True)

    # 2 — Load Lottie animations (graceful fallback to None)
    wave_lottie = load_lottie_url(LOTTIE_WAVE_URL)
    tech_lottie = load_lottie_url(LOTTIE_TECH_URL)

    # ── Hero background wrapper (start) ──────────────────────────────────────
    st.markdown('<div class="hero-section">', unsafe_allow_html=True)

    # ── Three columns: identity | divider | content ───────────────────────────
    col_id, col_div, col_right = st.columns([1.2, 0.04, 2.8], gap="small")

    # ── LEFT: Identity ────────────────────────────────────────────────────────
    with col_id:
        name     = personal["name"]
        headline = personal["headline"]

        st.markdown(
            '<div class="hero-identity">'
            '<div class="hero-photo-ring anim-fade-up anim-delay-1">'
            f'<div class="hero-photo-inner" style="overflow:hidden;padding:0;">{_profile_img_tag()}</div>'
            '</div>'
            f'<div class="hero-id-name anim-fade-up anim-delay-2">{name}</div>'
            '<div class="hero-id-role anim-fade-up anim-delay-2">'
            f'<span class="typing-text">⚡ {headline}</span>'
            '</div>'
            '<div class="hero-id-badge anim-fade-up anim-delay-3">🟢 Open to Opportunities</div>'
            '</div>',
            unsafe_allow_html=True,
        )

        # Waving hand Lottie (small, centred)
        if wave_lottie:
            st_lottie(
                wave_lottie,
                height=90,
                width=90,
                speed=0.9,
                loop=True,
                quality="high",
                key="lottie_wave",
            )
        else:
            st.markdown(
                '<div style="text-align:center;font-size:2.5rem;" '
                'class="wave-hand">👋</div>',
                unsafe_allow_html=True,
            )

    # ── DIVIDER ───────────────────────────────────────────────────────────────
    with col_div:
        st.markdown(
            '<div style="display:flex;justify-content:center;height:100%;padding-top:1rem;">'
            '<div class="hero-vdivider"></div>'
            '</div>',
            unsafe_allow_html=True,
        )

    # ── RIGHT: Content ────────────────────────────────────────────────────────
    with col_right:
        bio = personal["bio"]

        # Greeting + bio
        st.markdown(
            '<div class="hero-greeting2 anim-fade-up anim-delay-2">👋 Hello, I\'m Ahmed</div>'
            f'<div class="hero-bio2 anim-fade-up anim-delay-3">{bio}</div>',
            unsafe_allow_html=True,
        )

        # Stat cards + tech Lottie side by side
        stats_col, lottie_col = st.columns([1.4, 1], gap="small")

        with stats_col:
            st.markdown(_build_stat_cards(), unsafe_allow_html=True)

        with lottie_col:
            if tech_lottie:
                st.markdown('<div class="lottie-float">', unsafe_allow_html=True)
                st_lottie(
                    tech_lottie,
                    height=210,
                    speed=0.7,
                    loop=True,
                    quality="high",
                    key="lottie_tech",
                )
                st.markdown('</div>', unsafe_allow_html=True)

        # CTA Buttons
        st.markdown(
            '<div class="cta-row anim-fade-up anim-delay-6">'
            '<a href="#projects" class="cta-primary">🚀 View My Projects</a>'
            '<a href="#contact"  class="cta-secondary">📬 Contact Me</a>'
            '</div>',
            unsafe_allow_html=True,
        )

    # ── Hero background wrapper (end) ─────────────────────────────────────────
    st.markdown('</div>', unsafe_allow_html=True)
