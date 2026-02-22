import requests

url = "http://localhost:8000/api/analyze"

with open("/home/asp-lp-03/Documents/AI_Teaching/Mthas.jpg", "rb") as f:
    files = {"image": f}
    data = {
        "user_id": "test_user_123",
        "question": "Solve this math problem step by step"
    }
    
    response = requests.post(url, files=files, data=data)
    print("Status:", response.status_code)
    print("\nResponse:")
    print(response.json())
