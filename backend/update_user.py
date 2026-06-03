
import asyncio
from app.core.database import db
from app.core.security import get_password_hash
from app.models.user import UserInDB, UserRole
from app.core.config import settings

async def update_user_password():
    print(f"Connecting to DB at {settings.MONGODB_URL}...")
    db.connect()
    
    email = "kartik@antbuild.in"
    password = "antbuild"
    hashed_password = get_password_hash(password)
    
    user = await db.get_db().users.find_one({"email": email})
    
    if user:
        print(f"User {email} found. Deleting to ensure clean state (ObjectId fix)...")
        await db.get_db().users.delete_one({"email": email})
        
    print(f"Creating new user {email}...")
    # Manually create dict to ensure _id is ObjectId
    from bson import ObjectId
    new_id = ObjectId()
    new_user_dict = {
        "_id": new_id,
        "email": email,
        "full_name": "Logistics Admin",
        "role": UserRole.ADMIN,
        "hashed_password": hashed_password,
        "is_active": True
    }
    await db.get_db().users.insert_one(new_user_dict)
    print("User created successfully with proper ObjectId.")

    db.disconnect()

if __name__ == "__main__":
    asyncio.run(update_user_password())
