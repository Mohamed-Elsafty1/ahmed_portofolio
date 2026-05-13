"""
main.py
-------
Entry point for Ahmed Hegazy's Portfolio Streamlit application.

Run with:
    streamlit run main.py
"""

import streamlit as st

from utils.data_loader import load_cv_data
from utils.styles import inject_global_css
from utils.animations import inject_animation_css
from components.sidebar import render_sidebar
from components.hero import render_hero
from components.skills import render_skills
from components.timeline import render_timeline
from components.projects import render_projects
from components.accomplishments import render_accomplishments
from components.contact import render_contact


# ── Page configuration ──────────────────────────────────────────────────────
st.set_page_config(
    page_title="Ahmed Hegazy | Flutter Developer",
    page_icon="👨‍💻",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        "Get Help": "mailto:ahmedrady03@gmail.com",
        "About": "Ahmed Hegazy — Flutter Developer & CS Student Portfolio",
    },
)


def main() -> None:
    """Bootstrap and render the full portfolio application."""
    # Inject global styles first
    inject_global_css()

    # Load CV data from JSON
    data = load_cv_data()
    personal       = data["personal"]
    education      = data["education"]
    experience     = data["experience"]
    skills         = data["skills"]
    projects       = data["projects"]
    accomplishments = data["accomplishments"]

    # ── Sidebar ──────────────────────────────────────────────────────────────
    render_sidebar(personal)

    # ── Main content ─────────────────────────────────────────────────────────
    # Hero
    render_hero(personal, accomplishments)

    st.markdown("<br/>", unsafe_allow_html=True)

    # Section navigation via anchor tabs at the top
    sections = {
        "🧑‍💻 Skills": "skills",
        "📅 Journey": "timeline",
        "🚀 Projects": "projects",
        "🏆 Achievements": "accomplishments",
        "📬 Contact": "contact",
    }

    nav_cols = st.columns(len(sections))
    for col, (label, anchor) in zip(nav_cols, sections.items()):
        with col:
            st.markdown(
                f'<a href="#{anchor}" style="display:block;text-align:center;'
                f"padding:0.5rem;background:rgba(108,99,255,0.08);"
                f"border:1px solid rgba(108,99,255,0.2);border-radius:8px;"
                f"font-size:0.8rem;font-weight:600;color:#6C63FF;"
                f'text-decoration:none;">{label}</a>',
                unsafe_allow_html=True,
            )

    st.markdown("<br/>", unsafe_allow_html=True)
    st.markdown('<hr style="border-color:rgba(108,99,255,0.15);"/>', unsafe_allow_html=True)

    # ── Skills ───────────────────────────────────────────────────────────────
    st.markdown('<div id="skills"></div>', unsafe_allow_html=True)
    render_skills(skills)

    st.markdown("<br/>", unsafe_allow_html=True)
    st.markdown('<hr style="border-color:rgba(108,99,255,0.1);"/>', unsafe_allow_html=True)

    # ── Timeline ─────────────────────────────────────────────────────────────
    st.markdown('<div id="timeline"></div>', unsafe_allow_html=True)
    render_timeline(experience, education)

    st.markdown("<br/>", unsafe_allow_html=True)
    st.markdown('<hr style="border-color:rgba(108,99,255,0.1);"/>', unsafe_allow_html=True)

    # ── Projects ─────────────────────────────────────────────────────────────
    st.markdown('<div id="projects"></div>', unsafe_allow_html=True)
    render_projects(projects)

    st.markdown("<br/>", unsafe_allow_html=True)
    st.markdown('<hr style="border-color:rgba(108,99,255,0.1);"/>', unsafe_allow_html=True)

    # ── Accomplishments ───────────────────────────────────────────────────────
    st.markdown('<div id="accomplishments"></div>', unsafe_allow_html=True)
    render_accomplishments(accomplishments)

    st.markdown("<br/>", unsafe_allow_html=True)
    st.markdown('<hr style="border-color:rgba(108,99,255,0.1);"/>', unsafe_allow_html=True)

    # ── Contact ───────────────────────────────────────────────────────────────
    st.markdown('<div id="contact"></div>', unsafe_allow_html=True)
    render_contact(personal)


if __name__ == "__main__":
    main()
