<<<<<<< HEAD

import html
import math
import os
=======
import html
import math
import os
import sqlite3
>>>>>>> ccf0788 (Initial commit: Agentic RAG Research Assistant (black & rose theme))
import time
from typing import Literal, TypedDict

import streamlit as st
from dotenv import load_dotenv
<<<<<<< HEAD
from langchain_google_genai import (
    ChatGoogleGenerativeAI,
    GoogleGenerativeAIEmbeddings,
)
=======
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
>>>>>>> ccf0788 (Initial commit: Agentic RAG Research Assistant (black & rose theme))
from langgraph.graph import END, START, StateGraph
from pydantic import BaseModel, Field

load_dotenv(override=True)

<<<<<<< HEAD

# ============================================================
# 1. PAGE CONFIGURATION
# ============================================================

=======
# ---------------------------------------------------------------------------
# Page Config & Premium Black / Gray / Blue Theme
# ---------------------------------------------------------------------------
>>>>>>> ccf0788 (Initial commit: Agentic RAG Research Assistant (black & rose theme))
st.set_page_config(
    page_title="Agentic RAG Research Assistant",
    page_icon="◆",
    layout="wide",
    initial_sidebar_state="expanded",
)

<<<<<<< HEAD

# ============================================================
# 2. BLACK, PINK AND VIOLET THEME
# ============================================================

