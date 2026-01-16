import os
from pathlib import Path
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
from backend.app.core.config import CORS_ALLOW_ORIGINS, ADMIN_USERNAME, ADMIN_PASSWORD, APP_ENV, CLIENT_USERNAME, CLIENT_PASSWORD
from backend.app.db.session import Base, engine, SessionLocal
from backend.app.models import User
from backend.app.api import api_router
from backend.app.services.users import get_user_by_username, create_user

app = FastAPI(title="The Smart Helpdesk")
app.add_middleware(CORSMiddleware, allow_origins=CORS_ALLOW_ORIGINS, allow_credentials=True, allow_methods=["*"], allow_headers=["*"])
app.include_router(api_router)

static_dir = Path(__file__).resolve().parent / "static"
app.mount("/static", StaticFiles(directory=str(static_dir)), name="static")

@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)
    db: Session = SessionLocal()
    try:
        u = get_user_by_username(db, ADMIN_USERNAME)
        if not u:
            if not ADMIN_PASSWORD and APP_ENV != "development":
                return
            pw = ADMIN_PASSWORD if ADMIN_PASSWORD else "admin123"
            create_user(db, ADMIN_USERNAME, pw, "admin")
        if CLIENT_USERNAME and CLIENT_PASSWORD:
            cu = get_user_by_username(db, CLIENT_USERNAME)
            if not cu:
                create_user(db, CLIENT_USERNAME, CLIENT_PASSWORD, "client")
    finally:
        db.close()

def file_response(name: str):
    return FileResponse(str(static_dir / name))

@app.get("/")
def root():
    return file_response("index.html")

@app.get("/login")
def login_page():
    return file_response("login.html")

@app.get("/admin")
def admin_page():
    return file_response("admin.html")
