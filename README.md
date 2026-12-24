# Agentic RAG Research Assistant

An intelligent AI-powered research assistant that uses **Agentic Retrieval-Augmented Generation (RAG)** to answer complex questions by retrieving relevant information from internal documents and external web sources.

Built using Python, Streamlit, Google Gemini, LangGraph, and Tavily.

## Overview

Traditional RAG applications retrieve information and generate answers in a single workflow. This project takes a more intelligent approach using an agentic workflow.

The system analyzes user questions, creates a research plan, decides whether to search internal documents or external web sources, evaluates the retrieved information, and generates a final response with source references.

## Key Features

- **Agentic RAG:** Uses an intelligent multi-step workflow to research questions.
- **Internal Document Retrieval:** Retrieves relevant information from uploaded text documents.
- **External Web Search:** Uses Tavily to retrieve information from external web sources.
- **Intelligent Query Planning:** Breaks complex questions into smaller research tasks.
- **Retrieval Evaluation:** Evaluates whether retrieved information is sufficient to answer a question.
- **Query Rewriting:** Improves search queries when the retrieved information is insufficient.
- **Source Citations:** Provides source references to support generated answers.
- **Baseline RAG Comparison:** Compares traditional RAG with Agentic RAG.
- **Interactive Interface:** Provides a Streamlit interface with a dark, pink, and violet theme.
- **Execution Monitoring:** Displays research steps, token usage, and execution metrics.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web interface |
| Google Gemini | LLM for planning and answer generation |
| Gemini Embeddings | Document and query vector embeddings |
| LangGraph | Agentic workflow orchestration |
| LangChain | LLM and embedding integration |
| Tavily | External web search |
| Pydantic | Structured output validation |

## System Architecture

The application follows an agentic research workflow:

1. **User Query:** Accepts a research question.
2. **Planning:** Breaks the question into smaller subtasks.
3. **Source Selection:** Selects internal documents or external web search.
4. **Retrieval:** Retrieves relevant information from the selected source.
5. **Grading:** Evaluates the relevance and sufficiency of retrieved information.
6. **Query Rewriting:** Refines the query if the retrieved information is insufficient.
7. **Synthesis:** Combines the collected evidence into a final answer.
8. **Citations:** Provides source references for the generated response.

## Project Structure

```text
agentic-rag-research-assistant/
│
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── research_assistant_final.ipynb
│
└── data/
    └── docs/
        ├── product_roadmap.txt
        ├── q3_europe_memo.txt
        └── warranty_refund_policy.txt
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Folder

```bash
cd agentic-rag-research-assistant
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure API Keys

Create a `.env` file in the project root directory.

Add your API keys:

```env
GOOGLE_API_KEY=your_gemini_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Obtain API keys from:

- Google AI Studio: https://aistudio.google.com/
- Tavily: https://tavily.com/

**Important:** Never upload your `.env` file or expose your API keys publicly.

### 6. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## RAG vs Agentic RAG

| Traditional RAG | Agentic RAG |
|---|---|
| Retrieves information in a single workflow | Uses a multi-step research workflow |
| Usually follows a fixed retrieval process | Dynamically selects information sources |
| Limited retrieval evaluation | Evaluates retrieved information |
| Does not necessarily rewrite queries | Can rewrite queries when needed |
| Generates answers from retrieved context | Plans, retrieves, evaluates, and synthesizes evidence |

## Future Enhancements

- Support for PDF and DOCX document ingestion.
- Improved document chunking and retrieval strategies.
- Advanced semantic search and reranking.
- Conversation history and memory.
- Enhanced source verification.
- Deployment as a cloud-based application.

## Learning Outcomes

Through this project, I explored:

- Retrieval-Augmented Generation (RAG).
- Agentic AI workflows.
- Large Language Models (LLMs).
- Vector embeddings and semantic similarity.
- Multi-step reasoning and query planning.
- LangGraph workflow orchestration.
- Integration of internal knowledge sources and external web search.
- Building AI applications using Streamlit.

## Author

**Abhirami S.**

---

*This project was developed as a practical exploration of Agentic RAG systems and intelligent AI-powered research applications.*