st.markdown(
    """
    <style>
    :root {
        --pink: #F472B6;
        --violet: #A78BFA;
        --background: #0B0910;
        --card: #17121F;
        --border: #382744;
        --text: #F8F4FC;
        --muted: #B8A9C8;
    }

    .stApp {
        background:
            radial-gradient(ellipse at 10% 0%, #4A174044, transparent 38%),
            radial-gradient(ellipse at 90% 10%, #542B8B33, transparent 35%),
            linear-gradient(135deg, #0B0910, #100B18 55%, #0B0910);
        color: var(--text);
    }

    #MainMenu, footer {
        visibility: hidden;
    }

    header[data-testid="stHeader"] {
        background: transparent;
    }

    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #110D19, #0B0910);
        border-right: 1px solid var(--border);
    }

    section[data-testid="stSidebar"] .stMarkdown h2,
    section[data-testid="stSidebar"] .stMarkdown h3 {
        color: #FBCFE8;
    }

    .hero-card {
        background: linear-gradient(120deg, #211222, #171222 55%, #241535);
        border: 1px solid #713B6955;
        border-radius: 22px;
        padding: 30px;
        margin-bottom: 22px;
        box-shadow: 0 12px 45px #00000055;
    }

    .hero-eyebrow {
        color: var(--pink);
        font-size: 12px;
        font-weight: 800;
        letter-spacing: 3px;
        text-transform: uppercase;
    }

    .hero-title {
        background: linear-gradient(90deg, #FFFFFF, #F9A8D4, #C4B5FD);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 36px;
        font-weight: 850;
        line-height: 1.3;
    }

    .hero-sub {
        color: var(--muted);
        font-size: 15px;
        line-height: 1.7;
    }

    .pill-row {
        display: flex;
        flex-wrap: wrap;
        gap: 9px;
        margin-top: 15px;
    }

    .status-pill {
        background: #25182F;
        color: #FBCFE8;
        border: 1px solid #75436D;
        border-radius: 30px;
        padding: 6px 12px;
        font-size: 12px;
    }

    .dot-pink {
        display: inline-block;
        width: 7px;
        height: 7px;
        border-radius: 50%;
        background: var(--pink);
        margin-right: 5px;
    }

    .glass-card {
        background: linear-gradient(145deg, #1B1524, #15111D);
        border: 1px solid var(--border);
        border-radius: 18px;
        padding: 22px;
        margin-bottom: 17px;
    }

    .glass-card-accent {
        background: linear-gradient(135deg, #28162D, #21172F);
        border: 1px solid #A855F755;
        border-left: 4px solid var(--pink);
        border-radius: 18px;
        padding: 22px;
        margin-bottom: 17px;
    }

    .card-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        gap: 10px;
        margin-bottom: 14px;
        padding-bottom: 10px;
        border-bottom: 1px solid #382744;
    }

    .card-title {
        color: #FBCFE8;
        font-size: 18px;
        font-weight: 750;
    }

    .answer-body {
        color: #EDE5F5;
        font-size: 14px;
        line-height: 1.8;
        white-space: pre-wrap;
    }

    .tag-pink {
        background: #3B1C35;
        color: #F9A8D4;
        border: 1px solid #A85577;
        padding: 4px 10px;
        border-radius: 20px;
        font-size: 11px;
    }

    .tag-violet {
        background: #29204D;
        color: #C4B5FD;
        border: 1px solid #8B5CF6;
        padding: 4px 10px;
        border-radius: 20px;
        font-size: 11px;
    }

    .citation-chip {
        display: inline-block;
        background: #321D37;
        color: #F9A8D4;
        border: 1px solid #A855F7;
        border-radius: 7px;
        padding: 5px 9px;
        margin: 4px;
        font-size: 11px;
        overflow-wrap: anywhere;
    }

    .metric-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(110px, 1fr));
        gap: 12px;
        margin-top: 17px;
    }

    .metric-tile {
        background: #17121F;
        border: 1px solid #493052;
        border-radius: 13px;
        padding: 14px;
    }

    .metric-label {
        color: var(--muted);
        font-size: 11px;
        text-transform: uppercase;
    }

    .metric-value {
        color: var(--pink);
        font-size: 22px;
        font-weight: 800;
    }

    .metric-value-violet {
        color: var(--violet);
        font-size: 22px;
        font-weight: 800;
    }

    .trace-item {
        background: #1B1524;
        border: 1px solid #392743;
        border-radius: 12px;
        padding: 13px;
        margin-bottom: 10px;
        color: #EDE5F5;
        font-size: 13px;
        line-height: 1.6;
    }

    .trace-badge {
        display: inline-block;
        border-radius: 20px;
        padding: 4px 9px;
        margin-right: 8px;
        font-size: 10px;
        font-weight: 800;
    }

    .b-plan {
        background: #39214B;
        color: #D8B4FE;
    }

    .b-retrieve {
        background: #3B1C35;
        color: #F9A8D4;
    }

    .b-grade-pass {
        background: #173B31;
        color: #86EFAC;
    }

    .b-grade-weak {
        background: #42251C;
        color: #FDBA74;
    }

    .b-rewrite {
        background: #29204D;
        color: #C4B5FD;
    }

    .b-synth {
        background: #4A1D38;
        color: #FBCFE8;
    }

    .stTextArea textarea,
    .stTextInput input {
        background: #17121F !important;
        color: white !important;
        border: 1px solid #594064 !important;
        border-radius: 12px !important;
    }

    .stTextArea textarea:focus,
    .stTextInput input:focus {
        border-color: var(--pink) !important;
        box-shadow: 0 0 0 2px #F472B633 !important;
    }

    .stButton > button[kind="primary"] {
        background: linear-gradient(100deg, #DB2777, #9333EA) !important;
        color: white !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 10px 20px !important;
        font-weight: 750 !important;
    }

    .stButton > button[kind="primary"]:hover {
        background: linear-gradient(100deg, #EC4899, #A78BFA) !important;
        box-shadow: 0 5px 22px #C026D355 !important;
    }

    .stButton > button[kind="secondary"] {
        background: #21172A !important;
        color: #F9A8D4 !important;
        border: 1px solid #75436D !important;
        border-radius: 12px !important;
    }

    div[data-testid="stExpander"] {
        background: #17121F;
        border: 1px solid var(--border);
        border-radius: 13px;
    }

    .stTabs [aria-selected="true"] {
        color: var(--pink) !important;
        border-bottom-color: var(--pink) !important;
    }

    hr {
        border-color: #382744;
=======
st.markdown(
    """
    <style>
    /* Global canvas: deep obsidian black with subtle sapphire ambient glow */
    .stApp {
        background:
            radial-gradient(ellipse 80% 45% at 50% -10%, rgba(59, 130, 246, 0.14), transparent 60%),
            linear-gradient(180deg, #0A0D12 0%, #0C1017 100%);
        color: #F1F5F9;
    }

    /* Hide default Streamlit chrome clutter */
    #MainMenu, footer { visibility: hidden; }
    header[data-testid="stHeader"] {
        background: rgba(10, 13, 18, 0.72);
        backdrop-filter: blur(10px);
        border-bottom: 1px solid #1C2433;
    }

    /* Sidebar: sleek matte charcoal */
    section[data-testid="stSidebar"] {
        background: #0E131B;
        border-right: 1px solid #1E2738;
    }
    section[data-testid="stSidebar"] .stMarkdown h2,
    section[data-testid="stSidebar"] .stMarkdown h3 {
        color: #E2E8F0;
        font-size: 0.92rem;
        letter-spacing: 0.04em;
        text-transform: uppercase;
        margin-top: 0.9rem;
    }

    /* Hero banner */
    .hero-card {
        background: linear-gradient(135deg, #121824 0%, #0F141E 60%, #111B2E 100%);
        border: 1px solid #243249;
        border-radius: 16px;
        padding: 1.65rem 2rem;
        margin-bottom: 1.25rem;
        box-shadow: 0 12px 36px rgba(0, 0, 0, 0.45), inset 0 1px 0 rgba(148, 163, 184, 0.08);
    }
    .hero-eyebrow {
        display: inline-block;
        font-size: 0.72rem;
        font-weight: 600;
        letter-spacing: 0.12em;
        text-transform: uppercase;
        color: #60A5FA;
        background: rgba(59, 130, 246, 0.12);
        border: 1px solid rgba(59, 130, 246, 0.30);
        border-radius: 999px;
        padding: 0.22rem 0.75rem;
        margin-bottom: 0.7rem;
    }
    .hero-title {
        font-size: 2.05rem;
        font-weight: 700;
        letter-spacing: -0.02em;
        margin: 0;
        background: linear-gradient(90deg, #F8FAFC 0%, #CBD5E1 65%, #60A5FA 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .hero-sub {
        color: #94A3B8;
        font-size: 0.98rem;
        margin: 0.45rem 0 1rem 0;
        max-width: 780px;
        line-height: 1.5;
    }
    .pill-row { display: flex; flex-wrap: wrap; gap: 0.5rem; }
    .status-pill {
        display: inline-flex;
        align-items: center;
        gap: 0.4rem;
        font-size: 0.78rem;
        color: #CBD5E1;
        background: #161D2B;
        border: 1px solid #263349;
        border-radius: 999px;
        padding: 0.28rem 0.78rem;
    }
    .dot-blue { width: 7px; height: 7px; border-radius: 50%; background: #3B82F6; box-shadow: 0 0 8px #3B82F6; }
    .dot-gray { width: 7px; height: 7px; border-radius: 50%; background: #64748B; }

    /* Elevated answer / content cards */
    .glass-card {
        background: #121823;
        border: 1px solid #232F44;
        border-radius: 14px;
        padding: 1.35rem 1.5rem;
        margin-bottom: 1rem;
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.32);
    }
    .glass-card-accent {
        background: linear-gradient(180deg, #131B2A 0%, #111722 100%);
        border: 1px solid rgba(59, 130, 246, 0.42);
        border-radius: 14px;
        padding: 1.35rem 1.5rem;
        margin-bottom: 1rem;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.38), 0 0 0 1px rgba(59, 130, 246, 0.08);
    }
    .card-header {
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin-bottom: 0.75rem;
        padding-bottom: 0.6rem;
        border-bottom: 1px solid #1E293B;
    }
    .card-title {
        font-size: 1rem;
        font-weight: 600;
        color: #F1F5F9;
        margin: 0;
    }
    .tag-blue {
        font-size: 0.72rem;
        font-weight: 600;
        color: #93C5FD;
        background: rgba(59, 130, 246, 0.16);
        border: 1px solid rgba(59, 130, 246, 0.35);
        border-radius: 999px;
        padding: 0.18rem 0.65rem;
    }
    .tag-gray {
        font-size: 0.72rem;
        font-weight: 600;
        color: #94A3B8;
        background: #1B2332;
        border: 1px solid #2A3548;
        border-radius: 999px;
        padding: 0.18rem 0.65rem;
    }
    .answer-body {
        color: #E2E8F0;
        font-size: 0.95rem;
        line-height: 1.68;
        white-space: pre-wrap;
    }
    .citation-chip {
        display: inline-block;
        font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
        font-size: 0.74rem;
        color: #93C5FD;
        background: rgba(37, 99, 235, 0.12);
        border: 1px solid rgba(59, 130, 246, 0.28);
        border-radius: 8px;
        padding: 0.2rem 0.55rem;
        margin: 0.25rem 0.35rem 0 0;
    }

    /* Metric tiles */
    .metric-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(115px, 1fr));
        gap: 0.6rem;
        margin-top: 0.9rem;
    }
    .metric-tile {
        background: #0D121A;
        border: 1px solid #1E293B;
        border-radius: 10px;
        padding: 0.65rem 0.8rem;
    }
    .metric-label {
        font-size: 0.68rem;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        color: #64748B;
        margin-bottom: 0.2rem;
    }
    .metric-value {
        font-size: 1.02rem;
        font-weight: 600;
        color: #F1F5F9;
        font-variant-numeric: tabular-nums;
    }
    .metric-value-blue {
        font-size: 1.02rem;
        font-weight: 600;
        color: #60A5FA;
        font-variant-numeric: tabular-nums;
    }

    /* Trace timeline */
    .trace-item {
        display: flex;
        align-items: flex-start;
        gap: 0.75rem;
        padding: 0.65rem 0.85rem;
        margin-bottom: 0.45rem;
        background: #0E141E;
        border: 1px solid #1E293B;
        border-radius: 10px;
        font-size: 0.84rem;
        color: #CBD5E1;
        line-height: 1.5;
    }
    .trace-badge {
        flex-shrink: 0;
        font-size: 0.68rem;
        font-weight: 700;
        letter-spacing: 0.06em;
        border-radius: 6px;
        padding: 0.18rem 0.5rem;
        min-width: 82px;
        text-align: center;
    }
    .b-plan { background: rgba(59, 130, 246, 0.2); color: #93C5FD; border: 1px solid rgba(59, 130, 246, 0.4); }
    .b-retrieve { background: #1E293B; color: #CBD5E1; border: 1px solid #334155; }
    .b-grade-pass { background: rgba(37, 99, 235, 0.16); color: #BFDBFE; border: 1px solid rgba(96, 165, 250, 0.4); }
    .b-grade-weak { background: rgba(148, 163, 184, 0.14); color: #FDE68A; border: 1px solid rgba(251, 191, 36, 0.35); }
    .b-rewrite { background: rgba(99, 102, 241, 0.18); color: #C7D2FE; border: 1px solid rgba(129, 140, 248, 0.4); }
    .b-synth { background: linear-gradient(90deg, #2563EB, #3B82F6); color: #FFFFFF; border: none; }

    /* Inputs & buttons */
    .stTextArea textarea, .stTextInput input {
        background: #101622 !important;
        color: #F1F5F9 !important;
        border: 1px solid #263349 !important;
        border-radius: 12px !important;
    }
    .stTextArea textarea:focus, .stTextInput input:focus {
        border-color: #3B82F6 !important;
        box-shadow: 0 0 0 2px rgba(59, 130, 246, 0.22) !important;
    }
    .stButton > button[kind="primary"] {
        background: linear-gradient(90deg, #2563EB 0%, #3B82F6 100%) !important;
        color: #FFFFFF !important;
        border: 1px solid #60A5FA !important;
        border-radius: 10px !important;
        font-weight: 600 !important;
        padding: 0.55rem 1.4rem !important;
        box-shadow: 0 6px 20px rgba(37, 99, 235, 0.32) !important;
        transition: all 0.18s ease !important;
    }
    .stButton > button[kind="primary"]:hover {
        background: linear-gradient(90deg, #1D4ED8 0%, #2563EB 100%) !important;
        box-shadow: 0 8px 26px rgba(59, 130, 246, 0.48) !important;
        transform: translateY(-1px);
    }
    .stButton > button[kind="secondary"] {
        background: #141B27 !important;
        color: #CBD5E1 !important;
        border: 1px solid #253147 !important;
        border-radius: 10px !important;
        font-size: 0.82rem !important;
        text-align: left !important;
    }
    .stButton > button[kind="secondary"]:hover {
        border-color: #3B82F6 !important;
        color: #F8FAFC !important;
        background: #182235 !important;
    }

    /* Expanders & tabs */
    div[data-testid="stExpander"] {
        background: #0F1520 !important;
        border: 1px solid #1F2A3D !important;
        border-radius: 12px !important;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 0.5rem;
        border-bottom: 1px solid #1E293B;
    }
    .stTabs [data-baseweb="tab"] {
        color: #94A3B8;
        font-weight: 500;
    }
    .stTabs [aria-selected="true"] {
        color: #60A5FA !important;
        border-bottom-color: #3B82F6 !important;
>>>>>>> ccf0788 (Initial commit: Agentic RAG Research Assistant (black & rose theme))
    }
    </style>
    """,
    unsafe_allow_html=True,
)


<<<<<<< HEAD
# ============================================================
# 3. API KEYS AND CONSTANTS
# ============================================================

def get_secret(name: str) -> str | None:
=======
# ---------------------------------------------------------------------------
# Secrets & Constants
# ---------------------------------------------------------------------------
def get_secret(name: str) -> str | None:
    """Read from Streamlit Cloud secrets first, then local .env / environment."""
>>>>>>> ccf0788 (Initial commit: Agentic RAG Research Assistant (black & rose theme))
    try:
        if name in st.secrets:
            return str(st.secrets[name]).strip() or None
    except Exception:
        pass
<<<<<<< HEAD

    value = os.getenv(name)
    return value.strip() if value else None
=======
    val = os.getenv(name)
    return val.strip() if val else None
>>>>>>> ccf0788 (Initial commit: Agentic RAG Research Assistant (black & rose theme))


GOOGLE_API_KEY = get_secret("GOOGLE_API_KEY")
TAVILY_API_KEY = get_secret("TAVILY_API_KEY")

<<<<<<< HEAD
DOCS_DIR = "data/docs"

PRICE_PER_1K_TOKENS = 0.0005

=======
DB_PATH = "data/company.db"
DOCS_DIR = "data/docs"
PRICE_PER_1K_TOKENS = 0.0005  # Estimated blended Flash rate
>>>>>>> ccf0788 (Initial commit: Agentic RAG Research Assistant (black & rose theme))
MODEL_CANDIDATES = [
    "gemini-3.5-flash-lite",
    "gemini-3.1-flash-lite",
    "gemini-3.6-flash",
    "gemini-3.5-flash",
]

SAMPLE_QUESTIONS = [
<<<<<<< HEAD
    "What are the main features of the product roadmap?",
    "What caused the Q3 2025 Europe sales shortfall?",
    "What is the return window and warranty policy?",
    "What are the latest developments in LFP battery technology?",
    "Compare the internal product roadmap with current external battery trends.",
]


# ============================================================
# 4. PYDANTIC SCHEMAS
# ============================================================

class SubTask(BaseModel):
    sub_question: str = Field(
        description="A short and focused research question."
    )

    source: Literal["documents", "web"] = Field(
        description="Choose documents for internal company information and web for external information."
=======
    "Which region missed its Q3 2025 target, by how much, and why?",
    "What chemistry does NovaCell LFP-100 use, what is its price in our DB, and what are 2026 trends?",
    "What is NovaGrid's return window and warranty for NovaCell Solid-X?",
    "What is North America's total revenue across all 2025 quarters?",
    "What is NovaGrid's 2027 revenue forecast?",
]

DB_SCHEMA = """
Tables in data/company.db:
- quarterly_sales(quarter TEXT [format: '2025-Q1', '2025-Q2', '2025-Q3'], region TEXT, revenue_m REAL, target_m REAL, units_sold INTEGER)
- product_specs(product_name TEXT, category TEXT, unit_price_usd INTEGER, warranty_years INTEGER)
"""


# ---------------------------------------------------------------------------
# Pydantic Schemas & LangGraph State
# ---------------------------------------------------------------------------
class SQLQuery(BaseModel):
    sql: str = Field(description="A single read-only SQLite SELECT query.")


class SubTask(BaseModel):
    sub_question: str = Field(description="A short, focused sub-question.")
    source: Literal["database", "documents", "web"] = Field(
        description="'database' for exact sales/product numbers, 'documents' for internal memos/policies, 'web' for external/2026 trends."
>>>>>>> ccf0788 (Initial commit: Agentic RAG Research Assistant (black & rose theme))
    )


class PlanSchema(BaseModel):
<<<<<<< HEAD
    tasks: list[SubTask] = Field(
        description="One to three research tasks."
    )


class GradeSchema(BaseModel):
    sufficient: bool = Field(
        description="Whether the retrieved evidence answers the question."
    )

    reason: str = Field(
        description="Short explanation of the evidence quality."
    )


class RewriteSchema(BaseModel):
    better_query: str = Field(
        description="A clearer and more specific search query."
    )


class FinalAnswerSchema(BaseModel):
    answer: str = Field(
        description="A complete answer with inline source citations."
    )

    citations: list[str] = Field(
        description="List of source names used in the answer."
    )


# ============================================================
# 5. LANGGRAPH STATE
# ============================================================
=======
    tasks: list[SubTask] = Field(description="1 to 3 sub-questions, each routed to the best source.")


class GradeSchema(BaseModel):
    sufficient: bool = Field(description="True if the evidence clearly answers the sub-question.")
    reason: str = Field(description="Short one-line reason.")


class RewriteSchema(BaseModel):
    better_query: str = Field(description="Improved, more specific search query.")


class FinalAnswerSchema(BaseModel):
    answer: str = Field(description="Clear combined answer with inline [Source: ...] citations.")
    citations: list[str] = Field(description="List of all source tags used.")

>>>>>>> ccf0788 (Initial commit: Agentic RAG Research Assistant (black & rose theme))

class AgentState(TypedDict):
    question: str
    tasks: list[dict]
    idx: int
    query: str
    last_evidence: str
    evidence: list[str]
    retries: int
    total_retries: int
    steps: int
    tokens: int
    cost_usd: float
    max_steps: int
    max_tokens: int
    max_cost_usd: float
    trace: list[str]
    final_answer: str
    citations: list[str]
    stopped_reason: str


<<<<<<< HEAD
# ============================================================
# 6. HELPER FUNCTIONS
# ============================================================

def extract_text(content) -> str:
    if isinstance(content, str):
        return content

    if isinstance(content, list):
        parts = []

=======
# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def extract_text(content) -> str:
    """Handle Gemini 3.x returning either plain text or a list of content blocks."""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
>>>>>>> ccf0788 (Initial commit: Agentic RAG Research Assistant (black & rose theme))
        for item in content:
            if isinstance(item, dict) and "text" in item:
                parts.append(str(item["text"]))
            else:
                parts.append(str(item))
<<<<<<< HEAD

        return "\n".join(parts)

=======
        return "\n".join(parts)
>>>>>>> ccf0788 (Initial commit: Agentic RAG Research Assistant (black & rose theme))
    return str(content)


def cosine_sim(a: list[float], b: list[float]) -> float:
<<<<<<< HEAD
    denominator = (
        math.sqrt(sum(x * x for x in a))
        * math.sqrt(sum(y * y for y in b))
    )

    if denominator == 0:
        return 0.0

    return sum(x * y for x, y in zip(a, b)) / denominator


# ============================================================
# 7. INTERNAL DOCUMENT LOADING
# ============================================================

def load_documents() -> list[dict]:
    """
    Load internal documents from data/docs.

    If the folder contains no supported documents,
    create three demonstration documents.
    """

    os.makedirs(DOCS_DIR, exist_ok=True)

    existing_files = []

    for filename in os.listdir(DOCS_DIR):
        if filename.lower().endswith((".txt", ".md")):
            existing_files.append(filename)

    if not existing_files:

        demo_documents = {
            "q3_europe_memo.txt": (
                "NovaGrid Q3 2025 Europe Memo: Europe fell short "
                "of its $10.0M Q3 target due to a three-week shipping "
                "delay at the Port of Rotterdam and a temporary shortage "
                "of lithium-iron-phosphate cells from Supplier Alpha. "
                "Forty-five NovaCell Solid-X orders were pushed into Q4 2025."
            ),

            "product_roadmap.txt": (
                "NovaGrid Product Roadmap: Our flagship home battery "
                "NovaCell LFP-100 uses cobalt-free LFP chemistry "
                "(lithium iron phosphate) for longer cycle life and safety. "
                "Our grid-scale NovaCell Solid-X is transitioning toward "
                "next-generation solid-state cells in 2026."
            ),

            "warranty_refund_policy.txt": (
                "NovaGrid Customer Policy: Unopened hardware may be "
                "returned within 30 days for a full refund minus shipping. "
                "Warranty coverage is 10 years for NovaCell LFP-100, "
                "15 years for NovaCell Solid-X, and 8 years for "
                "GridLink Inverter."
            ),
        }

        for filename, content in demo_documents.items():
            path = os.path.join(DOCS_DIR, filename)

            with open(path, "w", encoding="utf-8") as file:
                file.write(content)

    documents = []

    for filename in sorted(os.listdir(DOCS_DIR)):

        if not filename.lower().endswith((".txt", ".md")):
            continue

        path = os.path.join(DOCS_DIR, filename)

        try:
            with open(path, "r", encoding="utf-8") as file:
                content = file.read().strip()

            if content:
                documents.append({
                    "source": filename,
                    "text": content,
                })

        except Exception as error:
            st.warning(f"Could not read {filename}: {error}")

    if not documents:
        raise ValueError(
            "No readable .txt or .md documents found in data/docs."
        )

    return documents


# ============================================================
# 8. GEMINI INITIALIZATION
# ============================================================

@st.cache_resource(show_spinner=False)
def init_resources(api_key: str):

    os.environ["GOOGLE_API_KEY"] = api_key

    docs = load_documents()

    llms = {
        name: ChatGoogleGenerativeAI(
            model=name,
            api_key=api_key,
            timeout=30,
            max_retries=2,
        )
        for name in MODEL_CANDIDATES
    }

    embeddings = GoogleGenerativeAIEmbeddings(
        model="gemini-embedding-001",
        google_api_key=api_key,
    )

    doc_vectors = embeddings.embed_documents(
        [document["text"] for document in docs]
    )

    return docs, doc_vectors, embeddings, llms


# ============================================================
# 9. GEMINI FALLBACK
# ============================================================

def call_with_fallback(llms: dict, function):

    last_error = None

    for name in MODEL_CANDIDATES:

        try:
            result = function(llms[name])
            return result, name

        except Exception as error:
            last_error = error

    raise RuntimeError(
        f"All Gemini model attempts failed. Last error: {last_error}"
    )


def call_structured(llms: dict, schema, prompt: str):

    def run(model):
        return model.with_structured_output(
            schema,
            include_raw=True,
        ).invoke(prompt)

    output, used_model = call_with_fallback(llms, run)

    raw = output.get("raw")

    tokens = 0

    if raw and raw.usage_metadata:
        tokens = raw.usage_metadata.get("total_tokens", 0)

    parsed = output.get("parsed")

    if parsed is None:
        raise ValueError(
            "Gemini did not return a valid structured response."
        )

    return parsed, tokens, used_model


# ============================================================
# 10. INTERNAL DOCUMENT SEARCH
# ============================================================

def build_tools(docs, doc_vectors, embeddings):

    def search_documents(query: str, k: int = 3) -> str:

        query_vector = embeddings.embed_query(query)

        scored_documents = []

        for document, vector in zip(docs, doc_vectors):

            similarity = cosine_sim(query_vector, vector)

            scored_documents.append(
                (similarity, document)
            )

        scored_documents.sort(
            key=lambda item: item[0],
            reverse=True,
        )

        results = []

        for similarity, document in scored_documents[:k]:

            results.append(
                f"[Source: doc/{document['source']}]\n"
                f"Similarity: {similarity:.4f}\n"
                f"{document['text']}"
            )

        return "\n\n".join(results)

    def search_web(query: str) -> str:

        if not TAVILY_API_KEY:
            return (
                "[Source: web/unavailable]\n"
                "Tavily API key is missing. External web search "
                "could not be performed. Do not present internal "
                "documents as external evidence."
            )

        try:
            from tavily import TavilyClient

            client = TavilyClient(
                api_key=TAVILY_API_KEY
            )

            result = client.search(
                query=query,
                max_results=3,
            )

            results = result.get("results", [])

            if not results:
                return (
                    "[Source: web/no_results]\n"
                    "No relevant external search results were returned."
                )

            output = []

            for item in results:

                output.append(
                    f"[Source: web/{item.get('url', 'unknown')}]\n"
                    f"Title: {item.get('title', '')}\n"
                    f"Content: {item.get('content', '')}"
                )

            return "\n\n".join(output)

        except Exception as error:

            return (
                f"[Source: web/search_error]\n"
                f"Tavily search failed: {type(error).__name__}: {error}"
            )

    return search_documents, search_web


# ============================================================
# 11. SIMPLE RAG BASELINE
# ============================================================

def run_simple_rag(question, search_documents, llms):

    start_time = time.time()

    context = search_documents(
        question,
        k=3,
    )

    prompt = f"""
    You are a research assistant.

    Answer the user's question using ONLY the
    retrieved internal document context.

    Include source citations in your answer.

    If the information is missing, clearly state that.

    CONTEXT:
    {context}

    QUESTION:
    {question}
    """

    response, used_model = call_with_fallback(
        llms,
        lambda model: model.invoke(prompt),
    )

    tokens = (
        response.usage_metadata or {}
    ).get("total_tokens", 0)

    return {
        "answer": extract_text(response.content),
        "tokens": tokens,
        "cost_usd": (
            tokens / 1000
        ) * PRICE_PER_1K_TOKENS,
        "latency_s": round(
            time.time() - start_time,
            2,
        ),
        "steps": 1,
        "retries": 0,
        "model": used_model,
        "sources": [
            line for line in context.splitlines()
            if line.startswith("[Source:")
        ],
    }


# ============================================================
# 12. AGENTIC RAG LANGGRAPH WORKFLOW
# ============================================================

def build_agent_graph(
    search_documents,
    search_web,
    llms,
):

    # --------------------------------------------------------
    # Planning node
    # --------------------------------------------------------

    def plan_node(state: AgentState):

        parsed, tokens, _ = call_structured(
            llms,
            PlanSchema,
            f"""
            Break this research question into 1 to 3
            focused sub-questions.

            Route each task to:
            documents = internal company documents.
            web = external internet information.

            Do not create database tasks.

            Question:
            {state['question']}
            """,
        )

        if not parsed.tasks:
            raise ValueError("The planner returned no tasks.")

        tasks = [
            task.model_dump()
            for task in parsed.tasks
        ]

        summary = " | ".join(
            f"[{task['source']}] {task['sub_question']}"
            for task in tasks
        )

=======
    denom = math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b))
    if denom == 0:
        return 0.0
    return sum(x * y for x, y in zip(a, b)) / denom


def ensure_sample_data() -> list[dict]:
    """Create demo SQLite DB & internal docs automatically (cloud-ready)."""
    os.makedirs(DOCS_DIR, exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("DROP TABLE IF EXISTS quarterly_sales")
    cur.execute("DROP TABLE IF EXISTS product_specs")
    cur.execute(
        "CREATE TABLE quarterly_sales (quarter TEXT, region TEXT, revenue_m REAL, target_m REAL, units_sold INTEGER)"
    )
    cur.execute(
        "CREATE TABLE product_specs (product_name TEXT, category TEXT, unit_price_usd INTEGER, warranty_years INTEGER)"
    )
    cur.executemany(
        "INSERT INTO quarterly_sales VALUES (?, ?, ?, ?, ?)",
        [
            ("2025-Q1", "North America", 12.5, 12.0, 250),
            ("2025-Q1", "Europe", 8.2, 8.5, 160),
            ("2025-Q2", "North America", 14.0, 13.0, 280),
            ("2025-Q2", "Europe", 9.1, 9.0, 180),
            ("2025-Q3", "North America", 15.2, 14.5, 305),
            ("2025-Q3", "Europe", 6.4, 10.0, 125),
            ("2025-Q3", "APAC", 5.8, 5.5, 115),
        ],
    )
    cur.executemany(
        "INSERT INTO product_specs VALUES (?, ?, ?, ?)",
        [
            ("NovaCell LFP-100", "Home Battery", 4800, 10),
            ("NovaCell Solid-X", "Grid Battery", 42000, 15),
            ("GridLink Inverter", "Power Inverter", 2200, 8),
        ],
    )
    conn.commit()
    conn.close()

    docs_data = {
        "q3_europe_memo.txt": (
            "NovaGrid Q3 2025 Europe Memo: Europe fell short of its $10.0M Q3 target "
            "due to a 3-week shipping delay at the Port of Rotterdam and a temporary "
            "shortage of lithium-iron-phosphate (LFP) cells from Supplier Alpha. "
            "Forty-five NovaCell Solid-X orders were pushed into Q4 2025."
        ),
        "product_roadmap.txt": (
            "NovaGrid Product Roadmap: Our flagship home battery NovaCell LFP-100 uses "
            "cobalt-free LFP (lithium iron phosphate) chemistry for longer cycle life and safety. "
            "Our grid-scale NovaCell Solid-X is transitioning toward next-gen solid-state cells in 2026."
        ),
        "warranty_refund_policy.txt": (
            "NovaGrid Customer Policy: Unopened hardware may be returned within 30 days "
            "for a full refund minus shipping. Warranty coverage is 10 years for NovaCell LFP-100, "
            "15 years for NovaCell Solid-X, and 8 years for GridLink Inverter."
        ),
    }
    docs = []
    for fname, text in sorted(docs_data.items()):
        with open(os.path.join(DOCS_DIR, fname), "w", encoding="utf-8") as f:
            f.write(text)
        docs.append({"source": fname, "text": text})
    return docs


@st.cache_resource(show_spinner=False)
def init_resources(api_key: str):
    """Cache data, embeddings, and Gemini model clients across UI reruns."""
    os.environ["GOOGLE_API_KEY"] = api_key
    docs = ensure_sample_data()

    llms = {
        name: ChatGoogleGenerativeAI(model=name, api_key=api_key, timeout=20, max_retries=2)
        for name in MODEL_CANDIDATES
    }
    embeddings = GoogleGenerativeAIEmbeddings(model="gemini-embedding-001", google_api_key=api_key)
    doc_vectors = embeddings.embed_documents([d["text"] for d in docs])
    return docs, doc_vectors, embeddings, llms


def call_with_fallback(llms: dict, fn):
    """Try Flash models in order so a temporary 503 spike doesn't break the demo."""
    last_err = None
    for name in MODEL_CANDIDATES:
        try:
            return fn(llms[name]), name
        except Exception as err:
            last_err = err
    raise last_err


def call_structured(llms: dict, schema, prompt: str):
    def _run(model):
        return model.with_structured_output(schema, include_raw=True).invoke(prompt)

    out, used_model = call_with_fallback(llms, _run)
    raw = out["raw"]
    toks = (raw.usage_metadata or {}).get("total_tokens", 0) if raw else 0
    return out["parsed"], toks, used_model


# ---------------------------------------------------------------------------
# Tools & Pipelines
# ---------------------------------------------------------------------------
def build_tools(docs, doc_vectors, embeddings, llms):
    def query_database(question: str) -> str:
        generated, _, _ = call_structured(
            llms,
            SQLQuery,
            f"Write a SQLite SELECT query for this question.\n{DB_SCHEMA}\nQuestion: {question}",
        )
        sql = generated.sql.strip()
        if not sql.upper().startswith("SELECT"):
            return "[DB Error] Only SELECT queries are allowed."
        conn = sqlite3.connect(DB_PATH)
        try:
            rows = conn.execute(sql).fetchall()
        except Exception as e:
            conn.close()
            return f"[DB Error] SQL failed: {e} | SQL: {sql}"
        conn.close()
        return f"[Source: SQLite DB | SQL: {sql}]\nRows: {rows}"

    def search_documents(query: str, k: int = 2) -> str:
        q_vec = embeddings.embed_query(query)
        scored = sorted(
            zip(docs, doc_vectors),
            key=lambda pair: cosine_sim(q_vec, pair[1]),
            reverse=True,
        )
        return "\n\n".join(f"[Source: doc/{d['source']}]\n{d['text']}" for d, _ in scored[:k])

    def search_web(query: str) -> str:
        if TAVILY_API_KEY:
            try:
                from tavily import TavilyClient

                client = TavilyClient(api_key=TAVILY_API_KEY)
                res = client.search(query=query, max_results=2)
                return "\n\n".join(
                    f"[Source: web/{r['url']}]\n{r['content']}" for r in res.get("results", [])
                )
            except Exception as e:
                return f"[Source: web/fallback_notice]\nTavily search failed ({type(e).__name__}); using cached trend summary."
        return (
            "[Source: web/demo_battery_trends_2026]\n"
            "Industry report: Global LFP battery adoption rose sharply in 2025-2026 due to lower cost "
            "and cobalt-free safety. Solid-state grid batteries remain in pilot phase with supply-chain "
            "delays at major European ports easing in late 2025."
        )

    return query_database, search_documents, search_web


def run_simple_rag(question: str, search_documents, llms) -> dict:
    start = time.time()
    context = search_documents(question, k=2)
    prompt = f"Answer using ONLY this context. Say if info is missing.\n\nContext:\n{context}\n\nQuestion: {question}"
    resp, used_model = call_with_fallback(llms, lambda m: m.invoke(prompt))
    tokens = (resp.usage_metadata or {}).get("total_tokens", 0)
    return {
        "answer": extract_text(resp.content),
        "tokens": tokens,
        "cost_usd": (tokens / 1000) * PRICE_PER_1K_TOKENS,
        "latency_s": round(time.time() - start, 2),
        "steps": 1,
        "retries": 0,
        "model": used_model,
        "sources": [line for line in context.splitlines() if line.startswith("[Source:")],
    }


def build_agent_graph(query_database, search_documents, search_web, llms):
    def plan_node(state: AgentState):
        parsed, toks, _ = call_structured(
            llms, PlanSchema, f"Split this into 1-3 routed sub-questions:\n{state['question']}"
        )
        tasks = [t.model_dump() for t in parsed.tasks]
        summary = " • ".join(f"[{t['source']}] {t['sub_question']}" for t in tasks)
        trace = state["trace"] + [f"PLAN | {len(tasks)} task(s): {summary}"]
>>>>>>> ccf0788 (Initial commit: Agentic RAG Research Assistant (black & rose theme))
        return {
            "tasks": tasks,
            "idx": 0,
            "query": tasks[0]["sub_question"],
            "retries": 0,
            "steps": state["steps"] + 1,
<<<<<<< HEAD
            "tokens": state["tokens"] + tokens,
            "cost_usd": state["cost_usd"] + (
                tokens / 1000
            ) * PRICE_PER_1K_TOKENS,
            "trace": state["trace"] + [
                f"PLAN | Created {len(tasks)} task(s): {summary}"
            ],
        }

    # --------------------------------------------------------
    # Retrieval node
    # --------------------------------------------------------

    def retrieve_node(state: AgentState):

        task = state["tasks"][state["idx"]]

        source = task["source"]
        query = state["query"]

        if source == "web":
            evidence = search_web(query)

        else:
            evidence = search_documents(
                query,
                k=3,
            )

        return {
            "last_evidence": evidence,
            "steps": state["steps"] + 1,
            "trace": state["trace"] + [
                f"RETRIEVE | [{source}] {query}"
            ],
        }

    # --------------------------------------------------------
    # Evidence grading node
    # --------------------------------------------------------

    def grade_node(state: AgentState):

        task = state["tasks"][state["idx"]]

        grade, tokens, _ = call_structured(
            llms,
            GradeSchema,
            f"""
            Research sub-question:
            {task['sub_question']}

            Retrieved evidence:
            {state['last_evidence']}

            Decide whether this evidence sufficiently
            answers the research sub-question.

            Evidence that reports a search failure or
            missing results is NOT sufficient.
            """,
        )

        tag = (
            "GRADE_PASS"
            if grade.sufficient
            else "GRADE_WEAK"
        )

        updates = {
            "steps": state["steps"] + 1,
            "tokens": state["tokens"] + tokens,
            "cost_usd": state["cost_usd"] + (
                tokens / 1000
            ) * PRICE_PER_1K_TOKENS,
            "trace": state["trace"] + [
                f"{tag} | {grade.reason}"
            ],
        }

        if grade.sufficient or state["retries"] >= 1:

            updates["evidence"] = (
                state["evidence"] + [
                    state["last_evidence"]
                ]
            )

            next_index = state["idx"] + 1

            updates["idx"] = next_index
            updates["retries"] = 0

            if next_index < len(state["tasks"]):

                updates["query"] = (
                    state["tasks"][next_index]["sub_question"]
                )

        return updates

    # --------------------------------------------------------
    # Query rewriting node
    # --------------------------------------------------------

    def rewrite_node(state: AgentState):

        rewritten, tokens, _ = call_structured(
            llms,
            RewriteSchema,
            f"""
            The retrieved evidence was insufficient.

            Original query:
            {state['query']}

            Previous evidence:
            {state['last_evidence'][:500]}

            Write a more specific search query.
            """,
        )

        return {
            "query": rewritten.better_query,
            "retries": state["retries"] + 1,
            "total_retries": state["total_retries"] + 1,
            "steps": state["steps"] + 1,
            "tokens": state["tokens"] + tokens,
            "cost_usd": state["cost_usd"] + (
                tokens / 1000
            ) * PRICE_PER_1K_TOKENS,
            "trace": state["trace"] + [
                f"REWRITE | {rewritten.better_query}"
            ],
        }

    # --------------------------------------------------------
    # Final synthesis node
    # --------------------------------------------------------

    def synthesize_node(state: AgentState):

        evidence = "\n\n".join(
            state["evidence"]
        )

        if not evidence.strip():
            evidence = (
                "No research evidence was successfully retrieved."
            )

        answer, tokens, _ = call_structured(
            llms,
            FinalAnswerSchema,
            f"""
            You are an expert research assistant.

            Answer the user's original question using
            ONLY the evidence below.

            Requirements:
            1. Combine relevant internal and external findings.
            2. Include inline citations such as
               [Source: doc/product_roadmap.txt].
            3. Clearly distinguish internal information
               from external information.
            4. Never invent missing facts.
            5. If evidence is missing, explain that clearly.

            RESEARCH EVIDENCE:
            {evidence}

            USER QUESTION:
            {state['question']}
            """,
        )

        return {
            "final_answer": answer.answer,
            "citations": answer.citations,
            "steps": state["steps"] + 1,
            "tokens": state["tokens"] + tokens,
            "cost_usd": state["cost_usd"] + (
                tokens / 1000
            ) * PRICE_PER_1K_TOKENS,
            "trace": state["trace"] + [
                f"SYNTHESIZE | Final answer with {len(answer.citations)} citation(s)"
            ],
        }

    # --------------------------------------------------------
    # Workflow routing
    # --------------------------------------------------------

    def after_grade(state: AgentState):

        if state["steps"] >= state["max_steps"]:
            return "synthesize"

        if state["tokens"] >= state["max_tokens"]:
            return "synthesize"

        if state["cost_usd"] >= state["max_cost_usd"]:
            return "synthesize"

        if state["idx"] >= len(state["tasks"]):
            return "synthesize"

        last_trace = state["trace"][-1]

        if (
            last_trace.startswith("GRADE_WEAK")
            and state["retries"] < 1
        ):
            return "rewrite"

        return "retrieve"

    # --------------------------------------------------------
    # Build graph
    # --------------------------------------------------------

    builder = StateGraph(AgentState)

=======
            "tokens": state["tokens"] + toks,
            "cost_usd": state["cost_usd"] + (toks / 1000) * PRICE_PER_1K_TOKENS,
            "trace": trace,
        }

    def retrieve_node(state: AgentState):
        task = state["tasks"][state["idx"]]
        src, q = task["source"], state["query"]
        if src == "database":
            ev = query_database(q)
        elif src == "web":
            ev = search_web(q)
        else:
            ev = search_documents(q, k=2)
        trace = state["trace"] + [f"RETRIEVE | [{src}] try #{state['retries'] + 1}: {q}"]
        return {"last_evidence": ev, "steps": state["steps"] + 1, "trace": trace}

    def grade_node(state: AgentState):
        task = state["tasks"][state["idx"]]
        grade, toks, _ = call_structured(
            llms,
            GradeSchema,
            f"Sub-question: {task['sub_question']}\nEvidence:\n{state['last_evidence']}\n"
            "Does this evidence sufficiently answer the sub-question?",
        )
        ok = grade.sufficient
        tag = "GRADE_PASS" if ok else "GRADE_WEAK"
        trace = state["trace"] + [f"{tag} | {grade.reason}"]
        updates = {
            "steps": state["steps"] + 1,
            "tokens": state["tokens"] + toks,
            "cost_usd": state["cost_usd"] + (toks / 1000) * PRICE_PER_1K_TOKENS,
            "trace": trace,
        }
        if ok or state["retries"] >= 1:
            updates["evidence"] = state["evidence"] + [state["last_evidence"]]
            next_idx = state["idx"] + 1
            updates["idx"] = next_idx
            updates["retries"] = 0
            if next_idx < len(state["tasks"]):
                updates["query"] = state["tasks"][next_idx]["sub_question"]
        return updates

    def rewrite_node(state: AgentState):
        rw, toks, _ = call_structured(
            llms,
            RewriteSchema,
            f"The evidence was weak for: {state['query']}\n"
            f"Last evidence: {state['last_evidence'][:300]}\nWrite a clearer, more specific query.",
        )
        trace = state["trace"] + [f"REWRITE | {rw.better_query}"]
        return {
            "query": rw.better_query,
            "retries": state["retries"] + 1,
            "total_retries": state["total_retries"] + 1,
            "steps": state["steps"] + 1,
            "tokens": state["tokens"] + toks,
            "cost_usd": state["cost_usd"] + (toks / 1000) * PRICE_PER_1K_TOKENS,
            "trace": trace,
        }

    def synthesize_node(state: AgentState):
        joined = "\n\n".join(state["evidence"])
        ans, toks, _ = call_structured(
            llms,
            FinalAnswerSchema,
            "Answer the user question using ONLY the evidence below. Include inline [Source: ...] citations. "
            "If information is missing from the evidence, state that clearly.\n\n"
            f"Evidence:\n{joined}\n\nQuestion: {state['question']}",
        )
        trace = state["trace"] + [f"SYNTHESIZE | Final answer with {len(ans.citations)} citation(s)"]
        return {
            "final_answer": ans.answer,
            "citations": ans.citations,
            "steps": state["steps"] + 1,
            "tokens": state["tokens"] + toks,
            "cost_usd": state["cost_usd"] + (toks / 1000) * PRICE_PER_1K_TOKENS,
            "trace": trace,
        }

    def after_grade(state: AgentState) -> str:
        if (
            state["steps"] >= state["max_steps"]
            or state["tokens"] >= state["max_tokens"]
            or state["cost_usd"] >= state["max_cost_usd"]
        ):
            return "synthesize"
        if state["idx"] >= len(state["tasks"]):
            return "synthesize"
        if state["trace"][-1].startswith("GRADE_WEAK") and state["retries"] < 1:
            return "rewrite"
        return "retrieve"

    builder = StateGraph(AgentState)
>>>>>>> ccf0788 (Initial commit: Agentic RAG Research Assistant (black & rose theme))
    builder.add_node("plan", plan_node)
    builder.add_node("retrieve", retrieve_node)
    builder.add_node("grade", grade_node)
    builder.add_node("rewrite", rewrite_node)
    builder.add_node("synthesize", synthesize_node)

    builder.add_edge(START, "plan")
    builder.add_edge("plan", "retrieve")
    builder.add_edge("retrieve", "grade")
<<<<<<< HEAD

    builder.add_conditional_edges(
        "grade",
        after_grade,
        {
            "retrieve": "retrieve",
            "rewrite": "rewrite",
            "synthesize": "synthesize",
        },
    )

    builder.add_edge("rewrite", "retrieve")
    builder.add_edge("synthesize", END)

    return builder.compile()


# ============================================================
# 13. DISPLAY AGENT TRACE
# ============================================================

def render_trace(trace):

=======
    builder.add_conditional_edges(
        "grade",
        after_grade,
        {"retrieve": "retrieve", "rewrite": "rewrite", "synthesize": "synthesize"},
    )
    builder.add_edge("rewrite", "retrieve")
    builder.add_edge("synthesize", END)
    return builder.compile()


def render_trace(trace: list[str]):
>>>>>>> ccf0788 (Initial commit: Agentic RAG Research Assistant (black & rose theme))
    badge_map = {
        "PLAN": ("PLAN", "b-plan"),
        "RETRIEVE": ("RETRIEVE", "b-retrieve"),
        "GRADE_PASS": ("PASS", "b-grade-pass"),
        "GRADE_WEAK": ("WEAK", "b-grade-weak"),
        "REWRITE": ("REWRITE", "b-rewrite"),
        "SYNTHESIZE": ("ANSWER", "b-synth"),
    }
<<<<<<< HEAD

    for entry in trace:

        key, _, detail = entry.partition(" | ")

        label, css = badge_map.get(
            key,
            (key, "b-retrieve"),
        )

        st.markdown(
            f"""
            <div class="trace-item">
                <span class="trace-badge {css}">
                    {html.escape(label)}
                </span>
                <span>{html.escape(detail)}</span>
            </div>
            """,
=======
    for entry in trace:
        key, _, detail = entry.partition(" | ")
        label, css = badge_map.get(key, (key, "b-retrieve"))
        st.markdown(
            f'<div class="trace-item">'
            f'<span class="trace-badge {css}">{html.escape(label)}</span>'
            f'<span>{html.escape(detail)}</span>'
            f'</div>',
>>>>>>> ccf0788 (Initial commit: Agentic RAG Research Assistant (black & rose theme))
            unsafe_allow_html=True,
        )


<<<<<<< HEAD
# ============================================================
# 14. AGENTIC RAG RESULT CARD
# ============================================================

def render_agent_card(result):

    citations = "".join(
        f'<span class="citation-chip">{html.escape(c)}</span>'
        for c in result.get("citations", [])
    )

    stop_tag = (
        "COMPLETED"
        if result["stopped_reason"] == "completed"
        else f"CAP: {result['stopped_reason'].upper()}"
    )

    st.markdown(
        f"""
        <div class="glass-card-accent">

            <div class="card-header">
                <span class="card-title">
                    Agentic RAG Research Result
                </span>
                <span class="tag-pink">
                    {html.escape(stop_tag)}
                </span>
            </div>

            <div class="answer-body">
                {html.escape(result['final_answer'])}
            </div>

            <div style="margin-top:15px;">
                {citations}
            </div>

            <div class="metric-grid">

                <div class="metric-tile">
                    <div class="metric-label">Steps</div>
                    <div class="metric-value-violet">
                        {result['steps']}
                    </div>
                </div>

                <div class="metric-tile">
                    <div class="metric-label">Retries</div>
                    <div class="metric-value">
                        {result['total_retries']}
                    </div>
                </div>

                <div class="metric-tile">
                    <div class="metric-label">Tokens</div>
                    <div class="metric-value">
                        {result['tokens']:,}
                    </div>
                </div>

                <div class="metric-tile">
                    <div class="metric-label">Estimated Cost</div>
                    <div class="metric-value">
                        ${result['cost_usd']:.5f}
                    </div>
                </div>

                <div class="metric-tile">
                    <div class="metric-label">Latency</div>
                    <div class="metric-value">
                        {result['latency_s']:.2f}s
                    </div>
                </div>

=======
def render_agent_card(res: dict):
    citations_html = "".join(
        f'<span class="citation-chip">{html.escape(c)}</span>' for c in res.get("citations", [])
    )
    stop_tag = "COMPLETED" if res["stopped_reason"] == "completed" else f"CAP: {res['stopped_reason'].upper()}"
    st.markdown(
        f"""
        <div class="glass-card-accent">
            <div class="card-header">
                <span class="card-title">Agentic RAG Assistant</span>
                <span class="tag-blue">{html.escape(stop_tag)}</span>
            </div>
            <div class="answer-body">{html.escape(res['final_answer'])}</div>
            <div style="margin-top:0.75rem;">{citations_html}</div>
            <div class="metric-grid">
                <div class="metric-tile"><div class="metric-label">Steps</div><div class="metric-value-blue">{res['steps']}</div></div>
                <div class="metric-tile"><div class="metric-label">Retries</div><div class="metric-value">{res['total_retries']}</div></div>
                <div class="metric-tile"><div class="metric-label">Tokens</div><div class="metric-value">{res['tokens']:,}</div></div>
                <div class="metric-tile"><div class="metric-label">Est. Cost</div><div class="metric-value">${res['cost_usd']:.5f}</div></div>
                <div class="metric-tile"><div class="metric-label">Latency</div><div class="metric-value">{res['latency_s']:.2f}s</div></div>
>>>>>>> ccf0788 (Initial commit: Agentic RAG Research Assistant (black & rose theme))
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


<<<<<<< HEAD
# ============================================================
# 15. SIMPLE RAG RESULT CARD
# ============================================================

def render_baseline_card(result):

    sources = "".join(
        f'<span class="citation-chip">{html.escape(s)}</span>'
        for s in result.get("sources", [])
    )

    st.markdown(
        f"""
        <div class="glass-card">

            <div class="card-header">
                <span class="card-title">
                    Simple Single-Pass RAG
                </span>
                <span class="tag-violet">
                    BASELINE
                </span>
            </div>

            <div class="answer-body">
                {html.escape(result['answer'])}
            </div>

            <div style="margin-top:15px;">
                {sources}
            </div>

            <div class="metric-grid">

                <div class="metric-tile">
                    <div class="metric-label">Steps</div>
                    <div class="metric-value">
                        {result['steps']}
                    </div>
                </div>

                <div class="metric-tile">
                    <div class="metric-label">Tokens</div>
                    <div class="metric-value">
                        {result['tokens']:,}
                    </div>
                </div>

                <div class="metric-tile">
                    <div class="metric-label">Estimated Cost</div>
                    <div class="metric-value">
                        ${result['cost_usd']:.5f}
                    </div>
                </div>

                <div class="metric-tile">
                    <div class="metric-label">Latency</div>
                    <div class="metric-value">
                        {result['latency_s']:.2f}s
                    </div>
                </div>

=======
def render_baseline_card(res: dict):
    sources_html = "".join(
        f'<span class="citation-chip">{html.escape(s)}</span>' for s in res.get("sources", [])
    )
    st.markdown(
        f"""
        <div class="glass-card">
            <div class="card-header">
                <span class="card-title">Simple Single-Pass RAG</span>
                <span class="tag-gray">BASELINE</span>
            </div>
            <div class="answer-body">{html.escape(res['answer'])}</div>
            <div style="margin-top:0.75rem;">{sources_html}</div>
            <div class="metric-grid">
                <div class="metric-tile"><div class="metric-label">Steps</div><div class="metric-value">{res['steps']}</div></div>
                <div class="metric-tile"><div class="metric-label">Retries</div><div class="metric-value">{res['retries']}</div></div>
                <div class="metric-tile"><div class="metric-label">Tokens</div><div class="metric-value">{res['tokens']:,}</div></div>
                <div class="metric-tile"><div class="metric-label">Est. Cost</div><div class="metric-value">${res['cost_usd']:.5f}</div></div>
                <div class="metric-tile"><div class="metric-label">Latency</div><div class="metric-value">{res['latency_s']:.2f}s</div></div>
>>>>>>> ccf0788 (Initial commit: Agentic RAG Research Assistant (black & rose theme))
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


<<<<<<< HEAD
# ============================================================
# 16. SIDEBAR
# ============================================================

with st.sidebar:

    st.markdown("## Configuration")

    mode = st.radio(
        "Execution Mode",
        [
            "Compare Side-by-Side",
            "Agentic RAG Only",
            "Simple Baseline Only",
        ],
        index=0,
    )

    st.markdown("## Guardrails")

    max_steps = st.slider(
        "Maximum Steps",
        3, 20, 15,
    )

    max_tokens = st.slider(
        "Maximum Tokens",
        1000, 20000, 15000, 1000,
    )

    max_cost_usd = st.slider(
        "Maximum Cost (USD)",
        0.001, 0.050, 0.050, 0.001,
        format="$%.3f",
    )

    st.markdown("## Sample Questions")

    if "question_input" not in st.session_state:
        st.session_state["question_input"] = SAMPLE_QUESTIONS[0]

    for index, sample in enumerate(SAMPLE_QUESTIONS):

        if st.button(
            sample,
            key=f"sample_{index}",
            use_container_width=True,
        ):
            st.session_state["question_input"] = sample
            st.rerun()

    st.markdown("## System Status")

    gemini_status = (
        "Ready" if GOOGLE_API_KEY else "Missing"
    )

    tavily_status = (
        "Live" if TAVILY_API_KEY else "Missing"
    )

    st.markdown(
        f"""
        <div class="pill-row">
            <span class="status-pill">
                <span class="dot-pink"></span>
                Gemini: {gemini_status}
            </span>

            <span class="status-pill">
                <span class="dot-pink"></span>
                Tavily: {tavily_status}
            </span>
        </div>
        """,
=======
# ---------------------------------------------------------------------------
# Sidebar Controls
# ---------------------------------------------------------------------------
with st.sidebar:
    st.markdown("### Configuration")
    mode = st.radio(
        "Execution mode",
        ["Compare Side-by-Side", "Agentic RAG Only", "Simple Baseline Only"],
        index=0,
    )

    st.markdown("### Guardrails")
    max_steps = st.slider("Max steps", min_value=3, max_value=20, value=15, step=1)
    max_tokens = st.slider("Max tokens", min_value=1000, max_value=20000, value=15000, step=1000)
    max_cost_usd = st.slider("Max cost (USD)", min_value=0.001, max_value=0.050, value=0.050, step=0.001, format="$%.3f")

    st.markdown("### Sample Questions")
    if "question_input" not in st.session_state:
        st.session_state["question_input"] = SAMPLE_QUESTIONS[0]

    for i, sq in enumerate(SAMPLE_QUESTIONS):
        if st.button(sq, key=f"sample_{i}", use_container_width=True):
            st.session_state["question_input"] = sq
            st.rerun()

    st.markdown("### System Status")
    gemini_dot = "dot-blue" if GOOGLE_API_KEY else "dot-gray"
    tavily_dot = "dot-blue" if TAVILY_API_KEY else "dot-gray"
    st.markdown(
        f'<div class="pill-row" style="margin-top:0.35rem;">'
        f'<span class="status-pill"><span class="{gemini_dot}"></span>Gemini API {"Ready" if GOOGLE_API_KEY else "Missing"}</span>'
        f'<span class="status-pill"><span class="{tavily_dot}"></span>Tavily {"Live" if TAVILY_API_KEY else "Demo"}</span>'
        f'</div>',
>>>>>>> ccf0788 (Initial commit: Agentic RAG Research Assistant (black & rose theme))
        unsafe_allow_html=True,
    )


<<<<<<< HEAD
# ============================================================
# 17. HERO HEADER
# ============================================================

st.markdown(
    """
    <div class="hero-card">

        <div class="hero-eyebrow">
            LangGraph • Gemini • Tavily
        </div>

        <h1 class="hero-title">
            Agentic RAG Research Assistant
        </h1>

        <p class="hero-sub">
            An intelligent research assistant that plans complex
            questions, retrieves internal documents and external
            web information, evaluates evidence, rewrites weak
            queries, and generates citation-supported answers.
        </p>

        <div class="pill-row">

            <span class="status-pill">
                <span class="dot-pink"></span>
                Internal Document Search
            </span>

            <span class="status-pill">
                <span class="dot-pink"></span>
                Gemini Embeddings
            </span>

            <span class="status-pill">
                <span class="dot-pink"></span>
                Tavily Web Search
            </span>

            <span class="status-pill">
                <span class="dot-pink"></span>
                LangGraph Agents
            </span>

            <span class="status-pill">
                <span class="dot-pink"></span>
                Cost Guardrails
            </span>

=======
# ---------------------------------------------------------------------------
# Hero Header
# ---------------------------------------------------------------------------
st.markdown(
    """
    <div class="hero-card">
        <div class="hero-eyebrow">LangGraph &bull; Gemini &bull; Pydantic</div>
        <h1 class="hero-title">Agentic RAG Research Assistant</h1>
        <p class="hero-sub">
            Plans complex multi-hop questions, routes sub-tasks across SQL, vector search, and live web,
            grades retrieved evidence with automatic query rewriting, cites sources, and enforces cost guardrails.
        </p>
        <div class="pill-row">
            <span class="status-pill"><span class="dot-blue"></span>SQLite: NovaGrid DB</span>
            <span class="status-pill"><span class="dot-blue"></span>Vector DB: Gemini Embeddings</span>
            <span class="status-pill"><span class="dot-blue"></span>Web: Tavily Search</span>
            <span class="status-pill"><span class="dot-blue"></span>Guardrails: Step / Token / Cost Caps</span>
>>>>>>> ccf0788 (Initial commit: Agentic RAG Research Assistant (black & rose theme))
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

<<<<<<< HEAD

# ============================================================
# 18. API KEY VALIDATION
# ============================================================

if not GOOGLE_API_KEY:

    st.error(
        "Missing GOOGLE_API_KEY. Add it to your .env file."
    )

    st.stop()


# ============================================================
# 19. INITIALIZE RESOURCES
# ============================================================

try:

    with st.spinner("Initializing Gemini and document embeddings..."):

        docs, doc_vectors, embeddings, llms = init_resources(
            GOOGLE_API_KEY
        )

        search_documents, search_web = build_tools(
            docs,
            doc_vectors,
            embeddings,
        )

        agent_graph = build_agent_graph(
            search_documents,
            search_web,
            llms,
        )

except Exception as error:

    st.error(
        f"Could not initialize the research pipeline: {error}"
    )

    st.stop()


# ============================================================
# 20. MAIN QUESTION INPUT
# ============================================================

st.markdown("### Ask Your Research Question")

question = st.text_area(
    "Research Question",
    key="question_input",
    height=100,
    placeholder=(
        "Example: Compare our internal product roadmap "
        "with current external battery technology trends."
    ),
    label_visibility="collapsed",
)

col_button, col_info = st.columns([1.3, 4])

with col_button:

    run_clicked = st.button(
        "Run Research Assistant",
        type="primary",
        use_container_width=True,
    )

with col_info:

    st.markdown(
        """
        <div style="color:#B8A9C8; padding-top:10px; font-size:13px;">
            Ask multi-step questions requiring internal and external evidence.
        </div>
        """,
        unsafe_allow_html=True,
    )


# ============================================================
# 21. RUN RESEARCH PIPELINE
# ============================================================

if run_clicked:

    if not question.strip():

        st.warning("Please enter a valid research question.")

    else:

        agent_result = None
        baseline_result = None

        with st.spinner(
            "Research agents are planning and retrieving evidence..."
        ):

            # -----------------------------------------------
            # Agentic RAG
            # -----------------------------------------------

            if mode in (
                "Compare Side-by-Side",
                "Agentic RAG Only",
            ):

                start_time = time.time()

                initial_state = {
                    "question": question.strip(),
                    "tasks": [],
                    "idx": 0,
                    "query": question.strip(),
                    "last_evidence": "",
                    "evidence": [],
                    "retries": 0,
                    "total_retries": 0,
                    "steps": 0,
                    "tokens": 0,
                    "cost_usd": 0.0,
                    "max_steps": max_steps,
                    "max_tokens": max_tokens,
                    "max_cost_usd": max_cost_usd,
                    "trace": [],
                    "final_answer": "",
                    "citations": [],
                    "stopped_reason": "completed",
                }

                try:

                    output = agent_graph.invoke(
                        initial_state
                    )

                    if output["steps"] >= max_steps:
                        output["stopped_reason"] = "max_steps"

                    elif output["tokens"] >= max_tokens:
                        output["stopped_reason"] = "max_tokens"

                    elif output["cost_usd"] >= max_cost_usd:
                        output["stopped_reason"] = "max_cost"

                    output["latency_s"] = round(
                        time.time() - start_time,
                        2,
                    )

                    agent_result = output

                except Exception as error:

                    st.error(
                        f"Agentic RAG failed: {type(error).__name__}: {error}"
                    )

            # -----------------------------------------------
            # Simple RAG baseline
            # -----------------------------------------------

            if mode in (
                "Compare Side-by-Side",
                "Simple Baseline Only",
            ):

                try:

                    baseline_result = run_simple_rag(
                        question.strip(),
                        search_documents,
                        llms,
                    )

                except Exception as error:

                    st.error(
                        f"Simple RAG failed: {type(error).__name__}: {error}"
                    )

        # -----------------------------------------------
        # Display results
        # -----------------------------------------------

        st.markdown("---")

        if (
            mode == "Compare Side-by-Side"
            and agent_result
            and baseline_result
        ):

            st.markdown("### Research Results")

            col1, col2 = st.columns(2, gap="medium")

            with col1:
                render_agent_card(agent_result)

            with col2:
                render_baseline_card(baseline_result)

            token_difference = (
                agent_result["tokens"]
                - baseline_result["tokens"]
            )

            st.markdown(
                f"""
                <div class="glass-card">
                    <b style="color:#F9A8D4;">
                        Performance Comparison
                    </b>
                    <p style="color:#EDE5F5;">
                        Agentic RAG used
                        <b style="color:#A78BFA;">
                            {token_difference:+,} tokens
                        </b>
                        compared with Simple RAG.
                        Agentic RAG performs additional planning,
                        retrieval, evidence grading and rewriting.
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )

        elif agent_result:

            render_agent_card(agent_result)

        elif baseline_result:

            render_baseline_card(baseline_result)

        # -----------------------------------------------
        # Execution trace
        # -----------------------------------------------

        if agent_result and agent_result.get("trace"):

            with st.expander(
                "View Agent Plan and Execution Trace",
                expanded=True,
            ):

                render_trace(
                    agent_result["trace"]
                )


# ============================================================
# 22. INTERNAL KNOWLEDGE BASE EXPLORER
# ============================================================

st.markdown("---")

with st.expander(
    "Explore Internal Knowledge Base",
    expanded=False,
):

    st.markdown("### Available Internal Documents")

    st.caption(
        "These documents are loaded from your data/docs folder "
        "and converted into Gemini embeddings."
    )

    st.markdown(
        f"**Total documents loaded: {len(docs)}**"
    )

    for document in docs:

        st.markdown(
            f"""
            <div class="glass-card">

                <div style="
                    color:#F9A8D4;
                    font-size:13px;
                    font-weight:750;
                    margin-bottom:10px;
                ">
                    {html.escape(document['source'])}
                </div>

                <div class="answer-body">
                    {html.escape(document['text'])}
                </div>

            </div>
            """,
            unsafe_allow_html=True,
        )


# ============================================================
# 23. FOOTER
# ============================================================

st.markdown(
    """
    <div style="
        text-align:center;
        color:#8B7A99;
        font-size:12px;
        padding:25px 0;
    ">
        Agentic RAG Research Assistant
        <br>
        Built with Python • Gemini • LangGraph • Tavily
    </div>
    """,
    unsafe_allow_html=True,
)
=======
if not GOOGLE_API_KEY:
    st.error(
        "Missing `GOOGLE_API_KEY`. Add it to your local `.env` file or to **Streamlit Cloud → Settings → Secrets** to start."
    )
    st.stop()


# ---------------------------------------------------------------------------
# Initialize Cached Pipeline
# ---------------------------------------------------------------------------
try:
    docs, doc_vectors, embeddings, llms = init_resources(GOOGLE_API_KEY)
    query_database, search_documents, search_web = build_tools(docs, doc_vectors, embeddings, llms)
    agent_graph = build_agent_graph(query_database, search_documents, search_web, llms)
except Exception as init_err:
    st.error(f"Could not initialize Gemini embeddings/models: {init_err}")
    st.stop()


# ---------------------------------------------------------------------------
# Main Query Input
# ---------------------------------------------------------------------------
question = st.text_area(
    "Ask a research question",
    key="question_input",
    height=84,
    placeholder="Ask anything spanning NovaGrid's SQL database, internal memos, or 2026 web trends...",
)

col_btn, col_hint = st.columns([1.2, 4])
with col_btn:
    run_clicked = st.button("Run Research Assistant", type="primary", use_container_width=True)
with col_hint:
    st.markdown(
        '<div style="color:#64748B; font-size:0.82rem; padding-top:0.65rem;">'
        'Try a multi-hop question or set <b>Max steps = 3</b> in the sidebar to test the guardrail stop.'
        '</div>',
        unsafe_allow_html=True,
    )

if run_clicked and question.strip():
    agent_res = None
    base_res = None

    with st.spinner("Running research pipeline..."):
        if mode in ("Compare Side-by-Side", "Agentic RAG Only"):
            start = time.time()
            try:
                out = agent_graph.invoke(
                    {
                        "question": question.strip(),
                        "tasks": [],
                        "idx": 0,
                        "query": question.strip(),
                        "last_evidence": "",
                        "evidence": [],
                        "retries": 0,
                        "total_retries": 0,
                        "steps": 0,
                        "tokens": 0,
                        "cost_usd": 0.0,
                        "max_steps": max_steps,
                        "max_tokens": max_tokens,
                        "max_cost_usd": max_cost_usd,
                        "trace": [],
                        "final_answer": "",
                        "citations": [],
                        "stopped_reason": "completed",
                    }
                )
                if out["steps"] >= max_steps:
                    out["stopped_reason"] = "max_steps"
                elif out["tokens"] >= max_tokens:
                    out["stopped_reason"] = "max_tokens"
                elif out["cost_usd"] >= max_cost_usd:
                    out["stopped_reason"] = "max_cost"
                out["latency_s"] = round(time.time() - start, 2)
                agent_res = out
            except Exception as e:
                st.error(f"Agent run failed ({type(e).__name__}): {e}")

        if mode in ("Compare Side-by-Side", "Simple Baseline Only"):
            try:
                base_res = run_simple_rag(question.strip(), search_documents, llms)
            except Exception as e:
                st.error(f"Baseline run failed ({type(e).__name__}): {e}")

    st.markdown("---")
    if mode == "Compare Side-by-Side" and agent_res and base_res:
        c1, c2 = st.columns(2, gap="medium")
        with c1:
            render_agent_card(agent_res)
        with c2:
            render_baseline_card(base_res)

        delta_tok = agent_res["tokens"] - base_res["tokens"]
        ratio = agent_res["tokens"] / base_res["tokens"] if base_res["tokens"] else 0.0
        st.markdown(
            f'<div class="glass-card" style="padding:0.9rem 1.25rem;">'
            f'<span style="color:#94A3B8; font-size:0.86rem;">Cost Trade-Off: </span>'
            f'<span style="color:#E2E8F0; font-size:0.9rem;">Agentic RAG used '
            f'<b style="color:#60A5FA;">+{delta_tok:,} tokens ({ratio:.1f}× baseline)</b> '
            f'to plan, verify across sources, and cite findings.</span>'
            f'</div>',
            unsafe_allow_html=True,
        )
    elif agent_res:
        render_agent_card(agent_res)
    elif base_res:
        render_baseline_card(base_res)

    if agent_res and agent_res.get("trace"):
        with st.expander("View Agent Plan & Step-by-Step Trace", expanded=True):
            render_trace(agent_res["trace"])


# ---------------------------------------------------------------------------
# Knowledge Base Explorer (Great for Demos & Learning!)
# ---------------------------------------------------------------------------
st.markdown("<div style='height:0.6rem;'></div>", unsafe_allow_html=True)
with st.expander("Inspect NovaGrid Knowledge Sources (SQLite + Internal Docs)"):
    tab_sql, tab_docs = st.tabs(["SQLite Database", "Internal Documents"])
    with tab_sql:
        conn = sqlite3.connect(DB_PATH)
        sales_rows = conn.execute("SELECT * FROM quarterly_sales").fetchall()
        prod_rows = conn.execute("SELECT * FROM product_specs").fetchall()
        conn.close()
        st.caption("Table: `quarterly_sales` (quarter, region, revenue_m, target_m, units_sold)")
        st.dataframe(
            [
                {"quarter": r[0], "region": r[1], "revenue_m": r[2], "target_m": r[3], "units_sold": r[4]}
                for r in sales_rows
            ],
            use_container_width=True,
            hide_index=True,
        )
        st.caption("Table: `product_specs` (product_name, category, unit_price_usd, warranty_years)")
        st.dataframe(
            [
                {"product_name": r[0], "category": r[1], "unit_price_usd": r[2], "warranty_years": r[3]}
                for r in prod_rows
            ],
            use_container_width=True,
            hide_index=True,
        )
    with tab_docs:
        for d in docs:
            st.markdown(
                f'<div class="glass-card" style="padding:0.9rem 1.1rem; margin-bottom:0.6rem;">'
                f'<div style="color:#60A5FA; font-family:monospace; font-size:0.78rem; margin-bottom:0.35rem;">'
                f'doc/{html.escape(d["source"])}</div>'
                f'<div style="color:#CBD5E1; font-size:0.88rem; line-height:1.55;">{html.escape(d["text"])}</div>'
                f'</div>',
                unsafe_allow_html=True,
            )
>>>>>>> ccf0788 (Initial commit: Agentic RAG Research Assistant (black & rose theme))
