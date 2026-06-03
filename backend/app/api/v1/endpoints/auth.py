from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from app.services.auth_service import auth_service
from app.schemas.token import Token
from app.models.user import UserCreate
from app.schemas.user import UserLogin, UserResponse

router = APIRouter()

@router.post("/login", response_model=Token)
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    # Compatible with OAuth2 standard form: username/password
    return await auth_service.authenticate_user(
        UserLogin(email=form_data.username, password=form_data.password)
    )

@router.post("/register", response_model=UserResponse)
async def register(user_in: UserCreate):
    return await auth_service.create_user(user_in)
