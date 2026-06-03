from app.core.database import db
from app.core.security import get_password_hash, verify_password, create_access_token
from app.models.user import UserInDB, UserCreate, User
from app.schemas.token import Token
from app.schemas.user import UserLogin
from fastapi import HTTPException, status
from bson import ObjectId

class AuthService:
    async def create_user(self, user_in: UserCreate) -> User:
        try:
            user_dict = user_in.model_dump()
            password = user_dict.pop("password")
            if isinstance(password, bytes):
                password = password.decode()
            
            user_dict["hashed_password"] = get_password_hash(password)
            
            # Check existing
            existing = await db.get_db().users.find_one({"email": user_in.email})
            if existing:
                raise HTTPException(
                    status_code=400,
                    detail="User with this email already exists"
                )

            new_user = UserInDB(**user_dict)
            result = await db.get_db().users.insert_one(new_user.model_dump(by_alias=True))
            
            created_user = await db.get_db().users.find_one({"_id": result.inserted_id})
            return User(**created_user)
        except Exception as e:
            print(f"Error creating user: {e}")
            raise HTTPException(status_code=500, detail=f"Registration failed: {str(e)}")

    async def authenticate_user(self, login_data: UserLogin) -> Token:
        user_data = await db.get_db().users.find_one({"email": login_data.email})
        if not user_data:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        user = UserInDB(**user_data)
        if not verify_password(login_data.password, user.hashed_password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password",
                headers={"WWW-Authenticate": "Bearer"},
            )
            
        # Audit Log
        from app.services.audit_service import audit_service
        from app.models.audit import AuditAction
        await audit_service.log_event(
            user_id=user.id,
            action=AuditAction.LOGIN,
            details={"email": user.email}
        )

        access_token = create_access_token(subject=str(user.id))
        return Token(access_token=access_token, token_type="bearer")

auth_service = AuthService()
