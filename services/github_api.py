import requests

BASE_URL = "https://api.github.com/users"

def get_user_info(username):
    url = f"{BASE_URL}/{username}"
    response = requests.get(url)
    
    if response.status_code == 200:
        return response.json()
    else:
        return None


def get_repos(username):
    url = f"{BASE_URL}/{username}/repos"
    response = requests.get(url)
    
    if response.status_code == 200:
        return response.json()
    else:
        return []

def get_languages(repos):
    languages = {}

    for repo in repos:
        lang = repo["language"]
        
        if lang:  # ignore None
            if lang in languages:
                languages[lang] += 1
            else:
                languages[lang] = 1

    return languages