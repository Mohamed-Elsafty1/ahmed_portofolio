"""
components/timeline.py
----------------------
Renders Experience and Education in a visual vertical timeline format
using custom CSS cards and bullet points.
"""

import streamlit as st


def _render_timeline_card(
    role: str,
    company: str,
    location: str,
    period: str,
    bullets: list[str],
    icon: str = "💼",
) -> str:
    """Build the HTML for a single timeline card.

    Args:
        role     (str): Job title or degree name.
        company  (str): Company or institution name.
        location (str): Geographic location.
        period   (str): Date range string.
        bullets  (list[str]): List of achievement bullet points.
        icon     (str): Emoji icon prefix.

    Returns:
        str: Compact, single-line HTML markup for the timeline card.
    """
    bullets_html = "".join(
        f'<div class="timeline-bullet">'
        f'<span class="timeline-bullet-dot">▸</span>{b}</div>'
        for b in bullets
    )
    # Compact (no extra whitespace) so Streamlit's markdown parser
    # never mis-interprets indented closing tags as code blocks.
    return (
        f'<div class="timeline-item">'
        f'<div class="timeline-dot"></div>'
        f'<div class="timeline-card">'
        f'<div class="timeline-role">{icon} {role}</div>'
        f'<div class="timeline-company">{company}</div>'
        f'<div class="timeline-meta">📍 {location} &nbsp;·&nbsp; 🗓️ {period}</div>'
        f'{bullets_html}'
        f'</div>'
        f'</div>'
    )


def render_timeline(experience: list[dict], education: list[dict]) -> None:
    """Render the Experience and Education timeline section.

    Args:
        experience (list[dict]): Work experience entries.
        education  (list[dict]): Education entries.
    """
    st.markdown(
        """
        <div class="accent-line"></div>
        <div class="section-heading">Experience & Education</div>
        <div class="section-subheading">My professional journey</div>
        """,
        unsafe_allow_html=True,
    )

    exp_tab, edu_tab = st.tabs(["💼 Experience", "🎓 Education"])

    with exp_tab:
        html = '<div class="timeline-wrapper">'
        for item in experience:
            html += _render_timeline_card(
                role=item["role"],
                company=item["company"],
                location=item["location"],
                period=item["period"],
                bullets=item["bullets"],
                icon=item.get("icon", "💼"),
            )
        html += "</div>"
        st.markdown(html, unsafe_allow_html=True)

    with edu_tab:
        html = '<div class="timeline-wrapper">'
        for item in education:
            html += _render_timeline_card(
                role=item["degree"],
                company=item["institution"],
                location=item["location"],
                period=item["period"],
                bullets=[],
                icon=item.get("icon", "🎓"),
            )
        html += "</div>"
        st.markdown(html, unsafe_allow_html=True)
