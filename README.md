# The Smart Helpdesk

## Overview
- full-stack helpdesk web app
- Clients submit tickets; AI classifies priority and suggests solutions
- Admins manage and resolve tickets

## Tech Stack
- Frontend: HTML5, CSS3, Vanilla JS
- Backend: FastAPI, SQLAlchemy, JWT
- Database: PostgreSQL
- AI: Pluggable provider (OpenAI, Oracle stub)

## Setup
- Prerequisites: Python 3.11+, Node not required, Docker for Postgres
- Start Postgres: `docker compose -f docker/postgres.yml up -d`
- Create and activate virtualenv in `smart-helpdesk/backend`
- Install: `pip install -r requirements.txt`
- Copy `.env.example` to `.env` and set values (never commit `.env`)
  - Set `DATABASE_URL`
  - Set `JWT_SECRET`
  - Set `AI_PROVIDER`
  - If `AI_PROVIDER=openai`, set `OPENAI_API_KEY`
  - Set `ADMIN_USERNAME` and `ADMIN_PASSWORD` for automatic seeding
  - Optionally set `CLIENT_USERNAME` and `CLIENT_PASSWORD` to seed a client
- Run API: `uvicorn backend.app.main:app --port 8001 --reload`
- Open:
  - Client: http://localhost:8001/
  - Login: http://localhost:8001/login
  - Admin: http://localhost:8001/admin

## Roles
- Client: login, submit tickets, view own tickets
- Admin: login, view all tickets, filter by priority/status, update status

## API
- POST /auth/login
- POST /tickets
- GET /tickets/me
- GET /tickets
- PATCH /tickets/{id}/status

## Security
- JWT-based auth
- Password hashing with bcrypt
- Input validation with Pydantic
- SQLAlchemy ORM
- CORS configured

## Notes
- AI output validated; fallback to Medium priority and default suggestion if invalid
- Admin and client credentials are provided via `.env`; do not publish secrets in source control
