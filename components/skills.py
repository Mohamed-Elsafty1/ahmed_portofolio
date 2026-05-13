"""
components/skills.py
--------------------
Renders the Technical Skills section using custom HTML skill bars,
tech tag pills, and soft-skill tags. Uses st.tabs for grouping.
"""

import streamlit as st


def _render_skill_bar(name: str, level: int, color: str = "#6C63FF") -> str:
    """Build an HTML string for a single animated skill bar.

    Args:
        name  (str): Skill name.
        level (int): Proficiency percentage (0-100).
        color (str): Accent color hex.

    Returns:
        str: HTML markup for the skill bar.
    """
    return f"""
    <div class="skill-item">
        <div class="skill-header">
            <span class="skill-name">{name}</span>
        </div>
        <div class="skill-track">
            <div class="skill-fill" style="width:{level}%;
                 background:linear-gradient(90deg,{color},#43B89C);"></div>
        </div>
    </div>
    """


def render_skills(skills: dict) -> None:
    """Render the full Technical Skills section.

    Args:
        skills (dict): Skills data with 'languages', 'frameworks',
                       'tools', and 'soft_skills' keys.
    """
    st.markdown(
        """
        <div class="accent-line"></div>
        <div class="section-heading">Technical Skills</div>
        <div class="section-subheading">Technologies I work with daily</div>
        """,
        unsafe_allow_html=True,
    )

    tab_lang, tab_fw, tab_tools, tab_soft = st.tabs(
        ["🧑‍💻 Languages", "📦 Frameworks", "🛠️ Dev Tools", "🤝 Soft Skills"]
    )

    with tab_lang:
        html = "".join(
            _render_skill_bar(s["name"], s["level"], "#6C63FF")
            for s in skills["languages"]
        )
        st.markdown(html, unsafe_allow_html=True)

    with tab_fw:
        html = "".join(
            _render_skill_bar(s["name"], s["level"], "#43B89C")
            for s in skills["frameworks"]
        )
        st.markdown(html, unsafe_allow_html=True)

    with tab_tools:
        html = "".join(
            _render_skill_bar(s["name"], s["level"], "#FF6584")
            for s in skills["tools"]
        )
        st.markdown(html, unsafe_allow_html=True)

    with tab_soft:
        tags_html = "".join(
            f'<span class="soft-tag">{skill}</span>'
            for skill in skills["soft_skills"]
        )
        st.markdown(
            f'<div style="padding:1rem 0;">{tags_html}</div>',
            unsafe_allow_html=True,
        )
