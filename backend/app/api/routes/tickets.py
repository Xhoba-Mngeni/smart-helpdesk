from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from uuid import UUID
from backend.app.schemas.ticket import TicketCreate, TicketOut, StatusUpdate
from backend.app.services.security import get_db, get_current_user, require_admin
from backend.app.models.ticket import Ticket
from backend.app.ai.factory import get_ai_provider

router = APIRouter()

@router.post("", response_model=TicketOut)
def create_ticket(payload: TicketCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    provider = get_ai_provider()
    analysis = provider.analyze_ticket(payload.title + "\n" + payload.description)
    pr = analysis.get("priority")
    sg = analysis.get("suggestion")
    if pr not in {"High", "Medium", "Low"} or not isinstance(sg, str) or not sg:
        pr = "Medium"
        sg = "No automated suggestion available"
    t = Ticket(user_id=user.id, title=payload.title, description=payload.description, priority=pr, ai_suggestion=sg, status="Open")
    db.add(t)
    db.commit()
    db.refresh(t)
    return t

@router.get("/me", response_model=list[TicketOut])
def my_tickets(db: Session = Depends(get_db), user=Depends(get_current_user)):
    q = db.query(Ticket).filter(Ticket.user_id == user.id).order_by(Ticket.created_at.desc()).all()
    return q

@router.get("", response_model=list[TicketOut])
def list_tickets(db: Session = Depends(get_db), admin=Depends(require_admin), priority: str | None = Query(default=None), status: str | None = Query(default=None)):
    q = db.query(Ticket)
    if priority:
        if priority not in {"High", "Medium", "Low"}:
            raise HTTPException(status_code=400)
        q = q.filter(Ticket.priority == priority)
    if status:
        if status not in {"Open", "In Progress", "Resolved"}:
            raise HTTPException(status_code=400)
        q = q.filter(Ticket.status == status)
    return q.order_by(Ticket.created_at.desc()).all()

@router.patch("/{ticket_id}/status", response_model=TicketOut)
def update_status(ticket_id: UUID, payload: StatusUpdate, db: Session = Depends(get_db), admin=Depends(require_admin)):
    if payload.status not in {"Open", "In Progress", "Resolved"}:
        raise HTTPException(status_code=400)
    t = db.query(Ticket).filter(Ticket.id == ticket_id).first()
    if not t:
        raise HTTPException(status_code=404)
    t.status = payload.status
    db.commit()
    db.refresh(t)
    return t
