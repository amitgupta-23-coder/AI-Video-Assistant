from __future__ import annotations

import os
import re
import sys
from pathlib import Path
from datetime import datetime

import streamlit as st

# Make the project root importable when launched with: streamlit run UI/app.py
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from styles import apply_styles

# Import your existing backend. No pipeline logic is duplicated here.
from main import run_pipeline
from core.rag_engien import ask_question


st.set_page_config(
    page_title="VideoAgent — From Video to Intelligence",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded",
)

apply_styles()

# ----------------------------- Session state -----------------------------
DEFAULTS = {
    "page": "Dashboard",
    "result": None,
    "source": "",
    "language": "english",
    "history": [],
    "chat_messages": [],
    "action_checks": {},
    "last_error": None,
}
for key, value in DEFAULTS.items():
    if key not in st.session_state:
        st.session_state[key] = value


def go_to(page: str) -> None:
    st.session_state.page = page


def parse_numbered_items(raw: str) -> list[str]:
    """Best-effort display parser for the numbered-list strings returned by the LLM."""
    if not raw or raw.strip().lower().startswith(("no action", "no key", "no open")):
        return []
    lines = [line.strip() for line in raw.splitlines() if line.strip()]
    items = []
    for line in lines:
        cleaned = re.sub(r"^\s*(?:\d+[\.\)]|[-*•])\s*", "", line).strip()
        if cleaned and cleaned != line.strip():
            items.append(cleaned)
    return items


def save_uploaded_file(uploaded_file) -> str:
    upload_dir = PROJECT_ROOT / "videoagent_uploads"
    upload_dir.mkdir(exist_ok=True)
    safe_name = re.sub(r"[^A-Za-z0-9._-]+", "_", uploaded_file.name)
    destination = upload_dir / f"{datetime.now():%Y%m%d_%H%M%S}_{safe_name}"
    destination.write_bytes(uploaded_file.getbuffer())
    return str(destination)


def start_analysis(source: str, language: str) -> None:
    st.session_state.last_error = None
    try:
        with st.status("Analyzing your video", expanded=True) as status:
            st.write("Running your existing audio extraction, transcription, analysis and RAG pipeline.")
            st.write("This can take a while for longer videos. The backend currently runs as one pipeline, so detailed per-stage progress is not yet exposed.")
            result = run_pipeline(source, language)
            st.session_state.result = result
            st.session_state.source = source
            st.session_state.language = language
            st.session_state.chat_messages = []
            st.session_state.action_checks = {}
            entry = {
                "title": str(result.get("title") or "Untitled analysis"),
                "source": source,
                "created_at": datetime.now().strftime("%d %b %Y · %I:%M %p"),
                "result": result,
                "language": language,
            }
            st.session_state.history.insert(0, entry)
            status.update(label="Analysis completed", state="complete", expanded=False)
        st.toast("Video analysis completed", icon="✅")
        go_to("Analysis")
    except Exception as exc:
        st.session_state.last_error = str(exc)
        st.error(f"Analysis failed: {exc}")
        st.info("Check your API keys, FFmpeg installation, source URL/file and terminal logs.")


