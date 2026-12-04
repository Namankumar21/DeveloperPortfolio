cat << 'EOF' > API/fetch_api.py
import json
import urllib.request

GITHUB_USER = "Namankumar21"
API_URL = f"https://api.github.com/users/{GITHUB_USER}"

req = urllib.request.Request(API_URL, headers={"User-Agent": "CSE103-Portfolio-NamanKumar"})
with urllib.request.urlopen(req) as response:
    data = json.loads(response.read().decode("utf-8"))

summary = {
    "student_name": "Naman Kumar",
    "email": "wp06082025907n@gmail.com",
    "linkedin": "https://www.linkedin.com/in/naman-kumar-77809a454/",
    "portfolio_site": "https://namankumar21.github.io/developer-portfolio/",
    "github_login": data.get("login"),
    "github_url": data.get("html_url"),
    "public_repos": data.get("public_repos"),
    "followers": data.get("followers"),
    "following": data.get("following"),
    "created_at": data.get("created_at")
}

with open("API/api_response.json", "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=4)

print("Fetched GitHub API data successfully:")
print(json.dumps(summary, indent=4))
EOF
