"""
components/contact.py
---------------------
Renders the Contact section with clickable cards for LinkedIn,
GitHub, Email, and Phone.
"""

import streamlit as st


def render_contact(personal: dict) -> None:
    """Render the Contact section with icon cards.

    Args:
        personal (dict): Personal info from CV data.
    """
    st.markdown(
        """
        <div class="accent-line"></div>
        <div class="section-heading">Get In Touch</div>
        <div class="section-subheading">
            I'm open to internships, collaborations, and exciting projects.
            Feel free to reach out!
        </div>
        """,
        unsafe_allow_html=True,
    )

    contacts = [
        {
            "icon": "💼",
            "label": "LinkedIn",
            "value": "ahmed-hegazy",
            "url": personal["linkedin"],
        },
        {
            "icon": "🐙",
            "label": "GitHub",
            "value": "Ahmed4r",
            "url": personal["github"],
        },
        {
            "icon": "📧",
            "label": "Email",
            "value": personal["email"],
            "url": f"mailto:{personal['email']}",
        },
        {
            "icon": "📱",
            "label": "Phone",
            "value": personal["phone"],
            "url": f"tel:{personal['phone']}",
        },
    ]

    cols = st.columns(len(contacts), gap="medium")
    for col, contact in zip(cols, contacts):
        with col:
            st.markdown(
                f"""
                <a href="{contact['url']}" target="_blank" class="contact-card">
                    <div class="contact-icon">{contact['icon']}</div>
                    <div class="contact-label">{contact['label']}</div>
                    <div class="contact-value">{contact['value']}</div>
                </a>
                """,
                unsafe_allow_html=True,
            )

    # Footer note
    st.markdown(
        """
        <div style="text-align:center;margin-top:3rem;padding:1.5rem;
                    border-top:1px solid rgba(108,99,255,0.18);">
            <div style="font-size:0.8rem;color:#4A5568;">
                Built with ❤️ using
                <span style="color:#6C63FF;font-weight:600;">Streamlit</span>
                &nbsp;·&nbsp; Ahmed Hegazy © 2024
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
