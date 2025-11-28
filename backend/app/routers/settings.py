from fastapi import APIRouter, HTTPException, Depends
from app.auth import require_role
from app.routers import agents

router = APIRouter()

@router.post("/kill-switch")
def kill_switch(user=Depends(require_role("admin"))):
    agents.router.kill_switch = True
    return {"success": True, "data": "All agent modules disabled"}
