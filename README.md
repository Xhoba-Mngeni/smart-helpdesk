# Smart Helpdesk

AI-Assisted Helpdesk & Ticketing System

---

##  Overview

Smart Helpdesk is a full-stack ticketing application that allows users to submit support requests and receive intelligent AI-assisted suggestions. Built with **Python** and **FastAPI** on the backend, and designed to integrate with modern frontend tools.

This is a real-world project demonstrating:
✔ Authentication + role-based access  
✔ REST API design  
✔ Database modeling with PostgreSQL  
✔ AI classification & assistance via OpenAI-style interface  
✔ Modular, clean backend architecture  

---

## Features

### AI Assistance
- Automatic ticket classification (Low / Medium / High)
- Intelligent suggestion of first steps

### User Roles
- **Client** — create & track tickets
- **Admin** — manage, update, resolve tickets

### Ticket Lifecycle
- Create tickets with relevant info
- Update status
- Automatic priority evaluation

---

## Tech Stack

| Layer | Technology |
|-------|------------|
| Backend | FastAPI |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Auth | JWT (JSON Web Tokens) |
| AI | Pluggable AI provider (OpenAI, Oracle etc.) |
| Deployment | Coming soon |

---

## Project Structure

```
smart-helpdesk/
├── backend/                  # Python API
│   ├── app/
│   │   ├── ai/               # AI abstraction layer
│   │   ├── api/              # API routes
│   │   ├── core/             # Configuration
│   │   ├── db/               # Database setup
│   │   ├── models/           # SQLAlchemy models
│   │   ├── schemas/          # Pydantic schemas
│   │   ├── services/         # Business logic
│   │   └── static/           # Static admin UI
│   └── requirements.txt
├── docker/                   # Docker configs
├── .gitignore
└── README.md
```

---

## Getting Started

### Prerequisites

✔ Python 3.10+  
✔ PostgreSQL  
✔ Git  
✔ Optional: Docker

---

### Clone

```bash
git clone https://github.com/Xhoba-Mngeni/smart-helpdesk.git
cd smart-helpdesk/backend
```

---

### Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows PowerShell
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

### Environment Variables

Copy:

```bash
cp .env.example .env
```

Then edit `.env` with your own secrets:
```
DATABASE_URL=postgresql://USER:PASSWORD@HOST:PORT/DB
AI_PROVIDER=openai
OPENAI_API_KEY=your_key
```

---

### Run

```bash
uvicorn app.main:app --reload
```

---

## API Endpoints

| Method | Route | Description |
|--------|-------|-------------|
| POST   | /auth/signup | Create a user |
| POST   | /auth/login  | Login |
| GET    | /tickets     | List tickets |
| POST   | /tickets     | Create ticket |
| PATCH  | /tickets/:id | Update ticket |

---

## Author 

Xhoba Bukho Mngeni

---
