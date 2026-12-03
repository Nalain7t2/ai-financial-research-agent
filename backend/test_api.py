import requests

url = "http://127.0.0.1:8000/api/agent/run/"
payload = {
    "query": "Nvidia ke 2 shares khareedne ke liye kitne PKR chahiye honge? Aur Nvidia ki taaza market news kya hai?"
}

print("Sending request to Django Agent API...")
response = requests.post(url, json=payload)
print(f"Status Code: {response.status_code}")
print(response.json())