# Amazon Price Comparison Agent

An AI agent that searches Amazon across multiple regions and produces price comparison reports using a multi-agent CrewAI workflow.

## Tech Stack

- **Python 3.11+**
- **CrewAI** – Multi-agent orchestration
- **LangChain** – Tool abstraction
- **SerpApi** – Amazon product search API
- **Ollama** – Local LLM (phi3)

## Prerequisites

- [SerpApi](https://serpapi.com) account (free tier: ~100 searches/month)
- [Ollama](https://ollama.ai) with `phi3` (or another model)
- Python 3.11+

## Installation

```bash
cd Amazon_products_comparasion
pip install crewai requests python-dotenv langchain "crewai[litellm]"
```

Or with a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate  # macOS/Linux
pip install crewai requests python-dotenv langchain "crewai[litellm]"
```

## Configuration

Create a `.env` file with your SerpApi key:

```
SERPAPI_API_KEY=your_serpapi_key_here
```

3. Start Ollama and pull the model:

```bash
ollama run phi3
```

## Usage

```bash
python main.py
```

When prompted, enter a product name (e.g. `wireless earbuds`, `Stanley bottle`). The crew will:

1. **Researcher** – Search Amazon (US, UK, Germany) via SerpApi  
2. **Analyst** – Compare prices and produce a recommendation report  

Output is printed to the terminal.

## Project Structure

```
Amazon_products_comparasion/
├── main.py              # Entry point, crew orchestration
├── agents.py            # Researcher & analyst agent definitions
├── tasks.py             # Search & compare tasks
├── tools/
│   └── amazon_search_tools.py   # SerpApi integration
├── .env                 # API keys (create from .env.example)
└── README.md
```

## How It Works

- **Product Researcher** – Calls the `search_amazon` tool per region; returns product titles and prices.
- **Price Analyst** – Receives search results via task context; compares and recommends the best value.
- **SerpApi** – Provides Amazon product data; each region (amazon.com, amazon.co.uk, amazon.de) uses one search call.
