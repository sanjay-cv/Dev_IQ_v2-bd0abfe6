from fastapi import APIRouter, HTTPException, Depends
from typing import List
from datetime import datetime
from app.models import ExceptionModel, ExceptionBase
from app.db import get_db
from app.auth import get_current_user
import uuid

router = APIRouter()

@router.get("", response_model=List[ExceptionModel])
def list_exceptions(user=Depends(get_current_user)):
    session = get_db()
    cypher = "MATCH (e:Exception) RETURN e ORDER BY e.detectedAt DESC LIMIT 100"
    result = session.run(cypher)
    exceptions = []
    for record in result:
        e = record["e"]
        exceptions.append(ExceptionModel(
            exceptionId=e["exceptionId"],
            type=e.get("type", ""),
            description=e.get("description", ""),
            detectedAt=e.get("detectedAt"),
            status=e.get("status", "open"),
            linkedEntityId=e.get("linkedEntityId", None)
        ))
    return exceptions

@router.post("", response_model=ExceptionModel)
def log_exception(exc: ExceptionBase, user=Depends(get_current_user)):
    session = get_db()
    exceptionId = str(uuid.uuid4())
    cypher = """
    CREATE (e:Exception {
        exceptionId: $exceptionId,
        type: $type,
        description: $description,
        detectedAt: datetime($detectedAt),
        status: $status,
        linkedEntityId: $linkedEntityId
    }) RETURN e
    """
    params = exc.dict()
    params["exceptionId"] = exceptionId
    record = session.run(cypher, **params).single()
    e = record["e"]
    return ExceptionModel(
        exceptionId=e["exceptionId"],
        type=e.get("type", ""),
        description=e.get("description", ""),
        detectedAt=e.get("detectedAt"),
        status=e.get("status", "open"),
        linkedEntityId=e.get("linkedEntityId", None)
    )

@router.patch("/{exceptionId}", response_model=ExceptionModel)
def update_exception(exceptionId: str, exc: ExceptionBase, user=Depends(get_current_user)):
    session = get_db()
    cypher = "MATCH (e:Exception {exceptionId: $exceptionId}) SET e += $props RETURN e"
    props = exc.dict(exclude_unset=True)
    record = session.run(cypher, exceptionId=exceptionId, props=props).single()
    if not record:
        raise HTTPException(404, detail="Exception not found")
    e = record["e"]
    return ExceptionModel(
        exceptionId=e["exceptionId"],
        type=e.get("type", ""),
        description=e.get("description", ""),
        detectedAt=e.get("detectedAt"),
        status=e.get("status", "open"),
        linkedEntityId=e.get("linkedEntityId", None)
    )
