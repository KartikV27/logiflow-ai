import urllib.request
import json

try:
    with urllib.request.urlopen("http://localhost:8000/debug/routes") as response:
        data = json.loads(response.read().decode())
        with open("routes_final.json", "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
        print("Routes written to routes_final.json")
except Exception as e:
    print(f"Error fetching routes: {e}")
