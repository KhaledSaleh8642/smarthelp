
# SmartHelp AI-Powered IT Support Assistant

## Overview

SmartHelp is an AI-powered IT support assistant designed to answer technical questions using a knowledge base of technical documentation.

The project aims to implement Retrieval-Augmented Generation (RAG) to retrieve relevant information from documents and generate context-aware answers with source references.

Its main objective is to reduce repetitive IT support tasks and help users resolve common technical problems efficiently.

## Project Goals

- Provide intelligent answers to IT support questions.
- Process and organize technical documentation.
- Implement semantic search using vector embeddings.
- Generate context-aware responses with source references.
- Reduce repetitive IT support tasks.
- Build a maintainable, testable and extensible backend architecture.

## Technology Stack

| Technology | Purpose | Status |
|------------|---------|--------|
| Python | Programming language | Configured |
| FastAPI | REST API development | Installed |
| Uvicorn | ASGI server | Installed |
| Pytest | Automated testing | Installed |
| PostgreSQL | Database | Planned |
| pgvector | Vector storage and similarity search | Planned |
| LLM | AI-powered answer generation | Planned |
| Docker | Containerization | Planned |
| GitHub Actions | Continuous integration | Planned |
| Streamlit | User interface | Planned |

## Project Structure

```text
smarthelp/
├── app/
│   └── __init__.py
├── tests/
│   └── .gitkeep
├── .gitignore
├── pyproject.toml
├── README.md
└── LICENSE
```

## Getting Started

### Prerequisites

- Python 3.13 or 3.14
- Git

### Clone the Repository

```bash
git clone https://github.com/KhaledSaleh8642/smarthelp.git
cd smarthelp
```

### Create a Virtual Environment

```bash
python -m venv .venv
```

### Activate the Virtual Environment

Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux / macOS:

```bash
source .venv/bin/activate
```

### Install Dependencies

```bash
python -m pip install -e ".[dev]"
```

### Verify the Installation

```bash
python -m pip check
python -m pytest --version
```

## Development Roadmap

- [x] Repository initialization
- [x] Python development environment
- [x] Initial project structure
- [x] Dependency management
- [ ] FastAPI backend implementation
- [ ] Database integration
- [ ] Document ingestion and processing
- [ ] Embeddings and semantic search
- [ ] RAG pipeline and LLM integration
- [ ] Automated testing and evaluation
- [ ] Docker and CI/CD
- [ ] User interface

## Development Status

SmartHelp is currently in the early stages of development. The initial project structure and development environment have been established. Application functionality will be implemented incrementally.

## Author

Khaled Saleh

Applied Computer Science Student — Hochschule Kaiserslautern

## License

See the [LICENSE](LICENSE) file for details.
