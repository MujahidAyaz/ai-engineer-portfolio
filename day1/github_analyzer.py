import requests

username = input("Enter GitHub username: ")

# Profile
url = f"https://api.github.com/users/{username}"
response = requests.get(url)
data = response.json()

print("\n===== GitHub Profile =====")
print("Name:", data["name"])
print("Bio:", data["bio"])
print("Followers:", data["followers"])
print("Public Repos:", data["public_repos"])

# Repos
repos_url = f"https://api.github.com/users/{username}/repos"
repos_response = requests.get(repos_url)
repos = repos_response.json()

sorted_repos = sorted(
    repos,
    key=lambda x: x["stargazers_count"],
    reverse=True
)

print("\nTop 3 Repos by Stars:")
for repo in sorted_repos[:3]:
    print(repo["name"], "⭐", repo["stargazers_count"])