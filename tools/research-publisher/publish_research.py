"""Publish approved public RAVENA Markdown from the server. Python 3.9+, no packages."""
import argparse
import base64
import json
import os
import re
import sys
import urllib.request
from urllib.error import HTTPError

REPO = "ravenatrade/ravena-examples"


def publish(slug, markdown, *, approved=False):
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug) or len(slug) > 100:
        raise ValueError("Use a stable lowercase article slug with hyphens")
    data = markdown.strip().encode("utf-8") + b"\n"
    if not data.strip() or len(data) > 500000:
        raise ValueError("Expected 1 to 500000 bytes of public Markdown")
    path = f"research/{slug}/README.md"
    page = f"https://github.com/{REPO}/blob/main/{path}"
    if approved is not True:
        return "Dry run only: " + page
    token = os.environ.get("RAVENA_GITHUB_TOKEN", "").strip()
    if not token:
        raise ValueError("Set RAVENA_GITHUB_TOKEN on the server")
    url = f"https://api.github.com/repos/{REPO}/contents/{path}"
    headers = {"Authorization": "Bearer " + token, "Accept": "application/vnd.github+json",
               "Content-Type": "application/json", "User-Agent": "RAVENA-Research"}
    payload = {"message": "Publish RAVENA research " + slug, "branch": "main",
               "content": base64.b64encode(data).decode()}
    try:
        with urllib.request.urlopen(urllib.request.Request(url + "?ref=main", headers=headers), timeout=20) as response:
            existing = json.load(response)
    except HTTPError as err:
        if err.code != 404:
            raise
    else:
        if base64.b64decode(existing["content"]) == data:
            return page
        raise ValueError("Different article already exists. Review it or use a versioned slug.")
    req = urllib.request.Request(url, json.dumps(payload).encode(), headers, method="PUT")
    with urllib.request.urlopen(req, timeout=20) as response:
        return json.load(response)["content"]["html_url"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("slug")
    parser.add_argument("--publish", action="store_true", help="Publish reviewed public Markdown to GitHub")
    args = parser.parse_args()
    try:
        print(publish(args.slug, sys.stdin.read(), approved=args.publish))
    except (ValueError, OSError, KeyError) as error:
        sys.exit(str(error))
