# NEXA Social OS

A category-driven social network with user-controlled feeds and a responsible creator economy.

This repository contains the first runnable foundation: a Next.js social-feed prototype, a FastAPI API, PostgreSQL/Redis development services, product/architecture documentation, and an internal-credit ledger foundation.

## Current status

This is an early MVP scaffold, not a production-ready social network. The frontend currently uses local demo data. The API supports basic public-feed reads, post creation (with a supplied author ID), health checks and wallet reads. Authentication, authorization, real media storage, real-time messaging, moderation workflows, payment processing and reward issuance are not implemented yet.

## Quick start with Docker

    cp .env.example .env
    docker compose up --build

- Web: http://localhost:3000
- API docs: http://localhost:8000/docs
- Health: http://localhost:8000/health

## Local development

API:

    python -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    uvicorn backend.app.main:app --reload

Web:

    cd frontend
    npm install
    npm run dev

## Project layout

- backend/ — FastAPI API, SQLAlchemy models and ledger primitives
- frontend/ — Next.js responsive social-feed prototype
- docs/ — PRD, architecture, roadmap and token-economy rules

## Economy safeguards

- NXT is an internal utility-credit prototype, not a cryptocurrency.
- No cash-out, public exchange, peer-to-peer trading or blockchain is enabled.
- Raw likes/follows/views do not automatically earn spendable credits.
- Ledger changes must be server-side, atomic, idempotent and auditable.
- Future redeemable or transferable value requires jurisdiction-specific legal and compliance review.

## Next priorities

1. Add Alembic migrations, auth and authorization.
2. Connect the web app to the API and replace demo data.
3. Add category preferences and Following/Latest/For You feed semantics.
4. Add comments, reactions, follows, reports and moderation.
5. Implement reward policy, pending rewards, fraud controls and ledger tests.
6. Add media storage and background processing.

See docs/ROADMAP.md, docs/ARCHITECTURE.md, docs/PRODUCT_REQUIREMENTS.md and docs/TOKEN_ECONOMY.md.
