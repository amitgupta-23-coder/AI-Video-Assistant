import streamlit as st


def apply_styles() -> None:
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');

        :root {
          --bg: #0b0d12;
          --surface: #11151d;
          --surface-2: #151b26;
          --border: rgba(151, 164, 190, .14);
          --text: #eef1f8;
          --muted: #8c96aa;
          --accent: #8b7cff;
        }

        html, body, [class*="css"] {
          font-family: 'DM Sans', sans-serif;
        }
        .stApp { background: var(--bg); color: var(--text); }
        [data-testid="stHeader"] { background: rgba(11,13,18,.82); }
        [data-testid="stSidebar"] {
          background: #0e1118;
          border-right: 1px solid var(--border);
        }
        [data-testid="stSidebar"] > div:first-child { padding-top: 1.35rem; }
        .block-container { padding-top: 2.2rem; padding-bottom: 3rem; max-width: 1480px; }
        h1, h2, h3, .page-title { font-family: 'Space Grotesk', sans-serif !important; letter-spacing: -.035em; }
        p, label, .stMarkdown { color: #dce1ec; }
        [data-testid="stMetric"] {
          background: var(--surface);
          border: 1px solid var(--border);
          border-radius: 14px;
          padding: 16px 18px;
        }
        [data-testid="stMetricLabel"] { color: var(--muted) !important; }
        [data-testid="stMetricValue"] { color: var(--text) !important; }
        [data-testid="stTextInput"] input, [data-testid="stTextArea"] textarea,
        [data-testid="stSelectbox"] div[data-baseweb="select"] > div {
          background: #10151e !important;
          border: 1px solid rgba(151,164,190,.2) !important;
          border-radius: 10px !important;
          color: var(--text) !important;
        }
        [data-testid="stFileUploader"] section {
          background: #10151e;
          border: 1px dashed rgba(139,124,255,.45);
          border-radius: 12px;
        }
        .stButton > button, .stFormSubmitButton > button {
          border-radius: 10px;
          min-height: 2.55rem;
          font-weight: 600;
          transition: all .18s ease;
        }
        .stButton > button:hover, .stFormSubmitButton > button:hover {
          border-color: #9b8fff;
          transform: translateY(-1px);
        }
        [data-testid="stTabs"] button { color: #aeb7c8; }
        [data-testid="stTabs"] button[aria-selected="true"] {
          color: #c7bdff;
          border-bottom-color: #8b7cff;
        }
        [data-testid="stChatMessage"] {
          background: #11151d;
          border: 1px solid var(--border);
          border-radius: 14px;
          margin-bottom: 10px;
        }
        [data-testid="stExpander"] {
          background: var(--surface);
          border: 1px solid var(--border);
          border-radius: 12px;
        }
        .brand-lockup { display:flex; align-items:center; gap:11px; padding: 0 2px 22px; }
        .brand-mark {
          width:38px; height:38px; border-radius:12px; display:flex; align-items:center;
          justify-content:center; color:white; font-size:23px; font-weight:700;
          background: linear-gradient(145deg,#8b7cff,#5268d9);
          box-shadow: 0 7px 24px rgba(112,94,230,.25);
        }
        .brand-name { font:700 19px 'Space Grotesk',sans-serif; color:#f4f5fb; letter-spacing:-.04em; }
        .brand-tagline { font-size:8px; letter-spacing:.15em; color:#7f899d; margin-top:1px; }
        .side-label { color:#687388; font-size:10px; font-weight:700; letter-spacing:.15em; margin: 12px 0 9px 8px; }
        .recent-label { margin-top:27px; }
        .sidebar-empty { color:#707b90; font-size:12px; line-height:1.5; padding:4px 8px; }
        .sidebar-spacer { height:80px; }
        .profile-card { display:flex; align-items:center; gap:10px; padding:12px 9px; border:1px solid var(--border); border-radius:12px; background:#121721; }
        .avatar { width:31px; height:31px; border-radius:50%; display:grid; place-items:center; background:#292746; color:#c5bcff; font-size:11px; font-weight:700; }
        .profile-name { color:#e7eaf2; font-size:12px; font-weight:600; }
        .profile-plan { color:#7e899d; font-size:10px; }
        .profile-more { margin-left:auto; color:#7e899d; }
        .eyebrow { color:#9a8cff; font-size:10px; font-weight:700; letter-spacing:.17em; margin-bottom:10px; }
        .page-title { color:#f1f3fa; font-size:clamp(27px,3vw,39px); line-height:1.13; font-weight:650; max-width:900px; }
        .page-subtitle { color:#929db1; font-size:14px; margin-top:10px; margin-bottom:26px; max-width:780px; line-height:1.65; }
        .source-card { background:linear-gradient(135deg,rgba(27,31,47,.98),rgba(17,21,30,.98)); border:1px solid rgba(139,124,255,.25); border-radius:17px; padding:22px 23px 18px; margin: 20px 0 30px; box-shadow:0 18px 50px rgba(0,0,0,.16); }
        .source-card-title { color:#f0f1fa; font:600 18px 'Space Grotesk',sans-serif; margin-bottom:4px; }
        .source-card-subtitle { color:#929db1; font-size:12px; margin-bottom:16px; }
        .section-row { display:flex; align-items:center; justify-content:space-between; margin: 27px 0 13px; }
        .section-heading { color:#edf0f7; font:600 17px 'Space Grotesk',sans-serif; margin: 19px 0 10px; }
        .section-subtitle { color:#7f8a9e; font-size:12px; margin-top:3px; }
        .metric-card { background:#11151d; border:1px solid var(--border); border-radius:14px; padding:15px 16px; min-height:118px; }
        .metric-top { display:flex; justify-content:space-between; align-items:center; }
        .metric-icon { color:#a99cff; font-size:18px; }
        .metric-detail { color:#69758a; font-size:10px; }
        .metric-value { color:#f2f3fa; font:600 27px 'Space Grotesk',sans-serif; margin-top:11px; }
        .metric-label { color:#8994a8; font-size:11px; margin-top:1px; }
        .empty-state { text-align:center; border:1px dashed rgba(151,164,190,.22); background:rgba(17,21,29,.55); border-radius:16px; padding:38px 20px; margin-top:10px; }
        .empty-symbol { color:#9487ff; font-size:30px; margin-bottom:9px; }
        .empty-title { color:#e8ebf4; font:600 17px 'Space Grotesk',sans-serif; }
        .empty-copy { color:#8490a5; font-size:12px; max-width:430px; margin:7px auto 0; line-height:1.6; }
        .status-pill { display:inline-block; color:#81d9b1; background:rgba(51,177,125,.10); border:1px solid rgba(81,198,148,.18); padding:4px 9px; border-radius:99px; font-size:10px; font-weight:600; }
        .empty-inline { color:#818da2; background:#11151d; border:1px solid var(--border); border-radius:10px; padding:14px; font-size:13px; }
        .assistant-context { display:flex; align-items:center; gap:9px; border:1px solid rgba(139,124,255,.22); background:rgba(139,124,255,.06); padding:11px 14px; border-radius:11px; margin:10px 0 22px; color:#929db1; font-size:10px; letter-spacing:.1em; }
        .assistant-context strong { color:#e5e7f0; font-size:12px; letter-spacing:0; margin-left:auto; }
        .context-dot { width:7px; height:7px; background:#76d9a8; border-radius:50%; box-shadow:0 0 10px rgba(118,217,168,.45); }
        [data-testid="stRadio"] label { color:#9ba6b9; font-size:13px; }
        [data-testid="stRadio"] > div { gap:4px; }
        [data-testid="stRadio"] label[data-checked="true"] { color:#d8d2ff; }
        @media (max-width: 760px) {
        .block-container { padding:1.2rem 1rem 2rem; }
        .page-title { font-size:28px; }
        .source-card { padding:16px; }
        .sidebar-spacer { height:20px; }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
