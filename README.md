# SalesIQ

SalesIQ is an agentic, ontology-driven AI platform to automate and modernize enterprise sales workflows. It fuses multi-agent orchestration, knowledge graph, and CRM integration to accelerate lead-to-deal velocity, ensure compliance, and empower human-in-the-loop control.

## Features
- Automated lead capture, qualification, and outreach
- Proposal generation with ROI modeling
- Compliance and PII checks
- Exception and incident management
- Human-in-the-loop review and override
- Multi-tenant, RBAC-secured architecture
- Neo4j property graph for golden record and audit
- Next.js frontend for modern, responsive UI
- FastAPI backend for agent orchestration and API

## Getting Started

### Prerequisites
- Python 3.10+
- Node.js 18+
- Neo4j 5.x (cloud or local)
- PostgreSQL (for user/auth if needed)

### Backend Setup
```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env # Edit with your secrets
uvicorn app.main:app --reload
```

### Frontend Setup
```bash
cd frontend
npm install
npm run dev
```

### Running Tests
- Backend: `pytest`
- Frontend: `npm run test`

### Environment Variables
See `.env.example` in backend for required settings (Neo4j, JWT secret, etc).

## Project Structure
- `backend/` — FastAPI app, agent logic, DB integration
- `frontend/` — Next.js UI
- `tests/` — Pytest test cases for backend

## License
MIT
