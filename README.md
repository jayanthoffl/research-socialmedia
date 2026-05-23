<div align="center">

<br />

```
██████╗ ███████╗███████╗███████╗ █████╗ ██████╗  ██████╗██╗  ██╗
██╔══██╗██╔════╝██╔════╝██╔════╝██╔══██╗██╔══██╗██╔════╝██║  ██║
██████╔╝█████╗  ███████╗█████╗  ███████║██████╔╝██║     ███████║
██╔══██╗██╔══╝  ╚════██║██╔══╝  ██╔══██║██╔══██╗██║     ██╔══██║
██║  ██║███████╗███████║███████╗██║  ██║██║  ██║╚██████╗██║  ██║
╚═╝  ╚═╝╚══════╝╚══════╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝

   ██████╗ ██████╗ ███╗   ███╗███╗   ███╗ ██████╗ ███╗   ██╗███████╗
  ██╔════╝██╔═══██╗████╗ ████║████╗ ████║██╔═══██╗████╗  ██║██╔════╝
  ██║     ██║   ██║██╔████╔██║██╔████╔██║██║   ██║██╔██╗ ██║███████╗
  ██║     ██║   ██║██║╚██╔╝██║██║╚██╔╝██║██║   ██║██║╚██╗██║╚════██║
  ╚██████╗╚██████╔╝██║ ╚═╝ ██║██║ ╚═╝ ██║╚██████╔╝██║ ╚████║███████║
   ╚═════╝ ╚═════╝ ╚═╝     ╚═╝╚═╝     ╚═╝ ╚═════╝ ╚═╝  ╚═══╝╚══════╝
```

**The trusted, curated professional network for researchers.**

*LinkedIn meets arXiv, Mendeley, and a trusted academic commons — built around credibility, discovery, and real research progress, not vanity metrics.*

<br />

