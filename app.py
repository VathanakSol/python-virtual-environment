import requests

URL = "https://api.github.com"

res = requests.get(URL)

print(res.status_code)