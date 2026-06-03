
import sys
import os

# Add the current directory to sys.path so we can import app
sys.path.append(os.getcwd())

from app.api.v1.endpoints import chat
from main import app

print("Checking routes...")
found = False
for route in app.routes:
    if hasattr(route, "path"):
        print(f"Route: {route.path}")
        if "/chat/message" in route.path:
            found = True

if found:
    print("SUCCESS: /chat/message route found.")
else:
    print("FAILURE: /chat/message route NOT found.")
