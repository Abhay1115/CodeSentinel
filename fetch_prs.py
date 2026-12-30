from api_client import get_json


def valid_pull_request(pr):
    if not isinstance(pr, dict) or type(pr.get("number")) is not int:
        return False

    user = pr.get("user")
    if user is not None and not isinstance(user, dict):
        return False
    fields = ("title", "state", "created_at", "html_url")
    return all(isinstance(pr.get(key), str) for key in fields)


def main():
    url = "https://api.github.com/repos/python/cpython/pulls"
    params = {"state": "open", "per_page": 5}
    pull_requests = get_json(url, params=params)
    if pull_requests is None:
        return 1

    if not isinstance(pull_requests, list) or not all(
        valid_pull_request(pr) for pr in pull_requests
    ):
        print("Error: Unexpected pull request data.")
        return 1

    print(f"========== {params['state'].upper()} PULL REQUESTS ==========")
    print(f"Total PRs fetched: {len(pull_requests)}")

    if not pull_requests:
        print("No matching pull requests found.")

    for pr in pull_requests:
        author = pr.get("user") or {}
        print(f"\nPR Number: #{pr['number']}")
        print(f"Title: {pr['title']}")
        print(f"Author: {author.get('login') or 'Unknown'}")
        print(f"State: {pr['state']}")
        print(f"Created At: {pr['created_at']}")
        print(f"URL: {pr['html_url']}")
        print("-" * 40)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
