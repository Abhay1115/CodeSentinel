from api_client import get_json

url = "https://api.github.com/repos/Abhay1115/CodeSentinel"
data = get_json(url)

if data is not None:
    print("========== Repository Information ==========")


    print(f"Repository Name: {data['name']}")
    print(f"Owner: {data['owner']['login']}")
    print("Language:", data["language"])
    print("Stars:", data["stargazers_count"])
    print("Forks:",data["forks_count"])
    print("Open Issues:",data["open_issues_count"])
    print("Private:",data["private"])
    print("Repository URL:",data["html_url"])
    print("============================================")
