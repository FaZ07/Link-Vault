# 🔖 LinkVault

A smart bookmark manager that uses **semantic search** to find your saved links — even when you don't remember the exact title or URL.

Paste a URL → it auto-fetches the title and description → ask for it later in plain English.

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-009688?style=flat&logo=fastapi&logoColor=white)
![License](https://img.shields.io/badge/license-MIT-green?style=flat)

## Features

- **Auto-fetch metadata** — saves title, description, and favicon from any URL
- **Semantic search** — find links by meaning, not just keywords (`"that article about docker networking"` actually works)
- **Tag support** — organize links with comma-separated tags
- **Zero API keys** — runs fully offline using `sentence-transformers`
- **Persistent storage** — SQLite database, no setup needed

## Tech Stack

| Layer | Tech |
|---|---|
| Backend | FastAPI + SQLAlchemy + SQLite |
| Embeddings | `sentence-transformers` (`all-MiniLM-L6-v2`) |
| Scraping | `requests` + `BeautifulSoup4` |
| Frontend | Vanilla HTML / CSS / JS |

## Getting Started

```bash
git clone https://github.com/yourusername/linkvault
cd linkvault

pip install -r requirements.txt

python app.py
```

Open [http://localhost:8000](http://localhost:8000)

> The embedding model (~80 MB) downloads automatically on first run.

## How Semantic Search Works

When you save a link, LinkVault encodes its title + description into a 384-dimension vector using a local sentence transformer model. On search, your query is encoded the same way and ranked by cosine similarity — so searching `"machine learning optimization"` will surface articles about gradient descent, Adam optimizer, etc., even if those words aren't in the title.

## Project Structure

```
linkvault/
├── app.py          # FastAPI routes
├── models.py       # SQLAlchemy models + DB setup
├── scraper.py      # URL metadata fetcher
├── search.py       # Embedding + cosine similarity
├── static/
│   └── index.html  # Single-page frontend
└── requirements.txt
```

## License

MIT
