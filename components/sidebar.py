"""
components/sidebar.py
---------------------
Renders the application sidebar with avatar, navigation links,
contact links, and location info.
"""

import streamlit as st


def render_sidebar(personal: dict) -> None:
    """Render the styled sidebar with profile info and contact links.

    Args:
        personal (dict): Personal info section from CV data.
    """
    with st.sidebar:
        st.markdown(
            f"""
            <div class="sidebar-avatar">👨‍💻</div>
            <div class="sidebar-name">{personal['name']}</div>
            <div class="sidebar-role">{personal['headline']}</div>
            <hr class="sidebar-divider"/>
            """,
            unsafe_allow_html=True,
        )

        st.markdown('<div class="sidebar-nav-label">📍 Location</div>', unsafe_allow_html=True)
        st.markdown(
            f'<div style="font-size:0.82rem;color:#8892A4;padding:0 0.3rem 1rem 0.3rem;">'
            f'📌 {personal["location"]}</div>',
            unsafe_allow_html=True,
        )

        st.markdown('<hr class="sidebar-divider"/>', unsafe_allow_html=True)
        st.markdown('<div class="sidebar-nav-label">🔗 Connect</div>', unsafe_allow_html=True)

        links = [
            ("🐙", "GitHub", personal["github"]),
            ("💼", "LinkedIn", personal["linkedin"]),
            ("📧", "Email", f"mailto:{personal['email']}"),
            ("📱", "Phone", f"tel:{personal['phone']}"),
        ]
        for icon, label, url in links:
            st.markdown(
                f'<a href="{url}" target="_blank" class="sidebar-link">'
                f'{icon} {label}</a>',
                unsafe_allow_html=True,
            )

        st.markdown('<hr class="sidebar-divider"/>', unsafe_allow_html=True)
        st.markdown('<div class="sidebar-nav-label">🏷️ Status</div>', unsafe_allow_html=True)
        st.markdown(
            '<span class="sidebar-badge">🟢 Open to Opportunities</span>',
            unsafe_allow_html=True,
        )
        st.markdown("<br/>", unsafe_allow_html=True)
