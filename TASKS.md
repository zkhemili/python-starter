# Part 2 — Python & Git mock assessment

Suggested time: 45–60 minutes for tasks 1–3, 15 minutes for Git, stretch task optional. External resources are allowed for this mock; confirm AI permission for the real assessment. Work as if responding to an existing customer's integration requests. Use `API.md`, do not change `mock_api.py` or `verify_features.py` to make checks pass.

## Git exercise (required)

1. Clone your private starter repository into a new folder. Confirm the current branch, remote and clean working tree using Git commands.
2. Create a feature branch `feature/issue-export`. Make your changes there. Review the diff before committing. Use meaningful commits, push the branch and open a PR against `main` using GitHub CLI. Include a concise summary, testing evidence and assumptions in the PR body.
3. Inspect PR status and diff with the CLI. Add a second commit responding to a mock review request: add at least one test for null assignees or pagination and document failure behaviour. Push again; confirm the same PR updates. Do not merge until tests pass. Practise merging only in this personal practice repository.

## Feature 1 — Complete ingestion
Customer says the current extractor only returns 10 of 37 issues. Follow the documented next-page link until exhausted. Preserve the existing JSON output format and API ordering; do not hard-code totals or page counts. Keep authentication and timeouts. `python verify_features.py 1`

## Feature 2 — CSV export
The reporting team needs a spreadsheet-friendly export. Add a `--format` flag accepting `json` (default) and `csv`. CSV headers in this order: `key,title,status,project,assignee,updated_at`. Flatten nested fields; null assignee becomes an empty field. Respect `--output`; preserve ordering. `python verify_features.py 2`

## Feature 3 — Filtering
Add optional `--status` and `--project` arguments. Filter locally after fetching all pages; if both are present use AND. Status and project match exactly. Keep JSON and CSV output support and write headers even when no records match. `python verify_features.py 3`

## Feature 4 — Stretch: transient failures
When a request returns HTTP 429, honour integer `Retry-After` and retry that same page. Bound retries (e.g. 3), do not repeat already processed pages, and fail with a useful error when retries are exhausted. Other non-success responses should not silently produce a partial export. `python verify_features.py 4`

## Optional live API follow-up
On a new branch, write a separate script that retrieves public repositories from `https://api.github.com/orgs/atlassian/repos?per_page=100`, follows Link pagination, exports name/language/stargazers_count/updated_at to CSV and optionally uses a token from an environment variable. Use the GitHub REST API documentation. This task uses a real third-party API and is not auto-graded; results and limits change over time.

## Evaluation rubric
Correctness and completeness (40%), Git/PR workflow (20%), error handling and edge cases (20%), tests and clear code (15%), explanation of assumptions (5%). Passing the supplied checks is necessary but not sufficient: explain your decisions and test unusual inputs yourself.
