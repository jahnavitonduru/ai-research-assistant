"""GenAI Workspace — Enterprise AI Research & Knowledge Platform powered by OpenRouter."""

from __future__ import annotations

import html

import streamlit as st

from config import APP_DESCRIPTION, APP_NAME, APP_VERSION
from pages.analytics import show_analytics
from pages.chat import show_chat
from pages.dashboard import show_dashboard
from pages.documents import show_documents
from pages.embeddings_view import show_embeddings
from pages.flashcards import show_flashcards
from pages.interview import show_interview
from pages.notes import show_notes
from pages.quiz import show_quiz
from pages.semantic_search import show_semantic_search
from pages.settings import show_settings
from pages.summary import show_summary
from pages.vector_database import show_vector_database
from services.rag_service import get_dashboard_stats
from utils.openrouter_llm import get_effective_api_key
from utils.storage import get_store
from utils.ui import inject_custom_css

# ===========================
# Streamlit Page Config
# ===========================

st.set_page_config(
    page_title=f"{APP_NAME} — OpenRouter RAG",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)

inject_custom_css()

# ===========================
# Sidebar Brand & Navigation
# ===========================

st.sidebar.markdown(f"## 🧠 {APP_NAME}")
st.sidebar.caption(f"v{APP_VERSION} · OpenRouter Enterprise RAG")

SECTIONS = {
    "Core Workspace": {
        "📊 Dashboard": show_dashboard,
        "📂 Documents": show_documents,
        "💬 AI Chat": show_chat,
    },
    "AI Research & Study": {
        "📄 Summary": show_summary,
        "📝 Study Notes": show_notes,
        "🎯 Interactive Quiz": show_quiz,
        "🃏 Flashcards": show_flashcards,
        "💼 Interview Prep": show_interview,
    },
    "Retrieval & Observability": {
        "🔍 Hybrid Search": show_semantic_search,
        "🧬 Embeddings": show_embeddings,
        "🗄 Vector Database": show_vector_database,
        "📈 Analytics": show_analytics,
        "⚙ Settings": show_settings,
    },
}

flat_pages = {}
for section_pages in SECTIONS.values():
    flat_pages.update(section_pages)

if "nav_page" not in st.session_state:
    st.session_state["nav_page"] = "📊 Dashboard"

selected_page = st.sidebar.radio(
    "Workspace Navigation",
    options=list(flat_pages.keys()),
    index=list(flat_pages.keys()).index(st.session_state["nav_page"])
    if st.session_state["nav_page"] in flat_pages
    else 0,
    key="sidebar_nav_radio",
)
st.session_state["nav_page"] = selected_page

# Live Compact Status Card
cfg = get_store().get_settings()
stats = get_dashboard_stats()
api_ok = bool(get_effective_api_key())
status_badge = (
    '<span class="gw-pill gw-pill-ok">API Key Ready</span>'
    if api_ok
    else '<span class="gw-pill gw-pill-warn">Key Missing</span>'
)

st.sidebar.markdown(
    f"""
    <div class="gw-sidebar-card">
        <div style="font-weight:600;margin-bottom:0.35rem;">System Status</div>
        {status_badge}
        <div style="margin-top:0.35rem;opacity:0.85;">
            <b>Model:</b> {html.escape(str(cfg['model']))}<br/>
            <b>Documents:</b> {stats['documents']} indexed<br/>
            <b>Chunks:</b> {stats['chunks']} vectors<br/>
            <b>Embeddings:</b> {html.escape(str(stats['embedding_status']['active_backend']))}
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)
st.sidebar.caption(APP_DESCRIPTION)

# ===========================
# Render Selected Page
# ===========================

flat_pages[selected_page]()
