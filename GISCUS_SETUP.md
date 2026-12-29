# Blog comments with Giscus

Every blog post page shows a Giscus comment widget tied to a GitHub
Discussion in the [Announcements category of ublue-os/aurora](https://github.com/ublue-os/aurora/discussions).
Readers comment with their GitHub account, either in the widget on the
post or directly in the discussion, and maintainers moderate on GitHub.

This works in both directions:

- A new post gets its discussion automatically (no manual discussion and
  no manual `## [Discussion](...)` link in the post afterwards). The
  `Open Discussion on New Blog Post` workflow runs after the site is
  deployed and creates the discussion, titled with the post title and
  linking back to the post.
- The widget on the post page shows that same discussion, so comments
  made on the blog and on GitHub are one thread.

## How a post is matched to its discussion

Giscus is configured in `src/components/GiscusComments/index.tsx` with:

- repository `ublue-os/aurora`
  (ID `R_kgDONaqTfw`)
- category `Announcements` (ID `DIC_kwDONaqTf84ClFj1`)
- mapping `specific`, term = the post slug, strict matching on

With strict matching, Giscus looks for the SHA-1 hash of the slug in
discussion bodies. The workflow puts that hash in the body of the
discussion it creates:

```html
<!-- sha1: <sha1-of-the-slug> -->
```

The slug is used instead of the URL path or the title because it is the
same on the English and French versions of a post, so both locales show
the same discussion. Do not change a published post's slug, or its
discussion will no longer be found.

If the workflow has not created a discussion (for example before the
token below is configured), Giscus creates one titled with the slug the
first time a signed-in reader comments or reacts. That discussion is
used from then on; the workflow checks for it by hash, by exact title,
and by a link to the post URL in the body before creating anything, so
it will not duplicate it.

## One-time setup in the aurora repository

Discussions are already enabled in `ublue-os/aurora`. Two things still
need a maintainer with admin access to that repository:

1. Install the [Giscus GitHub App](https://github.com/apps/giscus) on
   `ublue-os/aurora`, so visitors can comment and react through the
   widget.

2. Make a token with **Discussions: read and write** on
   `ublue-os/aurora` available to the workflow. The default
   `GITHUB_TOKEN` of a workflow can only write to the repository the
   workflow runs in, which is why a separate token is needed to create
   discussions in `ublue-os/aurora`. The workflow tries these in order:

   - The **aurorabot** GitHub App already installed on
     `ublue-os/aurora` (it also handles the backport PRs): grant it
     Discussions read/write permission and store its credentials as the
     `AURORABOT_APP_ID` and `AURORABOT_PRIVATE_KEY` repository secrets
     in `ublue-os/aurora-docs`. This is the preferred option, since no
     personal access token is involved.
   - A fine-grained personal access token scoped to `ublue-os/aurora`
     only, with **Discussions: read and write** permission, stored as
     the `AURORA_DISCUSSIONS_TOKEN` repository secret in
     `ublue-os/aurora-docs` (Settings, Secrets and variables, Actions).

   Until one of them is configured, the workflow logs that it is
   skipping and finishes successfully; nothing breaks, discussions are
   just created lazily by Giscus on first comment as described above.

## Not a duplicate of the Mastodon announcement

`pages.yml` already posts an announcement to Mastodon when a new blog
post is merged. That job announces the post on social media; this
feature opens a GitHub Discussion under the post so readers can comment.
They write to different places and do not replace each other.

## Writing a new post

Nothing extra is needed. Keep the `slug` in the frontmatter (all posts
have one) and merging the post to `main` is enough: after the deploy,
the workflow opens the discussion. There is no need to open a discussion
by hand or to add a discussion link to the post.

To turn comments off for a single post, add `comments: false` to its
frontmatter. The widget is hidden and the workflow skips that post:

```yaml
---
title: "Example post"
slug: example-post
comments: false
---
```

Drafts (`draft: true`) are also skipped by the workflow.

## Backfilling older posts

Older posts already have manually created announcement discussions,
linked at the bottom of the post (for example
`## [Discussion](https://github.com/ublue-os/aurora/discussions/2127)`).
Those discussions have human titles and no slug hash in the body, so
the widget on those pages does not find them yet and would start a
separate thread on first comment. Two options, per post:

1. Link the existing discussion to the widget (keeps the existing
   comment history): edit the discussion body on GitHub and append the
   hash line. Compute it with
   `printf %s '<slug>' | sha1sum`, then add, for example:

   ```html
   <!-- sha1: 3e83084930dd8ac6ca0d65b8ec4531e8db1f63f0 -->
   ```

   (that value is the hash for the slug `aurora-spring26-update`).
   Afterwards the widget shows the existing discussion. The manual
   discussion link at the bottom of the post can then be removed, but
   leaving it is harmless.

2. Let the workflow create a fresh discussion: run the
   `Open Discussion on New Blog Post` workflow manually from the
   Actions tab, optionally with a single `blog_file` such as
   `blog/2025-11-11-hello-aurora-blog.md` (empty means every post).
   Only do this for posts that have no manual discussion yet, or
   accept that readers will see both the old manual thread and the new
   widget thread; in that case prefer option 1, or add
   `comments: false` to the post and keep the manual link.

## Files involved

- `src/components/GiscusComments/index.tsx` - the widget, with the
  repository and category IDs above.
- `src/theme/BlogPostItem/Footer/index.tsx` - renders the widget below
  the post footer, only on the individual post page (never in the blog
  list), unless the post sets `comments: false`.
- `.github/workflows/open-discussion.yml` and
  `.github/scripts/open_discussion.py` - create the discussion for new
  posts in `ublue-os/aurora` after a successful deploy, or on manual
  dispatch. Keep the repository and category IDs in the script in sync
  with the component.
