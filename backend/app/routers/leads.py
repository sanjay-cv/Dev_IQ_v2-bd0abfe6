from fastapi import APIRouter, HTTPException, Depends, Query
from typing import List, Optional
from datetime import datetime
from app.models import Lead, LeadCreate
from app.db import get_db
from app.auth import get_current_user
import uuid

router = APIRouter()

@router.get("", response_model=List[Lead])
def list_leads(
    status: Optional[str] = Query(None),
    accountId: Optional[str] = Query(None),
    createdAt: Optional[str] = Query(None),
    user=Depends(get_current_user)
):
    session = get_db()
    cypher = "MATCH (l:Lead)"
    filters = []
    params = {}
    if status:
        filters.append("l.status = $status")
        params["status"] = status
    if accountId:
        filters.append("l.accountId = $accountId")
        params["accountId"] = accountId
    if createdAt:
        filters.append("l.createdAt >= datetime($createdAt)")
        params["createdAt"] = createdAt
    if filters:
        cypher += " WHERE " + " AND ".join(filters)
    cypher += " RETURN l ORDER BY l.createdAt DESC LIMIT 100"
    result = session.run(cypher, **params)
    leads = []
    for record in result:
        l = record["l"]
        leads.append(Lead(
            leadId=l["leadId"],
            source=l.get("source", "unknown"),
            accountId=l.get("accountId", ""),
            contact=l.get("contact", {}),
            data=l.get("data", {}),
            attachments=l.get("attachments", []),
            status=l.get("status", "Pending"),
            createdAt=l.get("createdAt"),
            dataEntryError=l.get("dataEntryError", False)
        ))
    return leads

@router.post("", response_model=Lead)
def create_lead(lead: LeadCreate, user=Depends(get_current_user)):
    session = get_db()
    # Validate email
    email = lead.contact.get("email")
    if not email or "@" not in email:
        raise HTTPException(400, detail="Email required and must be valid")
    # Deduplication
    cypher = "MATCH (l:Lead) WHERE l.contact.email = $email RETURN l LIMIT 1"
    if session.run(cypher, email=email).single():
        raise HTTPException(400, detail="Duplicate lead for this contact")
    leadId = str(uuid.uuid4())
    now = datetime.utcnow().isoformat()
    cypher = """
    CREATE (l:Lead {
        leadId: $leadId,
        source: $source,
        accountId: $accountId,
        contact: $contact,
        data: $data,
        attachments: $attachments,
        status: 'Pending',
        createdAt: datetime($createdAt),
        dataEntryError: false
    })
    RETURN l
    """
    params = {
        "leadId": leadId,
        "source": lead.source,
        "accountId": lead.accountId,
        "contact": lead.contact,
        "data": lead.data or {},
        "attachments": lead.attachments or [],
        "createdAt": now
    }
    record = session.run(cypher, **params).single()
    l = record["l"]
    return Lead(
        leadId=l["leadId"],
        source=l.get("source", "unknown"),
        accountId=l.get("accountId", ""),
        contact=l.get("contact", {}),
        data=l.get("data", {}),
        attachments=l.get("attachments", []),
        status=l.get("status", "Pending"),
        createdAt=l.get("createdAt"),
        dataEntryError=l.get("dataEntryError", False)
    )

@router.get("/{leadId}", response_model=Lead)
def get_lead(leadId: str, user=Depends(get_current_user)):
    session = get_db()
    cypher = "MATCH (l:Lead {leadId: $leadId}) RETURN l"
    record = session.run(cypher, leadId=leadId).single()
    if not record:
        raise HTTPException(404, detail="Lead not found")
    l = record["l"]
    return Lead(
        leadId=l["leadId"],
        source=l.get("source", "unknown"),
        accountId=l.get("accountId", ""),
        contact=l.get("contact", {}),
        data=l.get("data", {}),
        attachments=l.get("attachments", []),
        status=l.get("status", "Pending"),
        createdAt=l.get("createdAt"),
        dataEntryError=l.get("dataEntryError", False)
    )

@router.patch("/{leadId}", response_model=Lead)
def update_lead(leadId: str, lead: LeadCreate, user=Depends(get_current_user)):
    session = get_db()
    cypher = "MATCH (l:Lead {leadId: $leadId}) SET l += $props RETURN l"
    props = lead.dict(exclude_unset=True)
    record = session.run(cypher, leadId=leadId, props=props).single()
    if not record:
        raise HTTPException(404, detail="Lead not found")
    l = record["l"]
    return Lead(
        leadId=l["leadId"],
        source=l.get("source", "unknown"),
        accountId=l.get("accountId", ""),
        contact=l.get("contact", {}),
        data=l.get("data", {}),
        attachments=l.get("attachments", []),
        status=l.get("status", "Pending"),
        createdAt=l.get("createdAt"),
        dataEntryError=l.get("dataEntryError", False)
    )

@router.post("/{leadId}/qualify", response_model=Lead)
def qualify_lead(leadId: str, overrideStatus: Optional[str] = None, reason: Optional[str] = None, user=Depends(get_current_user)):
    session = get_db()
    # Simulate agent qualification
    status = overrideStatus or "Qualified"
    cypher = "MATCH (l:Lead {leadId: $leadId}) SET l.status = $status RETURN l"
    record = session.run(cypher, leadId=leadId, status=status).single()
    if not record:
        raise HTTPException(404, detail="Lead not found")
    l = record["l"]
    return Lead(
        leadId=l["leadId"],
        source=l.get("source", "unknown"),
        accountId=l.get("accountId", ""),
        contact=l.get("contact", {}),
        data=l.get("data", {}),
        attachments=l.get("attachments", []),
        status=l.get("status", "Pending"),
        createdAt=l.get("createdAt"),
        dataEntryError=l.get("dataEntryError", False)
    )