# ----------------------------- Sidebar -----------------------------
with st.sidebar:
    st.markdown(
        """
        <div class="brand-lockup">
          <div class="brand-mark">◈</div>
          <div><div class="brand-name">VideoAgent</div>
          <div class="brand-tagline">FROM VIDEO TO INTELLIGENCE</div></div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    if st.button("＋  New analysis", use_container_width=True, type="primary"):
        st.session_state.result = None
        st.session_state.source = ""
        st.session_state.chat_messages = []
        go_to("Dashboard")
        st.rerun()

    st.markdown('<div class="side-label">WORKSPACE</div>', unsafe_allow_html=True)
    pages = ["Dashboard", "My Videos", "Analysis", "AI Assistant"]
    page_icons = {
        "Dashboard": "▦",
        "My Videos": "▤",
        "Analysis": "⌁",
        "AI Assistant": "✳",
    }
    selected = st.radio(
        "Navigation",
        pages,
        index=pages.index(st.session_state.page) if st.session_state.page in pages else 0,
        format_func=lambda p: f"{page_icons[p]}   {p}",
        label_visibility="collapsed",
    )
    st.session_state.page = selected

    st.markdown('<div class="side-label recent-label">RECENT PROJECTS</div>', unsafe_allow_html=True)
    if st.session_state.history:
        for idx, item in enumerate(st.session_state.history[:5]):
            title = item["title"]
            short_title = title if len(title) <= 27 else title[:24] + "..."
            if st.button(f"◦  {short_title}", key=f"recent_{idx}", use_container_width=True):
                st.session_state.result = item["result"]
                st.session_state.source = item["source"]
                st.session_state.language = item["language"]
                go_to("Analysis")
                st.rerun()
    else:
        st.markdown('<div class="sidebar-empty">Your analyzed videos will appear here.</div>', unsafe_allow_html=True)

    st.markdown('<div class="sidebar-spacer"></div>', unsafe_allow_html=True)
    st.markdown(
        """
        <div class="profile-card">
          <div class="avatar">VA</div>
          <div><div class="profile-name">Your workspace</div>
          <div class="profile-plan">Personal edition</div></div>
          <div class="profile-more">···</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ----------------------------- Shared page helpers -----------------------------
def page_header(eyebrow: str, title: str, subtitle: str = "") -> None:
    st.markdown(f'<div class="eyebrow">{eyebrow}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="page-title">{title}</div>', unsafe_allow_html=True)
    if subtitle:
        st.markdown(f'<div class="page-subtitle">{subtitle}</div>', unsafe_allow_html=True)


def render_metric(label: str, value: str, detail: str, icon: str) -> None:
    st.markdown(
        f"""
        <div class="metric-card">
          <div class="metric-top"><span class="metric-icon">{icon}</span><span class="metric-detail">{detail}</span></div>
          <div class="metric-value">{value}</div>
          <div class="metric-label">{label}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_text_section(title: str, content: str, empty_message: str) -> None:
    st.markdown(f'<div class="section-heading">{title}</div>', unsafe_allow_html=True)
    if content and content.strip():
        st.markdown(content)
    else:
        st.markdown(f'<div class="empty-inline">{empty_message}</div>', unsafe_allow_html=True)


# ----------------------------- Dashboard -----------------------------
if st.session_state.page == "Dashboard":
    page_header(
        "YOUR AI VIDEO WORKSPACE",
        "Turn hours of video into actionable intelligence.",
        "Your AI-powered workspace for understanding videos, extracting insights and discovering information.",
    )

    st.markdown('<div class="source-card">', unsafe_allow_html=True)
    st.markdown('<div class="source-card-title">Start a new analysis</div>', unsafe_allow_html=True)
    st.markdown('<div class="source-card-subtitle">Add a YouTube link or upload a local audio/video file.</div>', unsafe_allow_html=True)

    with st.form("new_analysis_form", clear_on_submit=False):
        url = st.text_input(
            "Video URL",
            placeholder="Paste a YouTube URL here…",
            help="Use a publicly accessible video URL supported by yt-dlp.",
        )
        uploaded = st.file_uploader(
            "Or upload a video / audio file",
            type=["mp4", "mkv", "mov", "webm", "mp3", "wav", "m4a", "mpeg", "mpga"],
            help="The file is passed to your existing audio processing pipeline.",
        )
        language = st.selectbox(
            "Transcription language",
            ["english", "hinglish"],
            index=0 if st.session_state.language == "english" else 1,
            format_func=lambda x: "English · Whisper" if x == "english" else "Hinglish · Sarvam AI",
        )
        submitted = st.form_submit_button("✦  Analyze video", type="primary", use_container_width=True)

    st.markdown("</div>", unsafe_allow_html=True)

    if submitted:
        if url.strip():
            source = url.strip()
        elif uploaded is not None:
            source = save_uploaded_file(uploaded)
        else:
            source = ""
        if not source:
            st.warning("Paste a video URL or upload a file to continue.")
        else:
            start_analysis(source, language)
            st.rerun()

    st.markdown('<div class="section-row"><div><div class="section-heading">Workspace activity</div><div class="section-subtitle">A snapshot of your work in this session.</div></div></div>', unsafe_allow_html=True)
    total = len(st.session_state.history)
    total_questions = sum(1 for message in st.session_state.chat_messages if message.get("role") == "user")
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        render_metric("Videos analyzed", str(total), "Current session", "◈")
    with c2:
        render_metric("Transcripts generated", str(total), "From completed analyses", "≋")
    with c3:
        render_metric("Questions asked", str(total_questions), "Current conversation", "⌕")
    with c4:
        render_metric("Hours analyzed", "—", "Duration not returned by backend", "◷")

    st.markdown('<div class="section-row"><div><div class="section-heading">Recent analyses</div><div class="section-subtitle">Pick up where you left off.</div></div></div>', unsafe_allow_html=True)
    if not st.session_state.history:
        st.markdown(
            """
            <div class="empty-state">
              <div class="empty-symbol">◈</div>
              <div class="empty-title">Your workspace is ready</div>
              <div class="empty-copy">Your first video analysis will appear here with its summary, transcript and extracted insights.</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        for idx, item in enumerate(st.session_state.history[:6]):
            col1, col2, col3 = st.columns([6, 2, 1])
            with col1:
                st.markdown(f"**{item['title']}**")
                st.caption(item["source"][:90] + ("…" if len(item["source"]) > 90 else ""))
            with col2:
                st.caption(item["created_at"])
                st.markdown('<span class="status-pill">● Completed</span>', unsafe_allow_html=True)
            with col3:
                if st.button("Open", key=f"open_history_{idx}"):
                    st.session_state.result = item["result"]
                    st.session_state.source = item["source"]
                    st.session_state.language = item["language"]
                    go_to("Analysis")
                    st.rerun()
            st.divider()


# ----------------------------- Analysis workspace -----------------------------
elif st.session_state.page == "Analysis":
    result = st.session_state.result
    if not result:
        page_header("ANALYSIS WORKSPACE", "No video selected", "Start a new analysis to see your video intelligence here.")
        if st.button("＋  Start an analysis", type="primary"):
            go_to("Dashboard")
            st.rerun()
    else:
        title = str(result.get("title") or "Untitled video analysis")
        page_header("VIDEO INTELLIGENCE", title, st.session_state.source)
        left, right = st.columns([5, 1])
        with left:
            st.markdown('<span class="status-pill">● Analysis completed</span>', unsafe_allow_html=True)
            st.caption(f"Transcription: {st.session_state.language.title()} · Added to this session")
        with right:
            if st.button("↻  Re-analyze", use_container_width=True):
                start_analysis(st.session_state.source, st.session_state.language)
                st.rerun()

        tabs = st.tabs(["Overview", "Transcript", "Action items", "Key decisions", "Open questions"])
        with tabs[0]:
            st.markdown('<div class="section-heading">Executive summary</div>', unsafe_allow_html=True)
            render_text_section(" ", str(result.get("summary") or ""), "No summary was returned.")
            st.markdown('<div class="section-heading">Analysis snapshot</div>', unsafe_allow_html=True)
            a, b, c = st.columns(3)
            with a:
                render_metric("Transcript", "Ready" if result.get("transcript") else "Missing", "Text extracted", "≋")
            with b:
                render_metric("Knowledge base", "Ready" if result.get("rag_chain") else "Unavailable", "RAG pipeline", "⌘")
            with c:
                render_metric("Insights", "3", "Extraction modules", "✧")
        with tabs[1]:
            transcript = str(result.get("transcript") or "")
            st.markdown('<div class="section-heading">Transcript explorer</div>', unsafe_allow_html=True)
            query = st.text_input("Search transcript", placeholder="Find a word, phrase or topic…", key="transcript_search")
            if transcript:
                if query.strip():
                    matches = [line for line in transcript.splitlines() if query.lower() in line.lower()]
                    display_text = "\n\n".join(matches) if matches else "No matching lines found. The transcript is currently stored as continuous text, so try a shorter keyword."
                else:
                    display_text = transcript
                st.text_area("Full transcript", value=display_text, height=480, label_visibility="collapsed")
                st.caption("Timestamp and speaker metadata are not currently returned by the transcription backend.")
            else:
                st.info("No transcript is available for this analysis.")
        with tabs[2]:
            st.markdown('<div class="section-heading">Action items</div>', unsafe_allow_html=True)
            tasks = parse_numbered_items(str(result.get("action_items") or ""))
            if tasks:
                st.caption("Mark tasks as complete as you work through them. Completion is kept for this session.")
                for i, task in enumerate(tasks):
                    key = f"task_{i}_{hash(title)}"
                    checked = st.checkbox(task, key=key)
            else:
                render_text_section(" ", str(result.get("action_items") or ""), "No action items were identified.")
        with tabs[3]:
            render_text_section("Key decisions", str(result.get("key_decisions") or ""), "No key decisions were identified.")
        with tabs[4]:
            render_text_section("Open questions", str(result.get("open_questions") or ""), "No open questions were identified.")


# ----------------------------- My Videos -----------------------------
elif st.session_state.page == "My Videos":
    page_header("YOUR LIBRARY", "My videos", "All analyses created during this Streamlit session.")
    if not st.session_state.history:
        st.markdown('<div class="empty-state"><div class="empty-symbol">▤</div><div class="empty-title">No videos yet</div><div class="empty-copy">Analyze your first video and it will be saved in this session library.</div></div>', unsafe_allow_html=True)
        if st.button("＋  Analyze your first video", type="primary"):
            go_to("Dashboard")
            st.rerun()
    else:
        for idx, item in enumerate(st.session_state.history):
            with st.container(border=True):
                c1, c2 = st.columns([5, 1])
                with c1:
                    st.markdown(f"**{item['title']}**")
                    st.caption(f"{item['created_at']} · {item['language'].title()}")
                    st.caption(item["source"])
                with c2:
                    if st.button("Open analysis", key=f"library_open_{idx}"):
                        st.session_state.result = item["result"]
                        st.session_state.source = item["source"]
                        st.session_state.language = item["language"]
                        go_to("Analysis")
                        st.rerun()


# ----------------------------- RAG assistant -----------------------------
elif st.session_state.page == "AI Assistant":
    page_header("ASK YOUR VIDEO", "AI research assistant", "Ask questions grounded in the transcript of your selected video.")
    result = st.session_state.result
    if not result or not result.get("rag_chain"):
        st.markdown('<div class="empty-state"><div class="empty-symbol">✳</div><div class="empty-title">Select an analyzed video first</div><div class="empty-copy">Your assistant uses the RAG knowledge base created during video analysis.</div></div>', unsafe_allow_html=True)
        if st.button("Go to dashboard", type="primary"):
            go_to("Dashboard")
            st.rerun()
    else:
        st.markdown(f'<div class="assistant-context"><span class="context-dot"></span><span>KNOWLEDGE BASE</span><strong>{result.get("title", "Selected video")}</strong></div>', unsafe_allow_html=True)
        suggestions = [
            "What are the main topics discussed?",
            "Summarize the most important decisions.",
            "What tasks need to be completed?",
            "What unresolved questions were raised?",
        ]
        st.markdown("**Try asking**")
        cols = st.columns(2)
        for i, suggestion in enumerate(suggestions):
            with cols[i % 2]:
                if st.button(suggestion, key=f"suggest_{i}", use_container_width=True):
                    st.session_state.pending_question = suggestion
                    st.rerun()

        for message in st.session_state.chat_messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

        prompt = st.chat_input("Ask anything about this video…")
        pending = st.session_state.pop("pending_question", None)
        question = pending or prompt
        if question:
            st.session_state.chat_messages.append({"role": "user", "content": question})
            with st.chat_message("user"):
                st.markdown(question)
            with st.chat_message("assistant"):
                with st.spinner("Searching the transcript and generating an answer…"):
                    try:
                        answer = ask_question(result["rag_chain"], question)
                    except Exception as exc:
                        answer = f"I couldn't complete that request: {exc}"
                    st.markdown(answer)
            st.session_state.chat_messages.append({"role": "assistant", "content": answer})
            st.rerun()

        if st.session_state.chat_messages:
            if st.button("Clear conversation"):
                st.session_state.chat_messages = []
                st.rerun()
        st.caption("Answers are generated by your existing RAG chain. Retrieved source chunks and timestamps are not currently exposed by its return value.")


# ----------------------------- Footer / error context -----------------------------
if st.session_state.last_error:
    st.error(st.session_state.last_error)
