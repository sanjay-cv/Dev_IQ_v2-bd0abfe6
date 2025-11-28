from fastapi import APIRouter, HTTPException, Depends
from typing import List
from datetime import datetime
from app.models import ComplianceIncident, ComplianceIncidentBase
from app.db import get_db
from app.auth import get_current_user
import uuid

router = APIRouter()

@router.get("", response_model=List[ComplianceIncident])
def list_incidents(user=Depends(get_current_user)):
    session = get_db()
    cypher = "MATCH (c:ComplianceIncident) RETURN c ORDER BY c.detectedAt DESC LIMIT 100"
    result = session.run(cypher)
    incidents = []
    for record in result:
        c = record["c"]
        incidents.append(ComplianceIncident(
            incidentId=c["incidentId"],
            description=c.get("description", ""),
            severity=c.get("severity", ""),
            detectedAt=c.get("detectedAt"),
            status=c.get("status", "open"),
            proposalId=c.get("proposalId", None)
        ))
    return incidents

@router.patch("/{incidentId}", response_model=ComplianceIncident)
def update_incident(incidentId: str, incident: ComplianceIncidentBase, user=Depends(get_current_user)):
    session = get_db()
    cypher = "MATCH (c:ComplianceIncident {incidentId: $incidentId}) SET c += $props RETURN c"
    props = incident.dict(exclude_unset=True)
    record = session.run(cypher, incidentId=incidentId, props=props).single()
    if not record:
        raise HTTPException(404, detail="Incident not found")
    c = record["c"]
    return ComplianceIncident(
        incidentId=c["incidentId"],
        description=c.get("description", ""),
        severity=c.get("severity", ""),
        detectedAt=c.get("detectedAt"),
        status=c.get("status", "open"),
        proposalId=c.get("proposalId", None)
    )
