import requests

url = "http://localhost:30007/health"
response = requests.get(url)
print("Service Health:", response.json())

