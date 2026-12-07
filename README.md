[![CodeLens CI](https://github.com/Muhammadsiddiqui07/Code_Lense/actions/workflows/ci.yml/badge.svg)](https://github.com/Muhammadsiddiqui07/Code_Lense/actions/workflows/ci.yml)

# CodeLens

Chat with any public GitHub repository using RAG. Paste a repo URL, index the codebase, and ask questions about architecture, tech stack, or folder structure with file and line-number citations.

![CodeLens chat screenshot](screenshots/image.png)

## Features

- Index public GitHub repos with live status (`ingesting`, `ready`, `failed`)
- Source-backed answers with file paths and line numbers
- Repo file-tree awareness for structure questions
- Per-repo chat history stored in MongoDB
- Fast LLM responses powered by Groq

## Architecture

```mermaid
flowchart LR
    U[Browser] --> N[Next.js UI + API]
    N --> M[(MongoDB)]
    N --> P[FastAPI RAG]
    P --> C[(ChromaDB)]
    P --> G[Groq LLM]
    P --> GH[GitHub]
```

### Required Dapendencies For Run Locally
Prerequisites
Node.js 20+ & Python 3.12+
Git & MongoDB (local or Atlas)
Groq API key (console.groq.com)

### Clone The Project 
git clone [https://github.com/Muhammadsiddiqui07/Code_Lense.git](https://github.com/Muhammadsiddiqui07/Code_Lense.git)
cd Code_Lense/python-services
python -m venv venv
# Windows: venv\Scripts\activate | Linux/macOS: source venv/bin/activate
pip install -r requirements.txt


