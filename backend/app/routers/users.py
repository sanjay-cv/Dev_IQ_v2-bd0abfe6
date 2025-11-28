from fastapi import APIRouter, HTTPException, Depends, Form
from fastapi.security import OAuth2PasswordRequestForm
from app.auth import create_access_token, USER_DB, get_current_user
from app.models import User

router = APIRouter()

@router.post("/token")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    email = form_data.username
    user = USER_DB.get(email)
    if not user or not user["enabled"]:
        raise HTTPException(401, detail="Invalid credentials")
    token = create_access_token({"sub": email})
    return {"access_token": token, "token_type": "bearer"}

@router.get("/me", response_model=User)
def get_me(user=Depends(get_current_user)):
    return user
