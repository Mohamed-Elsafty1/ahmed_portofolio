"""
components/projects.py
----------------------
Renders the Projects Showcase section as an interactive card grid.
Each card includes tech tags, highlight bullets, and GitHub links.
"""

import streamlit as st


def _tech_tags_html(tech_list: list[str]) -> str:
    """Build HTML for a row of technology tag pills.

    Args:
        tech_list (list[str]): Technology names.

    Returns:
        str: HTML string of tag elements.
    """
    return "".join(
        f'<span class="tech-tag">{t}</span>' for t in tech_list
    )


def _highlights_html(highlights: list[str]) -> str:
    """Build HTML for project highlight bullet points.

    Args:
        highlights (list[str]): Highlight strings.

    Returns:
        str: HTML bullet list.
    """
    return "".join(
        f'<div class="proj-highlight">'
        f'<span class="proj-highlight-dot">✦</span>{h}</div>'
        for h in highlights
    )


def _render_project_card(project: dict) -> str:
    """Build the full HTML card for a single project.

    Args:
        project (dict): Project data dictionary.

    Returns:
        str: Complete card HTML string.
    """
    tech_html = _tech_tags_html(project["tech"])
    highlights_html = _highlights_html(project["highlights"])
    accent = project.get("color", "#6C63FF")

    # GitHub link button
    links_html = ""
    if project.get("github"):
        links_html += (
            f'<a href="{project["github"]}" target="_blank" class="proj-link">'
            f"🐙 GitHub</a>"
        )
    if project.get("live"):
        links_html += (
            f'<a href="{project["live"]}" target="_blank" class="proj-link">'
            f"🚀 Live Demo</a>"
        )

    return f"""
    <div class="proj-card" style="border-top:3px solid {accent};">
        <span class="proj-emoji">{project['emoji']}</span>
        <div class="proj-type">{project['type']}</div>
        <div class="proj-title">{project['name']}</div>
        <div class="proj-desc">{project['description']}</div>
        {highlights_html}
        <div class="proj-footer">
            <div>{tech_html}</div>
            <div style="display:flex;gap:0.4rem;flex-wrap:wrap;">{links_html}</div>
        </div>
    </div>
    """


def render_projects(projects: list[dict]) -> None:
    """Render the full Projects Showcase section.

    Args:
        projects (list[dict]): List of project data dictionaries.
    """
    st.markdown(
        """
        <div class="accent-line"></div>
        <div class="section-heading">Projects Showcase</div>
        <div class="section-subheading">Things I've built and shipped</div>
        """,
        unsafe_allow_html=True,
    )

    # Filter controls
    all_tech: set[str] = set()
    for p in projects:
        all_tech.update(p["tech"])

    selected = st.multiselect(
        "🔍 Filter by technology:",
        options=sorted(all_tech),
        default=[],
        placeholder="Show all projects",
        label_visibility="collapsed",
    )

    filtered = (
        [p for p in projects if any(t in p["tech"] for t in selected)]
        if selected
        else projects
    )

    if not filtered:
        st.info("No projects match the selected filters.", icon="🔎")
        return

    # Render cards in a 2-column grid
    col_pairs = [filtered[i : i + 2] for i in range(0, len(filtered), 2)]
    for pair in col_pairs:
        cols = st.columns(len(pair), gap="medium")
        for col, proj in zip(cols, pair):
            with col:
                st.markdown(_render_project_card(proj), unsafe_allow_html=True)
        st.markdown("<br/>", unsafe_allow_html=True)
