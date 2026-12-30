# CodeSentinel — AI Code Reviewer & Scorecard

CodeSentinel is a Python prototype for an AI-powered code reviewer and security
scorecard. It reads a Python file as text, checks the input, and writes a JSON
report without executing the source code. Two separate scripts fetch public
repository information and list pull requests from GitHub.

The goal is to compare how well AI models detect bugs and security vulnerabilities
in code changes. See the [development log](PROGRESS.md) for completed work.

**Current prototype:** The issue, severity, suggestion, and score are fixed examples.
Only the file name changes with the input. A score of 85 says nothing about the
security of the file. AI analysis is planned.

## Quick start

Open PowerShell in the project folder. The reviewer uses Python 3 and the
standard library (`json` and `sys`). No third-party packages or API keys are
required.

Create a virtual environment once. Skip this step if `.venv` already exists.

```powershell
py -m venv .venv
```

Run the reviewer from the project folder so the relative paths resolve correctly.

```powershell
.\.venv\Scripts\python.exe reviewer.py
```

The script prints the source text and sample findings, then displays
`Review report saved successfully!`. To inspect the saved report, run

```powershell
Get-Content .\reports\review_report.json
```

## Choose a different file

The reviewer prints the entire input file. Use samples free of secrets,
especially when sharing terminal output or screenshots.

Edit the `file_path` line near the top of [reviewer.py](reviewer.py), save the
script, and run it again. The default is

```python
file_path = "samples/example.py"
```

Use a UTF-8 text file with a lowercase `.py` extension. The reviewer checks the
extension and content length after trimming whitespace. It does not check Python
syntax.

| Input | Result | Exit code |
| --- | --- | --- |
| Nonempty Python file | Prints the source and replaces the JSON report | 0 |
| Missing Python file | Reports that the file was not found | 1 |
| File name without a `.py` extension | Reports an unsupported file type | 1 |
| Empty file or whitespace only | Reports an empty file | 1 |

If validation fails, the previous report stays on disk. Check the terminal
message before treating an existing report as the result of the latest run.

## Sample report

Running the reviewer with [samples/example.py](samples/example.py) produces
`reports/review_report.json`.

```json
{
    "file_name": "samples/example.py",
    "security_score": 85,
    "total_issues": 1,
    "issue": "Missing Input Validation",
    "severity": "Medium",
    "suggestion": "Validate input before processing"
}
```

## Explore the GitHub API

Use the same virtual environment. The examples use public data and require
an internet connection. No GitHub token is needed.

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe repo_info.py
.\.venv\Scripts\python.exe fetch_prs.py
```

- [repo_info.py](repo_info.py) displays the owner, language, stars, forks,
  open issue count, visibility and URL for CodeSentinel. GitHub includes
  open pull requests in the open issue count.
- [fetch_prs.py](fetch_prs.py) lists up to five open pull requests from
  `python/cpython`. Change the repository in `url` and the `state` and
  `per_page` values in `params` to explore another set of pull requests.

These scripts print metadata. They do not send changes to the reviewer.

### How data moves through the client

1. Each script passes a URL and optional query parameters to
   [get_json()](api_client.py).
2. Requests sends an HTTPS GET with a 10-second connection and read timeout.
   The client checks the HTTP status before parsing the response body.
3. The caller receives a dictionary for a repository or a list for pull
   requests. An empty list means the query succeeded with no matches.
4. On a request error, HTTP error or invalid JSON, the client prints a
   message and returns `None`. A JSON null response also triggers an error.
5. Both scripts validate the fields they display. They exit with code 1 on
   failure and 0 on success, including an empty list. Missing authors and
   unspecified repository languages appear as `Unknown`.

### Run the offline tests

Use Python 3.11 or newer for the test suite. After installing the dependencies,
run the following from the project root.

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

The tests replace the network call so they consume no GitHub API quota.
They use Requests to check HTTP status codes and parse sample responses.

## Project structure

```text
CodeSentinel/
|-- reviewer.py              # Input checks and JSON report generation
|-- api_client.py            # Shared GET requests and error handling
|-- repo_info.py             # Repository summary
|-- fetch_prs.py             # Pull request listing
|-- requirements.txt         # Pinned API dependencies
|-- samples/
|   `-- example.py           # Default input
|-- reports/
|   |-- .gitkeep             # Keeps the output folder in Git
|   `-- review_report.json   # Generated on success and ignored by Git
|-- tests/
|   |-- test_api_client.py   # Offline tests for get_json()
|   `-- test_summaries.py    # Output validation and exit codes
|-- .env.example             # Safe configuration template
|-- .gitignore
|-- PROGRESS.md              # Development log
`-- README.md
```

## Local configuration

The current script reads no environment variables. Leave `.env.example`
free of real values. Keep any future credentials in a local `.env` file
and check staged changes before committing.

## Planned improvements

- Use AI to identify issues and cite the affected lines of code.
- Calculate a security score from the findings and explain each deduction.
- Show findings and score changes over time in a dashboard.
