# AI Agent Assistant - PT Mayora Indah Tbk

## Deskripsi Proyek
Proto type AI Agent Assistant untuk membantu kepala cabang dan PIC dalam memahami:
1. Workflow pekerjaan secara fisik
2. Sistem operasional yang digunakan
3. SOP dan standar keputusan bisnis

## Struktur Proyek

```
ai-agent-prototype/
├── backend/                 # API Backend
├── frontend/                # Web Interface (LocalHost)
├── training-modules/        # Database Modul Training
├── ai-engine/               # AI Engine & LLM Integration
├── cli-integration/         # Blackbox CLI Integration
├── docker-compose.yml       # Container Orchestration
└── docs/                    # Dokumentasi
```

## Quick Start

### Prerequisites
- Docker & Docker Compose
- Node.js 18+
- Python 3.10+
- Blackbox CLI

### Installation & Running

```bash
# 1. Clone repository
git clone https://github.com/rakhmat4/ELITE.git
cd ELITE/ai-agent-prototype

# 2. Setup environment
cp .env.example .env

# 3. Run with Docker Compose
docker-compose up -d

# 4. Access WebApp
# Open browser: http://localhost:3000

# 5. CLI Integration (Blackbox)
blackbox init
blackbox run --config ./cli-integration/config.yml
```

## Fitur Utama

### 1. Knowledge Base Management
- Upload dan management modul training
- Struktur hirarki SOP cabang
- Versioning dokumentasi

### 2. AI Assistant
- Semantic search untuk modul training
- Context-aware responses
- Multi-language support (Indonesian)

### 3. Web Interface
- Dashboard untuk kepala cabang
- Interactive Q&A dengan AI
- Search modul training
- Reporting & Analytics

### 4. CLI Integration
- Command-line interface untuk Blackbox
- Batch processing
- Scheduled tasks

## API Endpoints

```
GET    /api/v1/modules             - List semua modul training
GET    /api/v1/modules/:id         - Detail modul
POST   /api/v1/modules             - Upload modul baru
POST   /api/v1/chat                - Chat dengan AI
GET    /api/v1/sop                 - List SOP
POST   /api/v1/search              - Semantic search
```

## Technology Stack

### Backend
- **Framework**: FastAPI (Python)
- **Database**: PostgreSQL + Vector DB (Pinecone/Weaviate)
- **LLM**: OpenAI GPT-4 / Local LLM
- **Search**: Elasticsearch / FAISS

### Frontend
- **Framework**: React 18
- **UI**: Tailwind CSS + shadcn/ui
- **State**: Zustand
- **HTTP**: Axios

### Infrastructure
- **Containerization**: Docker
- **Orchestration**: Docker Compose
- **CLI**: Click (Python) / Commander.js

## Environment Setup

Baca file `.env.example` untuk konfigurasi lengkap.

## License
PT Mayora Indah Tbk © 2024
