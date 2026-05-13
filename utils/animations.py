"""
utils/animations.py
--------------------
Lottie loader utility and animation CSS constants.
"""

import requests
import streamlit as st
from typing import Optional


# ── Lottie URLs (reliable, publicly hosted) ──────────────────────────────────
LOTTIE_WAVE_URL = "https://assets5.lottiefiles.com/packages/lf20_p8bfn5to.json"
LOTTIE_TECH_URL = "https://assets4.lottiefiles.com/packages/lf20_fcfjwiyb.json"


def load_lottie_url(url: str) -> Optional[dict]:
    """Fetch and return a Lottie animation JSON from a URL.

    Args:
        url (str): Public URL to the Lottie JSON file.

    Returns:
        Optional[dict]: Parsed Lottie JSON, or None on failure.
    """
    try:
        resp = requests.get(url, timeout=6)
        if resp.status_code == 200:
            return resp.json()
    except Exception:
        pass
    return None


# ── Animation CSS ─────────────────────────────────────────────────────────────
ANIMATION_CSS = """
<style>
/* ── Keyframes ───────────────────────────────────────────────────────── */
@keyframes fadeSlideUp {
    from { opacity: 0; transform: translateY(28px); }
    to   { opacity: 1; transform: translateY(0); }
}
@keyframes fadeIn {
    from { opacity: 0; }
    to   { opacity: 1; }
}
@keyframes typing {
    from { width: 0; }
    to   { width: 100%; }
}
@keyframes caretBlink {
    0%, 100% { border-color: #6C63FF; }
    50%       { border-color: transparent; }
}
@keyframes waveHand {
    0%,100%  { transform: rotate(0deg); }
    15%      { transform: rotate(14deg); }
    30%      { transform: rotate(-8deg); }
    45%      { transform: rotate(14deg); }
    60%      { transform: rotate(-4deg); }
    75%      { transform: rotate(10deg); }
}
@keyframes floatY {
    0%, 100% { transform: translateY(0px); }
    50%      { transform: translateY(-10px); }
}
@keyframes glowPulse {
    0%, 100% { box-shadow: 0 0 30px rgba(108,99,255,0.35); }
    50%      { box-shadow: 0 0 60px rgba(108,99,255,0.65), 0 0 80px rgba(67,184,156,0.25); }
}

/* ── Utility animation classes ───────────────────────────────────────── */
.anim-fade-up        { animation: fadeSlideUp 0.7s ease both; }
.anim-delay-1        { animation-delay: 0.10s; }
.anim-delay-2        { animation-delay: 0.25s; }
.anim-delay-3        { animation-delay: 0.45s; }
.anim-delay-4        { animation-delay: 0.65s; }
.anim-delay-5        { animation-delay: 0.85s; }
.anim-delay-6        { animation-delay: 1.05s; }

/* ── Waving hand emoji ───────────────────────────────────────────────── */
.wave-hand {
    display: inline-block;
    font-size: 1.4rem;
    animation: waveHand 2s ease-in-out 1s both;
    transform-origin: 70% 70%;
}

/* ── Typing effect ───────────────────────────────────────────────────── */
.typing-text {
    display: inline-block;
    overflow: hidden;
    white-space: nowrap;
    border-right: 2px solid #6C63FF;
    width: 0;
    animation:
        typing      3.2s steps(48, end) 0.8s both,
        caretBlink  0.75s step-end      0.8s infinite;
    max-width: 100%;
    vertical-align: bottom;
}

/* ── Stat card enhanced hover ────────────────────────────────────────── */
.stat-card {
    transition: transform 0.3s ease, box-shadow 0.3s ease,
                background 0.3s ease, border-color 0.3s ease !important;
    cursor: default;
}
.stat-card:hover {
    transform: translateY(-5px) scale(1.03) !important;
    background: rgba(108,99,255,0.14) !important;
    border-color: rgba(108,99,255,0.55) !important;
    box-shadow: 0 12px 35px rgba(108,99,255,0.30),
                0 0  20px rgba(108,99,255,0.15) !important;
}

/* ── Avatar glow pulse ───────────────────────────────────────────────── */
.hero-photo-ring {
    animation: glowPulse 3s ease-in-out infinite !important;
}

/* ── Tech lottie float ───────────────────────────────────────────────── */
.lottie-float { animation: floatY 4s ease-in-out infinite; }

/* ── CTA button micro animation ──────────────────────────────────────── */
.cta-primary, .cta-secondary {
    transition: transform 0.25s ease, box-shadow 0.25s ease,
                background 0.25s ease !important;
}
.cta-primary:hover  { transform: translateY(-3px) scale(1.04) !important; }
.cta-secondary:hover{ transform: translateY(-3px) scale(1.04) !important; }
</style>
"""


def inject_animation_css() -> None:
    """Inject all animation keyframes and utility classes into the page."""
    st.markdown(ANIMATION_CSS, unsafe_allow_html=True)
