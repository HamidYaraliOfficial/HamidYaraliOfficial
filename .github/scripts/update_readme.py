"""Hourly: write stats.json (live badges), regenerate assets/banner.svg, refresh recent activity in README*.md.

Run hourly by .github/workflows/live-stats.yml. Needs GITHUB_TOKEN.
Numbers live in shields badges tagged alt="stat:<key>"; the activity list sits
between <!-- RECENT:START --> and <!-- RECENT:END -->.
"""
import glob, json, os, re, sys, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from banner import render

USER = "HamidYaraliOfficial"
TOKEN = os.environ.get("GITHUB_TOKEN", "")


def api(url, body=None):
    req = urllib.request.Request(url, data=json.dumps(body).encode() if body else None,
                                 headers={"Authorization": f"Bearer {TOKEN}", "User-Agent": "profile-readme"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def collect():
    user = api(f"https://api.github.com/users/{USER}")
    repos, page = [], 1
    while True:
        batch = api(f"https://api.github.com/users/{USER}/repos?per_page=100&page={page}&type=owner")
        repos += batch
        if len(batch) < 100:
            break
        page += 1
    own = [r for r in repos if not r["fork"] and not r["private"]]
    q = '{user(login:"%s"){contributionsCollection{contributionCalendar{totalContributions}}}}' % USER
    contrib = api("https://api.github.com/graphql", {"query": q})["data"]["user"][
        "contributionsCollection"]["contributionCalendar"]["totalContributions"]
    stats = {
        "followers": user["followers"],
        "repos": user["public_repos"],
        "stars": sum(r["stargazers_count"] for r in own),
        "forks": sum(r["forks_count"] for r in own),
        "contributions": contrib,
        "languages": len({r["language"] for r in own if r["language"]}),
    }
    recent = sorted((r for r in own if r["name"] != USER), key=lambda r: r["pushed_at"], reverse=True)[:6]
    return stats, recent


def render_recent(recent):
    lines = []
    for r in recent:
        desc = (r["description"] or "").replace("|", "/").replace("<", "&lt;").strip()
        desc = desc if len(desc) <= 110 else desc[:107].rstrip() + "…"
        lang = r["language"] or "—"
        lines.append(f"| [{r['name']}]({r['html_url']}) | {desc} | `{lang}` | ⭐ {r['stargazers_count']} | {r['pushed_at'][:10]} |")
    return "\n".join(["| Repository | Description | Language | Stars | Updated |", "|---|---|---|---|---|", *lines])


def apply(text, stats, recent):
    for key, value in stats.items():
        text = re.sub(rf'(alt="stat:{key}" src="https://img\.shields\.io/badge/(?:[^"]*?[^-])?-)\d+(-)',
                      rf"\g<1>{value}\g<2>", text)
    return re.sub(r"(<!-- RECENT:START -->\n).*?(\n<!-- RECENT:END -->)",
                  lambda m: m.group(1) + render_recent(recent) + m.group(2), text, flags=re.S)


if __name__ == "__main__":
    sample = '<img alt="stat:repos" src="https://img.shields.io/badge/Public%20repos-1-1F6FEB?x">'
    assert apply(sample, {"repos": 418}, []).count("-418-1F6FEB") == 1
    stats, recent = collect()
    print(stats)
    json.dump(stats, open("stats.json", "w"), indent=2)  # read live by the shields badges
    open("assets/banner.svg", "w", encoding="utf-8").write(render(stats))
    for path in glob.glob("README*.md"):
        old = open(path, encoding="utf-8").read()
        new = apply(old, stats, recent)
        if new != old:
            open(path, "w", encoding="utf-8").write(new)
            print("updated", path)
