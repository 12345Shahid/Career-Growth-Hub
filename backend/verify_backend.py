import requests
import json

def test_chikichiki():
    base_url = "http://localhost:9000/api/"
    
    # 1. Test Skills
    print("Testing Koushol List...")
    try:
        r = requests.get(f"{base_url}koushol/")
        print(f"Status: {r.status_code}")
        print(f"Data: {r.json()}")
    except Exception as e:
        print(f"Error: {e}")

    # 2. Test Analysis
    print("\nTesting Kagoj Analyze...")
    data = {"shobdo": "Python React Jadoo Shob kichu!"}
    try:
        r = requests.post(f"{base_url}analyze/", json=data)
        print(f"Status: {r.status_code}")
        print(f"Repor: {r.json().get('repor')}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_chikichiki()
