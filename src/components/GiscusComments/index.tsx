import type { ReactElement } from "react";
import Giscus from "@giscus/react";
import { useBlogPost } from "@docusaurus/plugin-content-blog/client";
import { useColorMode } from "@docusaurus/theme-common";
import useDocusaurusContext from "@docusaurus/useDocusaurusContext";

// Comments are GitHub Discussions in ublue-os/aurora, not in this
// repository. The IDs below are the repository and its "Announcements"
// discussion category; keep them in sync with
// .github/scripts/open_discussion.py, which creates the matching
// discussion for each new blog post.
const REPO = "ublue-os/aurora";
const REPO_ID = "R_kgDONaqTfw";
const CATEGORY = "Announcements";
const CATEGORY_ID = "DIC_kwDONaqTf84ClFj1";

export default function GiscusComments(): ReactElement {
  const { colorMode } = useColorMode();
  const { i18n } = useDocusaurusContext();
  const { metadata } = useBlogPost();

  // The post slug is the Giscus search term. Unlike the pathname or the
  // (translated) title, it is identical on the English and French pages of
  // a post, so both locales share one discussion. With mapping="specific"
  // and strict matching, Giscus looks up the SHA-1 hash of this term in
  // discussion bodies; the open-discussion workflow puts that hash in the
  // body of the discussion it creates for a new post.
  const { slug } = metadata.frontMatter;
  const term =
    typeof slug === "string" && slug
      ? slug.replace(/^\//, "")
      : (metadata.permalink.split("/").filter(Boolean).pop() ?? metadata.title);

  return (
    <div style={{ marginTop: "2rem", marginBottom: "4rem" }}>
      <Giscus
        id="comments"
        repo={REPO}
        repoId={REPO_ID}
        category={CATEGORY}
        categoryId={CATEGORY_ID}
        mapping="specific"
        term={term}
        strict="1"
        reactionsEnabled="1"
        emitMetadata="0"
        inputPosition="top"
        theme={colorMode === "dark" ? "dark" : "light"}
        lang={i18n.currentLocale === "fr" ? "fr" : "en"}
        loading="lazy"
      />
    </div>
  );
}