![Status](https://img.shields.io/badge/Status-In%20Development-yellow?style=for-the-badge)
![Stack](https://img.shields.io/badge/Stack-FastAPI%20%7C%20Next.js%20%7C%20pgvector-blueviolet?style=for-the-badge)
![Auth](https://img.shields.io/badge/Auth-ORCID%20OAuth2-green?style=for-the-badge)
![DB](https://img.shields.io/badge/Database-PostgreSQL%20%2B%20pgvector-blue?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-lightgrey?style=for-the-badge)

</div>

---

## 🔭 Vision

> *"A place where a PhD student, professor, industry scientist, policy researcher, or independent scholar can build a verified identity, discover meaningful work, meet the right collaborators, and follow research conversations — without the noise of generic social media."*

**Research Commons** addresses the fragmentation problem that every researcher faces today. Your identity is on ORCID. Your papers are on ResearchGate. Your discussions are on Twitter. Your jobs are on LinkedIn. Your literature is in Mendeley. Your grants are in spreadsheets.

We are building the layer that connects all of this. One platform. Four core questions answered clearly:

| Question | What we solve |
|---|---|
| **Who is this person?** | Verified researcher identity via ORCID, with institution-aware trust scores |
| **What are they working on?** | Living research portfolios: papers, datasets, current projects, open questions |
| **What work deserves my attention?** | A curated, semantic, AI-powered feed — not an engagement-optimized timeline |
| **Who should I collaborate with?** | An active collaboration marketplace matched by expertise, methods, and goals |

---

## 🏗️ Architecture

```
research-commons/
├── 📦 backend/                  # FastAPI — Knowledge Graph Engine
│   ├── app/
│   │   ├── main.py              # API routes: auth, feed, semantic search
│   │   ├── db/
│   │   │   └── database.py      # SQLAlchemy + PostgreSQL connection
│   │   ├── models/
│   │   │   └── models.py        # ORM: Users, Works, Authorships, Opportunities
│   │   └── services/
│   │       └── arxiv_bot.py     # ArXiv ingestion + PDF extraction + embedding
│   └── schema.sql               # PostgreSQL schema with pgvector extension
│
├── 🌐 frontend/                 # Next.js 16 — Research Interface
│   └── app/
│       ├── page.tsx             # Landing page & ORCID login
│       ├── layout.tsx           # Root layout
│       └── feed/
│           └── page.tsx         # Curated discovery feed + semantic search UI
│
└── 🐳 docker-compose.yml        # PostgreSQL + pgvector database service
```

### System Design

```
                        ┌─────────────────────────┐
                        │   ORCID Identity Layer  │
                        │   (OAuth2 / Verified ID) │
                        └────────────┬────────────┘
                                     │
                     ┌───────────────▼───────────────┐
                     │       Next.js Frontend         │
                     │   (Port 3000)                  │
                     │  • Landing & ORCID Login       │
                     │  • Curated Discovery Feed      │
                     │  • Semantic Search UI          │
                     └───────────────┬───────────────┘
                                     │ REST API
                     ┌───────────────▼───────────────┐
                     │       FastAPI Backend           │
                     │   (Port 8000)                  │
                     │  • /auth/orcid  — OAuth flow   │
                     │  • /api/feed   — Latest papers │
                     │  • /api/search — Vector search │
                     └───────────────┬───────────────┘
                                     │
              ┌──────────────────────▼──────────────────────┐
              │          PostgreSQL + pgvector               │
              │             (Port 5432)                      │
              │                                              │
              │  users          works           opportunities│
              │  ┌──────────┐  ┌────────────┐  ┌──────────┐ │
              │  │ orcid_id │  │ doi        │  │ type     │ │
              │  │ trust_   │  │ abstract   │  │ vector   │ │
              │  │  score   │  │ embedding  │  │ (384d)   │ │
              │  │ career_  │  │ vector(384)│  │          │ │
              │  │  stage   │  └────────────┘  └──────────┘ │
              │  └──────────┘                               │
              │                                              │
              │  ▸ 384-dimensional semantic embeddings       │
              │  ▸ Cosine distance search (all-MiniLM-L6-v2) │
              └──────────────────────────────────────────────┘
                                     ▲
              ┌──────────────────────┴──────────────────────┐
              │            ArXiv Ingestion Bot               │
              │                                              │
              │  1. Fetch latest cs.LG + quant-ph papers     │
              │  2. Download and parse full PDFs             │
              │  3. Encode abstracts → 384d vector           │
              │  4. Store in Knowledge Graph                 │
              └──────────────────────────────────────────────┘
```

---

## ✨ Features

### Implemented ✅

| Feature | Technology | Route / Component |
|---|---|---|
| ORCID OAuth2 Login | FastAPI + ORCID | `GET /auth/orcid` |
| Auth Callback & User Creation | FastAPI + SQLAlchemy | `GET /auth/callback` |
| Verified User Profiles | PostgreSQL `users` table | Trust score, ORCID ID, career stage |
| ArXiv Paper Ingestion | `arxiv` + `pypdf` library | `services/arxiv_bot.py` |
| PDF Full-Text Extraction | PyPDF | Multi-page text extraction |
| Semantic Embedding | `all-MiniLM-L6-v2` (384d) | Stored in `vector(384)` column |
| Curated Feed API | FastAPI | `GET /api/feed` |
| Semantic Search API | pgvector cosine distance | `GET /api/search?q=...` |
| Discovery Feed UI | Next.js 16 | `/feed` page |
| Health Check | FastAPI | `GET /health` |

### Roadmap 🚧

- **Research Communities** — Topic groups, method circles, private lab spaces
- **Collaboration Marketplace** — Active matching by expertise, methods, and availability
- **Living Portfolio** — Narrative view of a researcher's work and themes over time
- **Scholarly Discussion Layer** — Threaded comments, paper annotations, mini-reviews
- **Career & Opportunity Hub** — Jobs, postdocs, grants, speaking invitations
- **Trust & Reputation Engine** — Earned from peer endorsements, reviewing, replication
- **Cross-disciplinary Feed** — Adjacent-field recommendations using vector similarity
- **Institutional Integration** — University/lab pages with verified member lists

---

## 🚀 Getting Started

### Prerequisites

- [Docker Desktop](https://www.docker.com/products/docker-desktop/) (for the PostgreSQL database)
- [Python 3.10+](https://www.python.org/downloads/)
- [Node.js 18+](https://nodejs.org/) (for the frontend)

### 1. Start the Database

```bash
# From the project root — spins up PostgreSQL with pgvector
docker compose up -d
```

Verify the database is healthy:
```bash
docker ps
# You should see: commons_db running on 0.0.0.0:5432
```

### 2. Start the Backend

```bash
cd backend

# Create and activate a virtual environment
python -m venv venv
.\venv\Scripts\activate        # Windows
# source venv/bin/activate     # macOS/Linux

# Install dependencies
pip install fastapi uvicorn sqlalchemy psycopg2-binary pgvector sentence-transformers arxiv pypdf

# Start the API server
uvicorn app.main:app --reload --port 8000
```

The API will be live at **http://localhost:8000**

> **Note:** On first run, the `SentenceTransformer` model (`all-MiniLM-L6-v2`, ~80 MB) will be downloaded automatically. This only happens once.

### 3. Seed the Knowledge Graph

In a separate terminal (with the venv activated):

```bash
cd backend
python -m app.services.arxiv_bot
```

This will:
1. Fetch the 5 latest Machine Learning and Quantum Physics papers from ArXiv
2. Download and parse their full PDFs
3. Generate 384-dimensional semantic embeddings for each abstract
4. Store everything in the local PostgreSQL Knowledge Graph

### 4. Start the Frontend

```bash
cd frontend
npm install
npm run dev
```

The app will be live at **http://localhost:3000**

---

## 🔌 API Reference

Base URL: `http://localhost:8000`

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | Health ping — confirms API is running |
| `GET` | `/health` | Checks database connectivity |
| `GET` | `/auth/orcid` | Initiates ORCID OAuth2 login flow |
| `GET` | `/auth/callback` | Handles OAuth callback, creates user |
| `GET` | `/api/feed` | Returns the 10 most recent indexed papers |
| `GET` | `/api/search?q={query}` | Performs semantic vector search |

### Semantic Search Example

```bash
# Find papers about quantum error correction
curl "http://localhost:8000/api/search?q=quantum%20error%20correction%20fault%20tolerant"

# Find papers about LLM hallucination
curl "http://localhost:8000/api/search?q=language%20model%20hallucination%20factuality"
```

The search uses **cosine distance** over 384-dimensional embeddings — meaning it finds papers that are *semantically similar* to your query, not just keyword matches. You can search with a concept, a problem description, or even a full sentence.

### Interactive API Docs

FastAPI automatically generates docs:
- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

---

## 🗄️ Database Schema

The schema is organized into four conceptual zones, matching the four pillars of the platform:

```sql
-- Zone A: Verified Identity & Reputation
users           (id, orcid_id, full_name, affiliation, career_stage, trust_score)
expertise_tags  (id, tag_name)
user_expertise  (user_id, tag_id, endorsements)

-- Zone B: The Living Portfolio
works           (id, doi, title, abstract, abstract_embedding vector(384), work_type, published_date)
authorships     (user_id, work_id, is_corresponding)

-- Zone D: Collaboration Marketplace
opportunities   (id, author_id, title, description, opportunity_type, requirement_embedding vector(384))
```

> **Why pgvector?** Both `works.abstract_embedding` and `opportunities.requirement_embedding` are stored as 384-dimensional vectors. This enables the platform to match researchers to opportunities not by keyword, but by the *mathematical similarity* of their bodies of work to what a collaboration is looking for.

---

## 🧩 Product Vision — The Four Pillars

### 🪪 1. Verified Identity
A researcher profile built on ORCID-authenticated identity. Not just a list of papers — a full picture of who someone is: their methods, questions, career stage, affiliations, and contributions beyond publications (reviewing, mentoring, replication, open resources).

### 📰 2. Curated Discovery Feed
Not a social timeline. A research-grade feed filtered by topics, methods, trusted collaborators, and quality signals (open data, code availability, replication, peer commentary). The ArXiv bot powers this today; it will expand to Semantic Scholar, PubMed, and more.

### 🤝 3. Collaboration Marketplace
Active, intent-based matching. Not passive browsing. Researchers post specific needs ("I need a Bayesian statistician for a clinical trial," "We have sequencing data and need a bioinformatician") and the platform matches against verified expertise portfolios using vector similarity.

### 🎯 4. Career & Opportunity Hub
Postdocs, faculty openings, grants, fellowships, reviewer invitations, conference calls, and industry consulting — all surfaced based on actual expertise, not generic job boards.

---

## 👥 Who This Is For

| User | Core need |
|---|---|
| **PhD Students & Early-Career Researchers** | Visibility, mentorship, collaboration, relevant literature |
| **Principal Investigators** | Lab recruitment, grant collaborators, reputation management |
| **Industry R&D Scientists** | Expert discovery, applied collaboration, talent pipeline |
| **Independent Scholars** | Credibility without institutional affiliation |
| **Institutions & Publishers** | Verified researcher records, community showcasing |

---

## 🧠 What Makes This Different

| Platform | What they do well | What's missing |
|---|---|---|
| **ORCID** | Trusted identity infrastructure | Not a discovery or networking tool |
| **ResearchGate** | Professional network, Q&A, paper sharing | Noisy feed, weak curation, no semantic search |
| **Semantic Scholar** | AI-powered paper discovery | No professional identity or collaboration layer |
| **LinkedIn** | Professional network, opportunities | Not research-aware, zero academic trust signals |
| **Mendeley** | Reference management, groups | Passive; no active collaboration or reputation |
| **Research Commons** | **All four combined, with curation as the core principle** | — |

---

## 🛠️ Tech Stack

| Layer | Technology | Why |
|---|---|---|
| **Frontend** | Next.js 16, TypeScript, Tailwind CSS | Server-side rendering for SEO; fast, type-safe |
| **Backend** | FastAPI (Python) | Async, auto-documented, perfect for ML-adjacent APIs |
| **Database** | PostgreSQL 16 + pgvector | Relational integrity + native vector similarity search |
| **Embeddings** | `all-MiniLM-L6-v2` (SentenceTransformers) | 384d, fast, runs locally, no API cost |
| **Auth** | ORCID OAuth2 | The gold standard for verified academic identity |
| **ArXiv Ingestion** | `arxiv` Python library + `pypdf` | Fetches and parses full-text PDFs, not just abstracts |
| **Containerization** | Docker Compose | One-command database setup |

---

## 🌱 Launch Strategy

Rather than trying to serve all of academia at once, the launch is focused:

1. **Start narrow** — Two anchor communities (e.g., AI/ML + Life Sciences)
2. **Lead with identity + feed** — Verified profiles and curated discovery from day one
3. **Partner with institutions** — Bring in universities, societies, and conferences as anchors
4. **Expand after density** — Communities, opportunities, and discussion layer once the first network is active

Network effects are stronger when a community feels immediately relevant.

---

## 💼 Business Model

The platform is **free at its core** — scholarly participation should never be paywalled.

| Tier | Who pays | What they get |
|---|---|---|
| **Free** | Individual researchers | Full identity, discovery, feed, communities |
| **Lab / Group** | PIs, research groups | Enhanced portfolio, collaboration tools |
| **Institutional** | Universities, publishers | Verified pages, researcher analytics, discovery |
| **Recruiter / Funder** | Industry, grant agencies | Expert search, opportunity targeting |
| **Premium feeds** | Publishers, societies | Sponsored, labeled research collections |

---

## 🤝 Contributing

This is an early-stage project. Contributions, feedback, and collaboration are welcome.

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature-name`
3. Commit your changes: `git commit -m 'feat: add your feature'`
4. Push and open a Pull Request

---

## 📄 License

MIT License — see `LICENSE` for details.

---

<div align="center">

**Built with the belief that the research community deserves better infrastructure.**

*Not another profile page. A trusted, curated commons.*

</div>
