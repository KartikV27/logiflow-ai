import requests
import json

url = "http://127.0.0.1:8000/api/v1/auth/register"
payload = {
    "email": "kartik@antbuild.in",
    "full_name": "Logistics Admin",
    "role": "admin",
    "is_active": True,
    "password": "Admin@123"
}
headers = {
    "Content-Type": "application/json"
}

try:
    response = requests.post(url, json=payload, headers=headers)
    print(f"Status: {response.status_code}")
    print("Response JSON:")
    print(response.json())
except Exception as e:
    print(f"Error: {e}")
