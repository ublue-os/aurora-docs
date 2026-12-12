"""Open a GitHub Discussion for each new blog post.

Discussions are created in the "Announcements" category of ublue-os/aurora,
where Aurora announcements already live. The discussion title is the post
title and the body links back to the post and carries the SHA-1 hash of the
post slug (the Giscus term used by src/components/GiscusComments), so the
comment widget on the post finds this discussion instead of opening a new
one.

Creating discussions in another repository cannot use the default
GITHUB_TOKEN, so GH_TOKEN must carry the aurorabot app token or the
AURORA_DISCUSSIONS_TOKEN secret (see GISCUS_SETUP.md). Without one the
script exits successfully without doing anything, so forks and a
not-yet-configured repository stay green; blog readers can still open
the discussion by leaving the first comment.
"""

import hashlib
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request

TARGET_OWNER = "ublue-os"
TARGET_NAME = "aurora"
REPO_ID = "R_kgDONaqTfw"
CATEGORY_ID = "DIC_kwDONaqTf84ClFj1"
SITE_URL = "https://docs.getaurora.dev"


def run(cmd, input_text=None):
    return subprocess.run(
        cmd, input=input_text, capture_output=True, text=True
    )


def graphql(query, variables):
    payload = json.dumps({"query": query, "variables": variables})
    result = run(["gh", "api", "graphql", "--input", "-"], payload)
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip())
    data = json.loads(result.stdout)
    if data.get("errors"):
        raise RuntimeError(str(data["errors"]))
    return data["data"]


def find_previous_deployed_sha():
    """Return the head SHA of the previous successful Pages deploy."""
    repo = os.environ.get("GITHUB_REPOSITORY", "")
    current_run_id = os.environ.get("WORKFLOW_RUN_ID", "")
    token = os.environ.get("REPO_TOKEN", "")
    if not repo:
        return None
    url = (
        f"https://api.github.com/repos/{repo}/actions/workflows/pages.yml/runs"
        "?branch=main&event=push&status=success&per_page=10"
    )
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "aurora-open-discussion/1.0",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    try:
        request = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(request, timeout=15) as response:
            payload = json.loads(response.read().decode("utf-8"))
    except Exception as err:
        print(f"Could not query previous pages.yml runs: {err}")
        return None
    for workflow_run in payload.get("workflow_runs", []):
        if current_run_id and str(workflow_run.get("id", "")) == current_run_id:
            continue
        sha = workflow_run.get("head_sha")
        if sha and run(["git", "cat-file", "-e", f"{sha}^{{commit}}"]).returncode == 0:
            return sha
    return None


def new_blog_files():
    """Files to consider, depending on how the workflow was triggered."""
    blog_file = os.environ.get("INPUT_BLOG_FILE", "").strip()
    if blog_file:
        return [blog_file]
    if os.environ.get("GITHUB_EVENT_NAME") == "workflow_dispatch":
        result = run(["git", "ls-files", "blog/*.md", "blog/*.mdx"])
        return sorted(
            {line.strip() for line in result.stdout.splitlines() if line.strip()}
        )
    base_ref = find_previous_deployed_sha() or "HEAD~1"
    print(f"Checking blog changes in {base_ref}..HEAD")
    result = run(
        [
            "git",
            "diff",
            "--name-only",
            "--diff-filter=A",
            base_ref,
            "HEAD",
            "--",
            "blog/*.md",
            "blog/*.mdx",
        ]
    )
    if result.returncode != 0:
        print(f"git diff failed: {result.stderr.strip()}")
        return []
    return sorted({line.strip() for line in result.stdout.splitlines() if line.strip()})


def parse_post(filepath):
    """Return (title, slug) from the frontmatter, or None to skip the post."""
    with open(filepath, encoding="utf-8") as handle:
        content = handle.read()
    match = re.match(r"^---\s*\n(.*?)\n---", content, re.DOTALL)
    if not match:
        print(f"No frontmatter in {filepath}, skipping")
        return None
    frontmatter = match.group(1)
    if re.search(r"^\s*draft:\s*true\s*$", frontmatter, re.MULTILINE):
        print(f"Draft post, skipping: {filepath}")
        return None
    if re.search(r"^\s*comments:\s*false\s*$", frontmatter, re.MULTILINE):
        print(f"Comments disabled, skipping: {filepath}")
        return None

    def field(name):
        field_match = re.search(
            rf"^{name}:\s*(.+?)\s*$", frontmatter, re.MULTILINE
        )
        if not field_match:
            return ""
        return field_match.group(1).strip().strip("\"'")

    title = field("title")
    if not title:
        print(f"No title in {filepath}, skipping")
        return None
    slug = field("slug").lstrip("/")
    if not slug:
        stem = os.path.splitext(os.path.basename(filepath))[0]
        slug = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", stem)
    return title, slug


