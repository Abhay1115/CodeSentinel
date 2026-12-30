# CodeSentinel development log

## Day 1 — Python prototype

- Read a Python file as text and handled missing, unsupported and empty inputs.
- Wrote a JSON report with sample findings and a fixed score.

## Day 2 — Git and GitHub

Published the Python prototype and merged [PR #1](https://github.com/Abhay1115/CodeSentinel/pull/1)
after reviewing a one-line change to the sample greeting.

### Repository setup and privacy

- Verified the Git installation and global identity settings, then set `main` as the default branch.
- Created the public [CodeSentinel repository](https://github.com/Abhay1115/CodeSentinel),
  initialized Git locally and connected the two through `origin`.
- Configured a repository-specific GitHub `noreply` address and verified that all three
  commits through the merge used `noreply` addresses for both author and committer.
- Updated the README, added `tests/.gitkeep` and created this log and a credential-free
  `.env.example` template. Verified that Git ignores local environment files, the virtual
  environment and generated JSON reports while tracking the template.

### Prototype checks and first push

- Retained the Day 1 reviewer and sample. Seven checks passed, covering the
  greeting, JSON output, missing files, empty files, whitespace-only files, unsupported
  extensions and reading Python input without executing it.
- Compared `git diff` with `git diff --cached`, reviewed the eight staged files and
  pushed the [initial commit](https://github.com/Abhay1115/CodeSentinel/commit/3b243a378e0d196bb4d71dff72cc3f952c76fb32)
  to GitHub. Set local `main` to track `origin/main`.

### First pull request

- Created `feature/sample-greeting` and changed `samples/example.py` to use an f-string.
  The diff showed one deletion and one insertion. The reviewer and report format stayed unchanged.
- Confirmed that staging alone leaves the remote branch unchanged. Committed the edit
  (`ff288c4`), pushed the feature branch and verified its upstream tracking.
- Reviewed the changed file on GitHub and ran the submitted sample. It printed `Welcome to CodeSentinel!`.
- Compared merge, squash and rebase strategies. Used a merge commit (`9fc2808`) to
  preserve the feature commit and show where the branch joined `main`.
- Fast-forwarded local `main`, ran the merged sample again and deleted the merged
  branch locally and on GitHub. Verified that all three commits remained on `main`.

## Day 3 — HTTP and the GitHub API

- Inspected response headers, status codes and rate limits. Parsed repository
  JSON into a dictionary and read the owner's username from a nested field.
- Built two examples on `feature/api-client`. `repo_info.py` summarizes
  CodeSentinel and `fetch_prs.py` uses query parameters to list up to five
  open CPython pull requests.
- Moved the shared request and JSON parsing logic into `get_json()`. Both
  scripts distinguish a failed request (`None`) from an empty result (`[]`).
- Verified both scripts against GitHub and checked that a missing repository
  produced a handled HTTP 404.
- Passed nine offline tests covering successful responses, query parameters,
  empty results, timeouts, connection failures, invalid URLs, HTTP 404 and
  500 responses, and malformed JSON returned with HTTP 200.
- Pinned dependencies in `requirements.txt` and documented setup, data flow
  and test commands in the README.
- Reviewed [PR #2](https://github.com/Abhay1115/CodeSentinel/pull/2) and
  reproduced crashes on missing fields and null authors. Added response
  checks, an unknown-author fallback and nonzero exit codes on failure.
- Added seven regression tests. All 16 offline tests passed and both
  scripts retrieved live GitHub data after the fixes.
