import json, urllib.request
with urllib.request.urlopen("https://api.github.com/users/sumitkumaryadav7") as r:
    data = json.load(r)
print(f"Username: {data['login']}")
print(f"Name: {data.get('name')}")
print(f"Public Repos: {data['public_repos']}")
print(f"Followers: {data['followers']}")
print(f"Profile: {data['html_url']}")
with open("api_summary.txt", "w") as f:
    f.write(f"Username: {data['login']}\n")
    f.write(f"Name: {data.get('name')}\n")
    f.write(f"Public Repos: {data['public_repos']}\n")
    f.write(f"Followers: {data['followers']}\n")
    f.write(f"Profile: {data['html_url']}\n")
print("Saved to api_summary.txt")
