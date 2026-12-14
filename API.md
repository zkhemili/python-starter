# Partner API documentation (fictional)

Base URL: `http://127.0.0.1:8765`. `GET /health` requires no authentication.

`GET /v1/issues` requires `Authorization: Bearer <token>`; use `practice-token` for this local sandbox only. The extractor should read the token from `ISSUE_API_TOKEN`. Do not commit tokens or real credentials.

Query parameters: `page` (starts at 1), `per_page` (1–20, default 10). Response: `{ "items": [...], "next": "/v1/issues?page=2&per_page=10", "total": 37 }`. `next` is a relative URL or null at the end. Preserve API order. Each item contains `id`, `key`, `title`, `status`, `updated_at`, `assignee` (object with `name`, or null), `project` (object with `key`), and `estimate` (number or null). The mock API does not support server-side status/project filtering.

Responses: 200 success, 400 bad pagination, 401 missing/invalid token, 404 unknown route, 429 rate limit. The latter has `Retry-After` (integer seconds). To reproduce a one-off 429 on page 2, start `python mock_api.py --rate-limit-once`. Restart to repeat. All data is synthetic; no network account required.