def find_existing_discussion(title, slug, term_hash):
    """Return the URL of an existing matching discussion, or None.

    A match is a discussion whose body carries the slug hash (created by
    this script or by Giscus), whose title is exactly the post title, or
    whose body links to the post URL (the older manually created
    announcements). The last case prevents creating a duplicate next to a
    manual discussion when backfilling, even though the widget cannot
    find that discussion until its body gains the hash (see
    GISCUS_SETUP.md).
    """
    data = graphql(
        """
        query {
          repository(owner: "ublue-os", name: "aurora") {
            discussions(first: 100, orderBy: {field: CREATED_AT, direction: DESC}) {
              nodes { title url body category { id } }
            }
          }
        }
        """,
        {},
    )
    nodes = data["repository"]["discussions"]["nodes"]
    candidates = [n for n in nodes if n.get("category", {}).get("id") == CATEGORY_ID]
    for term in (term_hash, slug):
        try:
            search = graphql(
                """
                query($q: String!) {
                  search(query: $q, type: DISCUSSION, first: 20) {
                    nodes { ... on Discussion { title url body } }
                  }
                }
                """,
                {"q": f'repo:ublue-os/aurora "{term}"'},
            )
            candidates += search["search"]["nodes"]
        except RuntimeError as err:
            # Search indexing lags; the recent-discussions query above is
            # the authoritative check, so a search failure is not fatal.
            print(f"Warning: discussion search failed: {err}")
    post_url = f"{SITE_URL}/blog/{slug}"
    for node in candidates:
        body = node.get("body") or ""
        if (
            term_hash in body
            or node.get("title") == title
            or post_url in body
        ):
            return node.get("url")
    return None


def wait_for_live(url, attempts=12, delay=15):
    """Poll until the deployed post answers, or attempts are exhausted."""
    for attempt in range(1, attempts + 1):
        cache_busted = f"{url}?cb={int(time.time())}-{attempt}"
        request = urllib.request.Request(
            cache_busted, headers={"User-Agent": "aurora-open-discussion/1.0"}
        )
        try:
            with urllib.request.urlopen(request, timeout=15) as response:
                if response.status == 200:
                    return True
        except urllib.error.HTTPError as err:
            print(f"  Attempt {attempt}/{attempts}: {url} -> HTTP {err.code}")
        except urllib.error.URLError as err:
            print(f"  Attempt {attempt}/{attempts}: {url} -> {err.reason}")
        if attempt < attempts:
            time.sleep(delay)
    return False


def create_discussion(title, slug):
    post_url = f"{SITE_URL}/blog/{slug}"
    term_hash = hashlib.sha1(slug.encode()).hexdigest()
    existing = find_existing_discussion(title, slug, term_hash)
    if existing:
        print(f"  Discussion already exists: {existing}")
        return True
    if not wait_for_live(f"{post_url}/"):
        print(f"  ERROR: {post_url}/ did not return HTTP 200; skipping creation")
        return False
    body = (
        f"A new blog post is up: **[{title}]({post_url})**\n\n"
        "Read it and join the conversation below!\n\n"
        f"<!-- sha1: {term_hash} -->"
    )
    data = graphql(
        """
        mutation($repoId: ID!, $catId: ID!, $title: String!, $body: String!) {
          createDiscussion(input: {
            repositoryId: $repoId
            categoryId: $catId
            title: $title
            body: $body
          }) {
            discussion { url }
          }
        }
        """,
        {
            "repoId": REPO_ID,
            "catId": CATEGORY_ID,
            "title": title,
            "body": body,
        },
    )
    print(f"  Discussion created: {data['createDiscussion']['discussion']['url']}")
    return True


def main():
    if not os.environ.get("GH_TOKEN"):
        print(
            "No discussions token is available (aurorabot app or "
            "AURORA_DISCUSSIONS_TOKEN) - skipping discussion creation. "
            "See GISCUS_SETUP.md."
        )
        return 0

    files = new_blog_files()
    if not files:
        print("No new blog posts in this push")
        return 0
    print(f"Blog post files to check: {files}")

    failed = False
    for filepath in files:
        if not os.path.exists(filepath):
            print(f"File not found (deleted?): {filepath}")
            continue
        parsed = parse_post(filepath)
        if parsed is None:
            continue
        title, slug = parsed
        print(f"\nProcessing: {filepath}\n  Title: {title}\n  Slug:  {slug}")
        try:
            if not create_discussion(title, slug):
                failed = True
        except RuntimeError as err:
            print(f"  ERROR: {err}")
            failed = True
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
