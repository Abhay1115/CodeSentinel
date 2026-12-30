from api_client import get_json

url = "https://api.github.com/repos/python/cpython/pulls"

params = {
    "state": "open",
    "per_page": 5
}

pull_requests = get_json(url, params=params)

if pull_requests is not None:
    print(f"========== {params['state'].upper()} PULL REQUESTS ==========")
    print(f"Total PRs fetched: {len(pull_requests)}")

    if not pull_requests:
        print("No matching pull requests found.")

    for pr in pull_requests:
        print(f"\nPR Number: #{pr['number']}")
        print(f"Title: {pr['title']}")
        print(f"Author: {pr['user']['login']}")
        print(f"State: {pr['state']}")
        print(f"Created At: {pr['created_at']}")
        print(f"URL: {pr['html_url']}")
        print("-" * 40)
