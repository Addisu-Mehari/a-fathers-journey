# A Father's Journey
### እንቁላል ቀስ በቀስ — An Egg Can Walk, One Step at a Time

## Project Overview

*A Father's Journey* is a short AI-assisted film based on my personal experience growing up without my father, reconnecting with him near the end of his life, and carrying forward the life lesson he shared with me.

His advice was:

**"እንቁላል ቀስ በቀስ በእግር ይሄዳል"**

"An egg can walk, one step at a time."

This lesson about patience and gradual progress continues to inspire my personal and professional journey, including my ambition to become an AI Engineer.

## Project Objectives

- Tell a meaningful personal story through AI-assisted filmmaking.
- Build a reproducible Python-based creative pipeline.
- Explore AI-generated visual content and synthetic speech.
- Demonstrate responsible and transparent use of AI.
- Develop practical Python and AI engineering skills.

## Film Specifications

| Feature | Description |
|---|---|
| Title | A Father's Journey |
| Language | Amharic narration |
| Subtitles | English |
| Duration | Approximately 82 seconds |
| Formats | Horizontal 16:9 and vertical 9:16 |
| Visuals | AI-generated illustrations |
| Narration | AI-generated synthetic voice |
| Video editing | FFmpeg |
| Pipeline | Python |

## Technology Stack

- Python
- Google Gemini API
- Cloudflare Workers AI
- FFmpeg
- JSON and JSON Schema
- Git and GitHub

## Project Structure

```text
fathers-journey/
├── config/
├── data/
│   └── cache/
├── docs/
│   ├── ARCHITECTURE.md
│   ├── DESIGN.md
│   ├── ETHICS.md
│   ├── EXPERIMENTS.md
│   ├── FAILURES.md
│   ├── COSTS.md
│   └── TESTING_REPORT.md
├── outputs/
│   ├── audio/
│   ├── final/
│   ├── keyframes/
│   └── videos/
├── pipeline/
├── schema/
├── tests/
├── .env.example
├── .gitignore
├── main.py
├── storyboard.json
└── README.md
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd fathers-journey
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API credentials

Create a `.env` file using `.env.example` as a template.

Add the required Gemini and Cloudflare credentials.

Never publish API keys.

### 5. Run the pipeline

```bash
python main.py
```

Individual modules can be executed using:

```bash
python -m pipeline.module_name
```

## Responsible AI Disclosure

This film uses AI-generated visuals and synthetic Amharic narration.

The narration does not imitate or reconstruct my father's actual voice. The visuals are illustrative rather than historical photographs.

The story is based on my lived experience and personal recollections.

See [ETHICS.md](docs/ETHICS.md) for further details.

## Project Documentation

- [Architecture](docs/ARCHITECTURE.md)
- [Creative Design](docs/DESIGN.md)
- [Ethics and Consent](docs/ETHICS.md)
- [Experiments](docs/EXPERIMENTS.md)
- [Failures and Lessons](docs/FAILURES.md)
- [Cost Report](docs/COSTS.md)
- [Audience Testing](docs/TESTING_REPORT.md)

## Author

Created as a personal learning project exploring Python, artificial intelligence, and creative storytelling.

**Core lesson: Progress does not need to be fast. It needs to be consistent.**