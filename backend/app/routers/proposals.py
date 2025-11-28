from fastapi import APIRouter, HTTPException, Depends, Query
from typing import List, Optional
from datetime import datetime
from app.models import Proposal, ProposalCreate, ProposalProduct
from app.db import get_db
from app.auth import get_current_user
import uuid

router = APIRouter()

@router.get("", response_model=List[Proposal])
def list_proposals(
    accountId: Optional[str] = Query(None),
    status: Optional[str] = Query(None),
    owner: Optional[str] = Query(None),
    user=Depends(get_current_user)
):
    session = get_db()
    cypher = "MATCH (p:Proposal)"
    filters = []
    params = {}
    if status:
        filters.append("p.status = $status")
        params["status"] = status
    if filters:
        cypher += " WHERE " + " AND ".join(filters)
    cypher += " RETURN p ORDER BY p.createdAt DESC LIMIT 100"
    result = session.run(cypher, **params)
    proposals = []
    for record in result:
        p = record["p"]
        proposals.append(Proposal(
            proposalId=p["proposalId"],
            status=p.get("status", "Draft"),
            createdAt=p.get("createdAt"),
            opportunityId=p.get("opportunityId", ""),
            products=p.get("products", []),
            terms=p.get("terms", ""),
            complianceStatus=p.get("complianceStatus", None)
        ))
    return proposals

@router.post("", response_model=Proposal)
def create_proposal(proposal: ProposalCreate, user=Depends(get_current_user)):
    session = get_db()
    proposalId = str(uuid.uuid4())
    now = datetime.utcnow().isoformat()
    cypher = """
    CREATE (p:Proposal {
        proposalId: $proposalId,
        status: 'Draft',
        createdAt: datetime($createdAt),
        opportunityId: $opportunityId,
        products: $products,
        terms: $terms,
        complianceStatus: 'Pending'
    })
    RETURN p
    """
    params = {
        "proposalId": proposalId,
        "createdAt": now,
        "opportunityId": proposal.opportunityId,
        "products": [prod.dict() for prod in proposal.products],
        "terms": proposal.terms or ""
    }
    record = session.run(cypher, **params).single()
    p = record["p"]
    return Proposal(
        proposalId=p["proposalId"],
        status=p.get("status", "Draft"),
        createdAt=p.get("createdAt"),
        opportunityId=p.get("opportunityId", ""),
        products=p.get("products", []),
        terms=p.get("terms", ""),
        complianceStatus=p.get("complianceStatus", None)
    )

@router.get("/{proposalId}", response_model=Proposal)
def get_proposal(proposalId: str, user=Depends(get_current_user)):
    session = get_db()
    cypher = "MATCH (p:Proposal {proposalId: $proposalId}) RETURN p"
    record = session.run(cypher, proposalId=proposalId).single()
    if not record:
        raise HTTPException(404, detail="Proposal not found")
    p = record["p"]
    return Proposal(
        proposalId=p["proposalId"],
        status=p.get("status", "Draft"),
        createdAt=p.get("createdAt"),
        opportunityId=p.get("opportunityId", ""),
        products=p.get("products", []),
        terms=p.get("terms", ""),
        complianceStatus=p.get("complianceStatus", None)
    )

@router.patch("/{proposalId}", response_model=Proposal)
def update_proposal(proposalId: str, proposal: ProposalCreate, user=Depends(get_current_user)):
    session = get_db()
    cypher = "MATCH (p:Proposal {proposalId: $proposalId}) SET p += $props RETURN p"
    props = proposal.dict(exclude_unset=True)
    record = session.run(cypher, proposalId=proposalId, props=props).single()
    if not record:
        raise HTTPException(404, detail="Proposal not found")
    p = record["p"]
    return Proposal(
        proposalId=p["proposalId"],
        status=p.get("status", "Draft"),
        createdAt=p.get("createdAt"),
        opportunityId=p.get("opportunityId", ""),
        products=p.get("products", []),
        terms=p.get("terms", ""),
        complianceStatus=p.get("complianceStatus", None)
    )

@router.post("/{proposalId}/approve", response_model=Proposal)
def approve_proposal(proposalId: str, approverId: str, notes: Optional[str] = None, user=Depends(get_current_user)):
    session = get_db()
    cypher = "MATCH (p:Proposal {proposalId: $proposalId}) SET p.status = 'Approved', p.complianceStatus = 'Passed' RETURN p"
    record = session.run(cypher, proposalId=proposalId).single()
    if not record:
        raise HTTPException(404, detail="Proposal not found")
    p = record["p"]
    return Proposal(
        proposalId=p["proposalId"],
        status=p.get("status", "Approved"),
        createdAt=p.get("createdAt"),
        opportunityId=p.get("opportunityId", ""),
        products=p.get("products", []),
        terms=p.get("terms", ""),
        complianceStatus=p.get("complianceStatus", None)
    )

@router.get("/{proposalId}/compliance", response_model=dict)
def get_compliance_report(proposalId: str, user=Depends(get_current_user)):
    # Simulate compliance check
    return {"success": True, "data": {"status": "Passed", "issues": []}}
