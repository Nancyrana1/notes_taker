"""Clean modern dark theme for Streamlit pages."""

import streamlit as st

def inject_3d_theme() -> None:
    st.markdown(
""" <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet"> <style>
html, body, input, button, textarea, [data-testid="stMarkdown"] {
font-family: 'Inter', ui-sans-serif, system-ui, sans-serif !important;
color: #F3F4F6;
}


        /* ===== Background ===== */
        .stApp {
            background: linear-gradient(135deg, #22315E, #2C3F78);
        }

        /* ===== Sidebar ===== */
        section[data-testid="stSidebar"] > div {
            background: rgba(92, 120, 182, 0.95);
            backdrop-filter: blur(8px);
            border-right: 1px solid #2C3F78;
        }

        /* ===== Cards ===== */
        .depth-card {
            transform: perspective(1100px) rotateX(2.5deg);
            transform-style: preserve-3d;
            border-radius: 16px;
            padding: 1.35rem 1.5rem;
            background: #2C3F78;
            border: 1px solid #3B5096;
            box-shadow: 0 8px 24px rgba(0,0,0,0.25);
            margin-bottom: 0.5rem;
            transition: transform 0.2s ease, box-shadow 0.2s ease;
        }

        .depth-card:hover {
            transform: perspective(1100px) rotateX(1deg) translateY(-2px);
            box-shadow: 0 14px 36px rgba(0,0,0,0.35);
        }

        .depth-card h3 {
            margin: 0 0 0.5rem 0;
            font-size: 1.05rem;
            font-weight: 700;
            letter-spacing: -0.02em;
            color: #A78BFA;
        }

        .depth-card p {
            margin: 0;
            line-height: 1.55;
            color: #9CA3AF;
            font-size: 1.05rem;
        }

        /* ===== Headings ===== */
        h1.hero-3d {
            font-size: clamp(2.2rem, 4.5vw, 3.2rem);
            font-weight: 800;
            letter-spacing: -0.035em;
            line-height: 1.12;
            margin-bottom: 0.4rem;
            color: #F3F4F6;
        }

        p.lead-warm {
            font-size: 1.2rem;
            line-height: 1.6;
            max-width: 44rem;
            color: #9CA3AF;
        }

        /* ===== Pills ===== */
        .glow-pill {
            display: inline-block;
            padding: 0.32rem 0.85rem;
            border-radius: 999px;
            font-size: 0.76rem;
            font-weight: 700;
            letter-spacing: 0.05em;
            text-transform: uppercase;
            background: #818CF8;
            border: none;
            color: white;
            box-shadow: 0 3px 10px rgba(0,0,0,0.25);
            margin-bottom: 0.75rem;
        }

        /* ===== Divider ===== */
        hr.soft-3d {
            border: none;
            height: 1px;
            background: linear-gradient(90deg, transparent, #3B5096, transparent);
            margin: 2.25rem 0;
        }

        /* ===== Journal Frame ===== */
        .journal-frame {
            border-radius: 20px;
            padding: 1.5rem;
            background: #2C3F78;
            border: 1px solid #3B5096;
            box-shadow: 0 8px 28px rgba(0,0,0,0.3);
        }

        .journal-title {
            font-size: 1.4rem;
            font-weight: 800;
            margin: 0 0 0.25rem 0;
            color: #A78BFA;
        }

        .journal-whisper {
            font-size: 0.94rem;
            color: #9CA3AF;
            margin-bottom: 1rem;
        }

        /* ===== Notes ===== */
        .note-bubble {
            border-radius: 14px;
            padding: 1rem;
            margin: 0.65rem 0;
            background: #22315E;
            border-left: 4px solid #818CF8;
            box-shadow: 0 3px 12px rgba(0,0,0,0.25);
        }

        .note-body { 
            color: #F3F4F6; 
            margin-top: 0.5rem; 
        }

        /* ===== Prompt Box ===== */
        .prompt-box {
            background: #3B5096;
            border-radius: 12px;
            padding: 0.8rem 1rem;
            margin: 0.5rem 0;
            color: #F3F4F6;
            font-size: 0.94rem;
        }

        /* ===== Buttons ===== */
        button[kind="secondary"] {
            background-color: #818CF8 !important;
            border: none !important;
            color: #fff !important;
        }

        button[kind="secondary"]:hover {
            background-color: #A78BFA !important;
        }

    </style>
    """,
    unsafe_allow_html=True,
)

