"""
utils/styles.py
---------------
Injects global custom CSS into the Streamlit app via st.markdown.
All design tokens (colors, fonts, spacing) are defined here.
"""

import streamlit as st


def inject_global_css() -> None:
    """Inject the global CSS stylesheet into the Streamlit page."""
    st.markdown(
        """
        <style>
        /* ── Google Font ───────────────────────────────────────────── */
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Space+Grotesk:wght@400;500;700&display=swap');

        /* ── Design Tokens ─────────────────────────────────────────── */
        :root {
            --bg-primary:      #0A0E1A;
            --bg-secondary:    #111827;
            --bg-card:         #161D2F;
            --bg-card-hover:   #1C2540;
            --accent-primary:  #6C63FF;
            --accent-secondary:#43B89C;
            --accent-warm:     #FF6584;
            --text-primary:    #F0F4FF;
            --text-secondary:  #8892A4;
            --text-muted:      #4A5568;
            --border:          rgba(108,99,255,0.18);
            --glow:            rgba(108,99,255,0.25);
            --radius:          16px;
            --radius-sm:       8px;
            --transition:      0.3s ease;
        }

        /* ── Base Reset ─────────────────────────────────────────────── */
        html, body, [data-testid="stAppViewContainer"] {
            background-color: var(--bg-primary) !important;
            font-family: 'Inter', sans-serif;
            color: var(--text-primary);
        }
        [data-testid="stHeader"] { background: transparent !important; }
        [data-testid="stToolbar"] { display: none !important; }

        /* ── Main Content Padding ────────────────────────────────────── */
        .block-container {
            padding: 2rem 3rem 4rem 3rem !important;
            max-width: 1200px !important;
        }

        /* ── Sidebar Styling ────────────────────────────────────────── */
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #111827 0%, #0A0E1A 100%) !important;
            border-right: 1px solid var(--border);
        }
        [data-testid="stSidebar"] * { color: var(--text-primary) !important; }
        .sidebar-avatar {
            width: 100px;
            height: 100px;
            border-radius: 50%;
            background: linear-gradient(135deg, var(--accent-primary), var(--accent-secondary));
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 2.8rem;
            margin: 0 auto 1rem auto;
            box-shadow: 0 0 30px var(--glow);
        }
        .sidebar-name {
            text-align: center;
            font-family: 'Space Grotesk', sans-serif;
            font-size: 1.1rem;
            font-weight: 700;
            color: var(--text-primary);
            margin-bottom: 0.2rem;
        }
        .sidebar-role {
            text-align: center;
            font-size: 0.75rem;
            color: var(--accent-primary);
            font-weight: 500;
            letter-spacing: 0.04em;
            margin-bottom: 1.2rem;
        }
        .sidebar-divider {
            border: none;
            border-top: 1px solid var(--border);
            margin: 1rem 0;
        }
        .sidebar-nav-label {
            font-size: 0.7rem;
            letter-spacing: 0.12em;
            text-transform: uppercase;
            color: var(--text-muted);
            margin-bottom: 0.5rem;
            padding-left: 0.3rem;
        }
        .sidebar-link {
            display: flex;
            align-items: center;
            gap: 0.6rem;
            padding: 0.55rem 0.8rem;
            border-radius: var(--radius-sm);
            text-decoration: none;
            color: var(--text-secondary) !important;
            font-size: 0.88rem;
            font-weight: 500;
            transition: all var(--transition);
            margin-bottom: 0.2rem;
        }
        .sidebar-link:hover {
            background: rgba(108,99,255,0.12);
            color: var(--accent-primary) !important;
            transform: translateX(4px);
        }
        .sidebar-badge {
            display: inline-block;
            background: rgba(108,99,255,0.15);
            color: var(--accent-primary);
            padding: 0.18rem 0.6rem;
            border-radius: 20px;
            font-size: 0.72rem;
            font-weight: 600;
            border: 1px solid rgba(108,99,255,0.3);
        }

        /* ── Section Headings ───────────────────────────────────────── */
        .section-heading {
            font-family: 'Space Grotesk', sans-serif;
            font-size: 1.9rem;
            font-weight: 700;
            color: var(--text-primary);
            margin-bottom: 0.3rem;
        }
        .section-subheading {
            font-size: 0.9rem;
            color: var(--text-secondary);
            margin-bottom: 2rem;
        }
        .accent-line {
            width: 48px;
            height: 4px;
            background: linear-gradient(90deg, var(--accent-primary), var(--accent-secondary));
            border-radius: 2px;
            margin-bottom: 0.6rem;
        }

        /* ── Hero Section ───────────────────────────────────────────── */
        .hero-wrapper {
            background: linear-gradient(135deg, #111827 0%, #161D2F 50%, #0f1729 100%);
            border: 1px solid var(--border);
            border-radius: 24px;
            padding: 3rem 3.5rem;
            position: relative;
            overflow: hidden;
            margin-bottom: 2.5rem;
            box-shadow: 0 8px 40px rgba(0,0,0,0.4);
        }
        .hero-wrapper::before {
            content: '';
            position: absolute;
            top: -60px; right: -60px;
            width: 300px; height: 300px;
            background: radial-gradient(circle, rgba(108,99,255,0.18) 0%, transparent 70%);
            pointer-events: none;
        }
        .hero-wrapper::after {
            content: '';
            position: absolute;
            bottom: -40px; left: -40px;
            width: 200px; height: 200px;
            background: radial-gradient(circle, rgba(67,184,156,0.12) 0%, transparent 70%);
            pointer-events: none;
        }
        .hero-greeting {
            font-size: 0.95rem;
            color: var(--accent-secondary);
            font-weight: 600;
            letter-spacing: 0.06em;
            text-transform: uppercase;
            margin-bottom: 0.5rem;
        }
        .hero-name {
            font-family: 'Space Grotesk', sans-serif;
            font-size: 3.6rem;
            font-weight: 800;
            line-height: 1.1;
            margin-bottom: 0.6rem;
            background: linear-gradient(135deg, #F0F4FF 0%, var(--accent-primary) 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }
        .hero-headline {
            font-size: 1.2rem;
            color: var(--accent-primary);
            font-weight: 500;
            margin-bottom: 1.2rem;
        }
        .hero-bio {
            font-size: 1rem;
            color: var(--text-secondary);
            line-height: 1.75;
            max-width: 620px;
            margin-bottom: 2rem;
        }
        .hero-stat-grid {
            display: flex;
            gap: 2rem;
            flex-wrap: wrap;
        }
        .hero-stat {
            text-align: center;
        }
        .hero-stat-value {
            font-family: 'Space Grotesk', sans-serif;
            font-size: 2rem;
            font-weight: 700;
            color: var(--text-primary);
        }
        .hero-stat-label {
            font-size: 0.75rem;
            color: var(--text-muted);
            text-transform: uppercase;
            letter-spacing: 0.08em;
        }
        .hero-avatar-circle {
            width: 160px;
            height: 160px;
            border-radius: 50%;
            background: linear-gradient(135deg, var(--accent-primary) 0%, var(--accent-secondary) 100%);
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 5rem;
            box-shadow: 0 0 50px var(--glow), 0 0 80px rgba(67,184,156,0.15);
            margin: auto;
        }

        /* ── Skill Bars ─────────────────────────────────────────────── */
        .skill-item { margin-bottom: 1.1rem; }
        .skill-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 0.4rem;
        }
        .skill-name {
            font-size: 0.88rem;
            font-weight: 600;
            color: var(--text-primary);
        }
        .skill-pct {
            font-size: 0.78rem;
            color: var(--accent-primary);
            font-weight: 600;
        }
        .skill-track {
            height: 6px;
            background: rgba(255,255,255,0.06);
            border-radius: 99px;
            overflow: hidden;
        }
        .skill-fill {
            height: 100%;
            border-radius: 99px;
            background: linear-gradient(90deg, var(--accent-primary), var(--accent-secondary));
            transition: width 1s ease;
        }
        .soft-tag {
            display: inline-block;
            background: rgba(108,99,255,0.12);
            border: 1px solid rgba(108,99,255,0.25);
            color: var(--accent-primary);
            padding: 0.35rem 0.85rem;
            border-radius: 20px;
            font-size: 0.8rem;
            font-weight: 500;
            margin: 0.25rem;
            transition: all var(--transition);
        }
        .soft-tag:hover {
            background: var(--accent-primary);
            color: #fff;
        }

        /* ── Tech Tag Pills ─────────────────────────────────────────── */
        .tech-tag {
            display: inline-block;
            background: rgba(67,184,156,0.1);
            border: 1px solid rgba(67,184,156,0.25);
            color: var(--accent-secondary);
            padding: 0.22rem 0.65rem;
            border-radius: 20px;
            font-size: 0.72rem;
            font-weight: 600;
            margin: 0.15rem;
            letter-spacing: 0.02em;
        }

        /* ── Timeline ───────────────────────────────────────────────── */
        .timeline-wrapper { position: relative; padding-left: 2.5rem; }
        .timeline-wrapper::before {
            content: '';
            position: absolute;
            left: 0.75rem;
            top: 0; bottom: 0;
            width: 2px;
            background: linear-gradient(180deg, var(--accent-primary), transparent);
        }
        .timeline-item { position: relative; margin-bottom: 2rem; }
        .timeline-dot {
            position: absolute;
            left: -1.85rem;
            top: 0.4rem;
            width: 14px; height: 14px;
            border-radius: 50%;
            background: var(--accent-primary);
            border: 3px solid var(--bg-primary);
            box-shadow: 0 0 10px var(--glow);
        }
        .timeline-card {
            background: var(--bg-card);
            border: 1px solid var(--border);
            border-radius: var(--radius);
            padding: 1.4rem 1.6rem;
            transition: all var(--transition);
        }
        .timeline-card:hover {
            border-color: var(--accent-primary);
            box-shadow: 0 4px 20px var(--glow);
            transform: translateY(-2px);
        }
        .timeline-role {
            font-family: 'Space Grotesk', sans-serif;
            font-size: 1.05rem;
            font-weight: 700;
            color: var(--text-primary);
        }
        .timeline-company {
            font-size: 0.88rem;
            color: var(--accent-primary);
            font-weight: 500;
            margin-bottom: 0.2rem;
        }
        .timeline-meta {
            font-size: 0.78rem;
            color: var(--text-muted);
            margin-bottom: 0.8rem;
        }
        .timeline-bullet {
            font-size: 0.85rem;
            color: var(--text-secondary);
            padding: 0.2rem 0;
            display: flex;
            align-items: flex-start;
            gap: 0.5rem;
            line-height: 1.55;
        }
        .timeline-bullet-dot {
            color: var(--accent-secondary);
            margin-top: 0.1rem;
            flex-shrink: 0;
        }

        /* ── Project Cards ──────────────────────────────────────────── */
        .proj-card {
            background: var(--bg-card);
            border: 1px solid var(--border);
            border-radius: var(--radius);
            padding: 1.6rem;
            height: 100%;
            transition: all var(--transition);
            position: relative;
            overflow: hidden;
        }
        .proj-card::before {
            content: '';
            position: absolute;
            top: 0; left: 0; right: 0;
            height: 3px;
        }
        .proj-card:hover {
            transform: translateY(-5px);
            border-color: rgba(108,99,255,0.5);
            box-shadow: 0 12px 40px rgba(0,0,0,0.35), 0 0 20px var(--glow);
        }
        .proj-emoji {
            font-size: 2.2rem;
            margin-bottom: 0.8rem;
            display: block;
        }
        .proj-type {
            font-size: 0.7rem;
            color: var(--text-muted);
            text-transform: uppercase;
            letter-spacing: 0.1em;
            font-weight: 600;
            margin-bottom: 0.4rem;
        }
        .proj-title {
            font-family: 'Space Grotesk', sans-serif;
            font-size: 1.15rem;
            font-weight: 700;
            color: var(--text-primary);
            margin-bottom: 0.6rem;
        }
        .proj-desc {
            font-size: 0.85rem;
            color: var(--text-secondary);
            line-height: 1.65;
            margin-bottom: 1rem;
        }
        .proj-highlight {
            font-size: 0.8rem;
            color: var(--text-secondary);
            display: flex;
            align-items: flex-start;
            gap: 0.4rem;
            margin-bottom: 0.3rem;
        }
        .proj-highlight-dot { color: var(--accent-secondary); flex-shrink: 0; }
        .proj-footer {
            margin-top: 1.2rem;
            padding-top: 1rem;
            border-top: 1px solid var(--border);
            display: flex;
            align-items: center;
            justify-content: space-between;
            flex-wrap: wrap;
            gap: 0.5rem;
        }
        .proj-link {
            display: inline-flex;
            align-items: center;
            gap: 0.35rem;
            font-size: 0.8rem;
            font-weight: 600;
            color: var(--accent-primary);
            text-decoration: none;
            padding: 0.3rem 0.8rem;
            border: 1px solid rgba(108,99,255,0.3);
            border-radius: 20px;
            transition: all var(--transition);
        }
        .proj-link:hover {
            background: var(--accent-primary);
            color: #fff;
            border-color: var(--accent-primary);
        }

        /* ── Accomplishment Card ─────────────────────────────────────── */
        .accolade-card {
            background: var(--bg-card);
            border: 1px solid var(--border);
            border-radius: var(--radius);
            padding: 1.2rem 1.6rem;
            display: flex;
            align-items: flex-start;
            gap: 1rem;
            transition: all var(--transition);
            margin-bottom: 0.8rem;
        }
        .accolade-card:hover {
            border-color: var(--accent-primary);
            box-shadow: 0 4px 20px var(--glow);
        }
        .accolade-icon {
            font-size: 2rem;
            flex-shrink: 0;
        }
        .accolade-title {
            font-weight: 700;
            font-size: 0.95rem;
            color: var(--text-primary);
            margin-bottom: 0.25rem;
        }
        .accolade-detail {
            font-size: 0.83rem;
            color: var(--text-secondary);
            line-height: 1.55;
        }

        /* ── Contact Cards ──────────────────────────────────────────── */
        .contact-card {
            background: var(--bg-card);
            border: 1px solid var(--border);
            border-radius: var(--radius);
            padding: 1.8rem;
            text-align: center;
            transition: all var(--transition);
            text-decoration: none;
            display: block;
        }
        .contact-card:hover {
            border-color: var(--accent-primary);
            box-shadow: 0 8px 30px var(--glow);
            transform: translateY(-4px);
        }
        .contact-icon { font-size: 2.2rem; margin-bottom: 0.6rem; }
        .contact-label {
            font-size: 0.78rem;
            color: var(--text-muted);
            text-transform: uppercase;
            letter-spacing: 0.1em;
            margin-bottom: 0.3rem;
        }
        .contact-value {
            font-size: 0.88rem;
            font-weight: 600;
            color: var(--text-primary);
        }

        /* ── Tabs Customization ──────────────────────────────────────── */
        [data-testid="stTabs"] [role="tablist"] {
            background: var(--bg-secondary);
            border-radius: var(--radius-sm);
            padding: 0.25rem;
            border: 1px solid var(--border);
        }
        [data-testid="stTabs"] [role="tab"] {
            color: var(--text-secondary) !important;
            font-weight: 500;
            font-size: 0.88rem;
            border-radius: var(--radius-sm) !important;
            padding: 0.4rem 1.1rem !important;
        }
        [data-testid="stTabs"] [aria-selected="true"] {
            background: var(--accent-primary) !important;
            color: #fff !important;
        }
        [data-testid="stTabs"] [role="tab"]:hover {
            color: var(--accent-primary) !important;
        }

        /* ── Progress Bar Override ───────────────────────────────────── */
        [data-testid="stProgress"] > div > div {
            background: linear-gradient(90deg, var(--accent-primary), var(--accent-secondary)) !important;
        }

        /* ── Divider ─────────────────────────────────────────────────── */
        hr { border-color: var(--border) !important; }

        /* ── Scrollbar ───────────────────────────────────────────────── */
        ::-webkit-scrollbar { width: 6px; }
        ::-webkit-scrollbar-track { background: var(--bg-primary); }
        ::-webkit-scrollbar-thumb {
            background: var(--accent-primary);
            border-radius: 3px;
        }

        /* ── Streamlit default overrides ─────────────────────────────── */
        .stMarkdown p { color: var(--text-secondary); }
        </style>
        """,
        unsafe_allow_html=True,
    )
