from fastapi import APIRouter, HTTPException, Depends
from app.auth import get_current_user, require_role

router = APIRouter()

@router.post("/invoke")
def invoke_agent_chain(payload: dict, user=Depends(get_current_user)):
    # Simulate agent invocation
    if hasattr(router, "kill_switch") and router.kill_switch:
        raise HTTPException(503, detail="Agentic processing disabled by kill switch")
    return {"success": True, "data": {"result": "Agent chain invoked", "input": payload}}

@router.get("/status")
def agent_status(user=Depends(get_current_user)):
    return {"success": True, "data": [
        {"agentId": "ag001", "agentType": "Lead Intake Agent", "status": "active"},
        {"agentId": "ag002", "agentType": "Qualification Agent", "status": "idle"},
    ]}

@router.get("/logs")
def agent_logs(user=Depends(require_role("admin"))):
    # Simulated logs
    return {"success": True, "data": [
        {"timestamp": "2024-06-01T10:00:00Z", "agent": "Lead Intake Agent", "action": "Captured lead l123"},
        {"timestamp": "2024-06-01T10:05:00Z", "agent": "Qualification Agent", "action": "Qualified lead l123"},
    ]}
