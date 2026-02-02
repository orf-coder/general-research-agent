# General Research Agent

A powerful AI-powered research agent that combines web search capabilities with a Retrieval-Augmented Generation (RAG) system to provide comprehensive research reports on any topic.

## Features

- **Web Research**: Uses DuckDuckGo and Newspaper4k to search and extract information from the web
- **RAG Knowledge Base**: Maintains a local vector database (ChromaDB) for storing and retrieving documents
- **PostgreSQL + pgvector**: Supports advanced vector operations for semantic search
- **Comprehensive Reports**: Generates detailed research reports with executive summaries, analysis, and citations

## Prerequisites

- Python 3.8+
- Docker (for PostgreSQL with pgvector)
- API keys for LLM providers (Groq, DeepSeek, etc.)

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd general-research-agent
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure environment variables:
```bash
cp .env.example .env
# Edit .env and add your API keys
```

4. Set up the database:
```bash
python db_setup.py
```

## Configuration

Edit the `.env` file with your API keys:

```env
GROQ_API_KEY=your_groq_api_key_here
DEEPSEEK_API_KEY=your_deepseek_api_key_here
```

You can also configure PostgreSQL connection via environment variables:
```env
POSTGRES_USER=ai
POSTGRES_PASSWORD=ai
POSTGRES_HOST=localhost
POSTGRES_PORT=5532
```

## Usage

Run the research agent:
```bash
python main.py
```

Enter a topic when prompted, and the agent will:
1. Search for relevant information online
2. Retrieve relevant documents from the knowledge base
3. Generate a comprehensive research report

## Project Structure

```
general-research-agent/
├── agent1.py          # Main research agent definition
├── main.py            # Entry point for the application
├── rag_utils.py       # RAG utilities and vector store
├── db_setup.py        # Database setup script
├── requirements.txt   # Python dependencies
├── .env               # Environment variables (not committed)
├── .gitignore         # Git ignore rules
├── chroma_db/         # ChromaDB vector store
└── README.md          # This file
```

## Dependencies

- `agno` - AI agent framework
- `groq` - Groq API client
- `sentence-transformers` - Text embeddings
- `chromadb` - Vector database
- `pypdf` - PDF processing
- `sqlalchemy` - Database ORM
- `psycopg2` - PostgreSQL adapter

## Security Notes

- Never commit actual API keys or passwords to version control
- The `.env` file is gitignored to protect sensitive credentials
- Use environment variables for all secrets in production

## License

MIT License
