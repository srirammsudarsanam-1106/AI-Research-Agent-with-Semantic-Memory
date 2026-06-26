import requests

url = "https://en.wikipedia.org/api/rest_v1/page/summary/Albert_Einstein"

response = requests.get(
    url,
    headers={"User-Agent": "ResearchAgent/1.0"}
)

print(response.status_code)
print(response.text[:500])