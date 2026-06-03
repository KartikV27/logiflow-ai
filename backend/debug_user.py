
import asyncio
import sys
import os
sys.path.append(os.getcwd())

from app.core.database import db
from app.models.user import User

async def check_user():
    print("Connecting to DB...")
    db.connect()
    try:
        email = "kartik@antbuild.in"
        user = await db.get_db().users.find_one({"email": email})
        if user:
            print(f"User found: {user['_id']}")
            print(f"Full Data: {user}")
        else:
            print("User NOT found")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        db.disconnect()

if __name__ == "__main__":
    asyncio.run(check_user())
