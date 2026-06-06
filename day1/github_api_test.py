import requests

# This is a FREE public API - no key needed
response = requests.get("https://api.github.com/users/torvalds")

# Check if it worked
print(response.status_code)  # Should print 200

# The response comes back as JSON (a dictionary)
data = response.json()

print(f"Name: {data['name']}")
print(f"Public Repos: {data['public_repos']}")
print(f"Followers: {data['followers']}")


