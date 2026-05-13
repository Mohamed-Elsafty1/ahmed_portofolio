"""
components/accomplishments.py
------------------------------
Renders the Accomplishments section as styled highlight cards
and an expandable section for additional context.
"""

import streamlit as st


def render_accomplishments(accomplishments: list[dict]) -> None:
    """Render the Accomplishments / Achievements section.

    Args:
        accomplishments (list[dict]): List of accomplishment dicts
            with 'icon', 'title', and 'detail' keys.
    """
    st.markdown(
        """
        <div class="accent-line"></div>
        <div class="section-heading">Accomplishments</div>
        <div class="section-subheading">Milestones and recognitions</div>
        """,
        unsafe_allow_html=True,
    )

    for item in accomplishments:
        st.markdown(
            f"""
            <div class="accolade-card">
                <div class="accolade-icon">{item['icon']}</div>
                <div>
                    <div class="accolade-title">{item['title']}</div>
                    <div class="accolade-detail">{item['detail']}</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
