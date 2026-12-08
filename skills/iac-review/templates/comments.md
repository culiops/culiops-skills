# Review comments (paste-ready)

Written beside the record as `<record name>-comments.md` and printed in the final message. Local, never committed.
The operator posts these. iac-review never posts, approves, requests changes or merges.
The markdown renders on GitHub and GitLab. Each finding keeps its evidence label, so the author can check it. Drop any sub-heading with nothing under it, except `### Verdict`.

## Summary comment

### Verdict

<`Request changes` | `Comment` | `Approve with comments`>: <one-line reason>.

### Blocking

1. <finding>. Evidence: <labels>. Ask: <the change that clears it>.

### Should fix

1. <finding>. Evidence: <labels>. Ask: <change>.

### Activated by this PR

<Gaps that existed before and that this PR newly connects to cost or exposure. The ask is a cap within this repo's reach, not a fix to another team's layer.>

### Pre-existing (for the owner)

<Unchanged gaps. Not blocking. Name the owner, or ask who it is.>

### Questions for the author

1. <A fact no read could reach, and why it matters.>

### Better way

1. <Suggestion>. Evidence: <`code:` or `docs:`>. Trade-off: <effort, risk, cost>.

## Line comments

One per finding that anchors to a changed or cited line, and nothing else (no "looks fine" notes), in this format:

`path:line` — <body: what is wrong, the evidence label, the ask>
