from api_client import get_json


def valid_repository(data):
    if not isinstance(data, dict) or not isinstance(data.get("owner"), dict):
        return False

    counts = ("stargazers_count", "forks_count", "open_issues_count")
    return (
        isinstance(data.get("name"), str)
        and isinstance(data["owner"].get("login"), str)
        and isinstance(data.get("html_url"), str)
        and isinstance(data.get("private"), bool)
        and "language" in data
        and (data["language"] is None or isinstance(data["language"], str))
        and all(type(data.get(key)) is int for key in counts)
    )


def main():
    url = "https://api.github.com/repos/Abhay1115/CodeSentinel"
    data = get_json(url)
    if data is None:
        return 1
    if not valid_repository(data):
        print("Error: Unexpected repository data.")
        return 1

    print("========== Repository Information ==========")
    print(f"Repository Name: {data['name']}")
    print(f"Owner: {data['owner']['login']}")
    print(f"Language: {data['language'] or 'Unknown'}")
    print(f"Stars: {data['stargazers_count']}")
    print(f"Forks: {data['forks_count']}")
    print(f"Open Issues: {data['open_issues_count']}")
    print(f"Private: {data['private']}")
    print(f"Repository URL: {data['html_url']}")
    print("============================================")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
