import requests

r = requests.get('https://api.github.com/users/octocat')
print (r.status_code)
y = r.json()

print(y['login'])
print(y['public_repos'])