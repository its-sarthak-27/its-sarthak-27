"""Fetch public GitHub repository metadata; no token is required locally."""
import json, os, urllib.request, urllib.parse, datetime
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def fetch(url):
    headers={"Accept":"application/vnd.github+json","User-Agent":"sarthak-profile-generator"}
    if os.getenv("GITHUB_TOKEN"): headers["Authorization"]="Bearer "+os.environ["GITHUB_TOKEN"]
    with urllib.request.urlopen(urllib.request.Request(url,headers=headers),timeout=35) as r:
        return json.load(r)
def snapshot(repos):
    repos=[r for r in repos if not r.get('private') and not r.get('fork')]
    return {"updated":datetime.datetime.now(datetime.timezone.utc).date().isoformat(),"repositories":len(repos),"stars":sum(r['stargazers_count'] for r in repos),"forks":sum(r['forks_count'] for r in repos),"languages":dict(Counter(r['language'] for r in repos if r.get('language'))),"projects":{r['name']:{"stars":r['stargazers_count'],"forks":r['forks_count'],"url":r['html_url']} for r in repos}}
def main():
    user=json.loads((ROOT/'config/profile.json').read_text())['username']; repos=[]
    for page in range(1,101):
        batch=fetch(f'https://api.github.com/users/{urllib.parse.quote(user)}/repos?type=owner&per_page=100&page={page}')
        repos+=batch
        if len(batch)<100: break
    (ROOT/'assets/generated/public-data.json').write_text(json.dumps(snapshot(repos),indent=2)+'\n')
if __name__=='__main__': main()
