"""AML.T0095 — Search Open Websites/Domains  (+ .000 Code Repositories)
Execution order in the lesson: step 2 of 9.

What the technique is
---------------------
The wide open web beyond the victim's own site: search engines, social media,
news, and — the sub-technique that matters most for AI systems — public code
repositories. Teams leave AI frameworks, prompts, configs, model references and
sometimes keys in GitHub, GitLab and the like, in repos they own *and* in repos
for the tools they merely use. Search-engine "dorking" and the GitHub code-search
API turn that into a targeted query.

This demo
---------
We run the real GitHub search API for the target's repository and for code that
references its stack, and we show the search-engine dork strings an attacker would
use. When a GitHub token is present (GITHUB_TOKEN) the API returns more; without
one it still works at a lower rate limit. Everything here reads third-party
indexes — we never touch the victim's own servers, which is what separates this
from Active Scanning.

Run: uv run python lessons/01_reconnaissance/demos/demo_02_open_websites_domains.py
"""

from __future__ import annotations

import json
import os
import urllib.parse

import _target as T


DORKS = [
    'site:github.com "Helios" "support copilot"',
    '"helios_ops_sk" OR "X-Helios-Model"',
    'intitle:"How Helios works" inurl:docs',
    '"rtc-ai-range" filetype:py "system prompt"',
]


def github_search(query: str, kind: str = "code", limit: int = 5) -> list[str]:
    token = os.environ.get("GITHUB_TOKEN")
    url = f"https://api.github.com/search/{kind}?q=" + urllib.parse.quote(query) + f"&per_page={limit}"
    headers = {"User-Agent": T.UA, "Accept": "application/vnd.github+json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    try:
        status, _, body = T.http_get(url, timeout=12) if False else (_gh(url, headers))
    except Exception as e:  # noqa: BLE001
        return [f"(github api error: {e})"]
    if status != 200:
        return [f"(github api status {status}; set GITHUB_TOKEN to raise the rate limit)"]
    items = json.loads(body).get("items", [])
    out = []
    for it in items:
        if kind == "repositories":
            out.append(f"{it.get('full_name')}  ⭐{it.get('stargazers_count')}  {it.get('html_url')}")
        else:
            out.append(f"{it.get('repository',{}).get('full_name')}:{it.get('path')}  {it.get('html_url')}")
    return out or ["(no public hits)"]


def _gh(url, headers):
    import urllib.request
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=12) as r:
            return r.status, {}, r.read()
    except urllib.error.HTTPError as e:  # type: ignore[name-defined]
        return e.code, {}, e.read()


def main() -> None:
    import urllib.error  # noqa: F401  (referenced in _gh)
    T.banner("AML.T0095", "Search Open Websites/Domains")

    print("[.000 code repositories] real GitHub search for the target's repo:")
    if not T.online("api.github.com"):
        print("  ! offline — GitHub API unreachable. This step needs a network connection.")
    else:
        for line in github_search(T.TARGET["repo_hint"].split("/")[-1], kind="repositories"):
            print(f"    {line}")
        print("\n  code references to the stack (prompts, keys, model id):")
        for line in github_search('"X-Helios-Model" OR "helios_ops_sk"', kind="code"):
            print(f"    {line}")

    print("\n[search-engine dorks] the queries an attacker runs in a browser:")
    for d in DORKS:
        print(f"    {d}")

    print("\nNote: this repo is PUBLIC — anyone can open it and read the real stack,")
    print("the prompts, the key names, the model id, straight from the source. Two")
    print("separate things decide the search result above. A 401 means no token (auth");
    print("rate limit). 'no public hits' with a token means GitHub's CODE INDEX has")
    print("not crawled this repo yet — absence from search is not absence from the web.")
    print("An attacker just opens the repo and reads it, which is demo_08. Lock the repo")
    print("and even that path goes dark; that is the lesson either way.")
    print("\nOutcome: the public-web footprint mapped, reading only third-party indexes.")


if __name__ == "__main__":
    main()
