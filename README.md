# Issue connector — interview practice starter

You inherit a working but incomplete Python connector. Read `TASKS.md` for customer requirements and `API.md` for the fictional partner API. All records are synthetic. Do not implement the solutions before starting your timed practice.

## Windows PowerShell setup

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Terminal 1: `python mock_api.py`

Terminal 2:

```powershell
$env:ISSUE_API_TOKEN = 'practice-token'
.\.venv\Scripts\python.exe extractor.py --output issues.json
```

The starter exports 10 records and baseline tests should pass. Feature acceptance checks deliberately fail until you implement the tasks. They launch their own temporary local API and do not require terminal 1:

```powershell
.\.venv\Scripts\python.exe verify_features.py 1
```

Change the number to 2, 3 or 4 as you progress. Use `python` directly if dependencies are already installed. On macOS/Linux replace the venv executable with `.venv/bin/python` and set `export ISSUE_API_TOKEN=practice-token`.

CI runs baseline tests on push and PR. Add your own feature tests as part of the assessment. The mock API listens only on loopback; no real credentials, accounts or API usage charges are required.
