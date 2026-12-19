import type { ReactElement } from "react";
import Footer from "@theme-original/BlogPostItem/Footer";
import type FooterType from "@theme/BlogPostItem/Footer";
import type { WrapperProps } from "@docusaurus/types";
import { useBlogPost } from "@docusaurus/plugin-content-blog/client";
import GiscusComments from "@site/src/components/GiscusComments";

type Props = WrapperProps<typeof FooterType>;

export default function BlogPostItemFooterWrapper(props: Props): ReactElement {
  const { metadata, isBlogPostPage } = useBlogPost();

  // Only show comments on the individual post page, not in the blog list,
  // and allow a post to opt out with `comments: false` in its frontmatter.
  const showComments =
    isBlogPostPage && metadata.frontMatter.comments !== false;

  return (
    <>
      <Footer {...props} />
      {showComments && <GiscusComments />}
    </>
  );
}
