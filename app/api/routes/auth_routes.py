from fastapi import APIRouter, Depends, HTTPException
from app.schemas.user_schema import UserCreate, UserLogin
from sqlalchemy.orm import Session
import os
from app.core.database import get_db
from dotenv import load_dotenv

from app.crud.user_crud import ( 
    get_user_by_email, 
    create_user, 
    get_user_by_username,
)
from app.core.security import (
    verify_password,
    create_access_token,
)

load_dotenv()

router = APIRouter(prefix="/auth", tags=["Auth"])
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES"))


@router.post("/signup")
def signup(user: UserCreate, db: Session = Depends(get_db)):
    if user.password != user.confirm_password:
        raise HTTPException(status_code=400, detail="Passwords do not match")

    existing_user_email = get_user_by_email(db, user.email)
    if existing_user_email:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    existing_user_username = get_user_by_username(db, user.username)
    if existing_user_username:
        raise HTTPException(status_code=400, 
                            detail="Username is not available")

    create_user(db, user)
    return {"message": "User created successfully"}


@router.post("/login")
def login(user: UserLogin, db: Session = Depends(get_db)):
    db_user = get_user_by_email(db, user.email)

    if not db_user or not verify_password(
        user.password, db_user.hashed_password
    ):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token({"sub": str(db_user.id)},
                                ACCESS_TOKEN_EXPIRE_MINUTES
                                )
    return {"access_token": token, "token_type": "bearer"}
