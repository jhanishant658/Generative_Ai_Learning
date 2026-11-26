# 🚀 Generative AI & LLMs with LangChain — Learning Journey

Welcome to my public learning repository! Here, I am documenting my hands-on journey into **Generative AI, Large Language Models (LLMs), Retrieval-Augmented Generation (RAG), and AI Agents** using **LangChain** and **Python**. 

I am following the [CampusX Generative AI using LangChain](https://youtube.com/playlist?list=PLKnIA16_RmvaTbihpo4MtzVm4XOQa0ER0&si=gjgNdZhlavomc8Gg) playlist, writing all code from scratch, and pushing regular updates to track my progress.

---

## 🛠️ Tech Stack & Tools I Will Use
* **Language:** Python 3.12
* **Framework:** LangChain, LangChain Core, LangGraph
* **LLM Providers:** OpenAI, Google Gemini, Anthropic Claude, Hugging Face
* **Local LLMs:** Ollama
* **Vector Stores & ML Utilities:** FAISS / Chroma, NumPy, Scikit-Learn
* **Environment Management:** `venv`, `python-dotenv`

---

## 🗺️ My Learning Roadmap & Checklist

### Phase 1: Foundations & Core Components
- [x] **Environment & Setup:** Configure Python 3.12 virtual environment, dependencies, and GitHub workflow.
- [x] **GenAI & LangChain Basics:** Understand the GenAI roadmap, LangChain architecture, and core components (Models, Prompts, Chains, Memory, Indexes, Agents).
- [ ] **LangChain Models:** Implement and compare LLMs, Chat Models, and Embedding Models across OpenAI, Gemini, Anthropic, and Hugging Face.
- [ ] **Prompts in LangChain:** Build dynamic `PromptTemplate`s, `ChatPromptTemplate`s, and a terminal-based chatbot with conversation history (`SystemMessage`, `HumanMessage`, `AIMessage`).

### Phase 2: Structured Outputs & Control Flow
- [ ] **Structured Output:** Enforce schema-validated responses from LLMs using `TypedDict`, `Pydantic`, and JSON Schema.
- [ ] **Output Parsers:** Parse and transform raw LLM outputs using `StrOutputParser`, `JsonOutputParser`, `StructuredOutputParser`, and `PydanticOutputParser`.
- [ ] **Chains in LangChain:** Connect multiple components using Simple, Sequential, Parallel, and Conditional chains.
- [ ] **Runnables & LCEL:** Master LangChain Expression Language (LCEL), Runnable Primitives (`RunnableSequence`, `RunnableParallel`, `RunnablePassthrough`, `RunnableLambda`, `RunnableBranch`).

### Phase 3: Retrieval-Augmented Generation (RAG)
- [ ] **Document Loaders:** Extract data from PDFs, text files, web pages, and CSVs.
- [ ] **Text Splitters:** Implement chunking strategies (Length-based, Text-structure based, Document-structure based, Semantic meaning-based).
- [ ] **Vector Stores:** Store and query high-dimensional embeddings using vector databases.
- [ ] **Retrievers:** Build semantic search, MMR (Maximal Marginal Relevance), Multi-Query, and Contextual Compression retrievers.
- [ ] **RAG Architecture:** Understand end-to-end indexing, retrieval, and generation pipelines.

### Phase 4: AI Agents & Local LLMs
- [ ] **Tools in LangChain:** Create custom tools and integrate built-in tools (DuckDuckGo Search, Shell, etc.).
- [ ] **Tool Calling:** Enable LLMs to decide when and how to invoke external functions with structured arguments.
- [ ] **AI Agents:** Build autonomous reasoning loops that plan, call tools, observe outputs, and solve multi-step tasks.
- [ ] **Local LLMs with Ollama:** Run and integrate open-source models locally on my machine without external API dependencies.

---

## 💻 Projects I Will Build
As part of this repository, I will build and document the following end-to-end applications:

1. **Conversational Terminal Chatbot:** A context-aware CLI chatbot maintaining multi-turn chat history.
2. **YouTube Video Q&A Chatbot (RAG System):** An end-to-end RAG application that fetches transcripts from any YouTube video URL, indexes them into a vector store, and answers user questions accurately.
3. **End-to-End Autonomous AI Agent:** A tool-calling agent capable of searching the web, performing calculations, and executing real-world tasks dynamically.
4. **Local LLM App with Ollama:** A privacy-focused AI utility powered completely by local open-source models.

---

## 📁 Repository Structure
*(This structure will expand as I progress through each module)*
```text
LangChain-Generative-AI/
├── 01_Models/              # OpenAI, Gemini, Anthropic & HuggingFace demos
├── 02_Prompts/             # Prompt templates & CLI chatbot
├── 03_Structured_Output/   # Pydantic schemas & output parsers
├── 04_Chains_Runnables/    # LCEL, parallel & conditional chains
├── 05_RAG_Pipeline/        # Loaders, splitters, vector stores & retrievers
├── 06_Projects/            # YouTube RAG Chatbot & AI Agents
├── .gitignore
├── requirments.txt
└── README.md
```

---

## ⚙️ How to Run Locally
1. **Clone the repository:**
   ```bash
   git clone <https://github.com/jhanishant658/Generative_Ai_Learning>
   cd <your-repo-folder>
   ```
2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   .\venv\Scripts\Activate   # On Windows
   ```
3. **Install dependencies:**
   ```bash
   pip install -r requirments.txt
   ```
4. **Set up environment variables:**
   Create a `.env` file in the root directory and add your API keys:
   ```env
   OPENAI_API_KEY="your_openai_key"
   GOOGLE_API_KEY="your_gemini_key"
   HUGGINGFACEHUB_API_TOKEN="your_hf_token"
   ```

---
*Consistent learning, one commit at a time.* ✨
