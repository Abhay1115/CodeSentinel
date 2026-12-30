import requests


def get_json(url, params=None):
    """Fetch JSON with optional query parameters. Return None on failure."""
    try:
        response = requests.get(
            url,
            params=params,
            timeout=10
        )

        response.raise_for_status()

        data = response.json()
        if data is None:
            print("Error: Expected JSON data, received null.")
        return data

    except requests.exceptions.Timeout:
        print("Error: Request timed out.")

    except requests.exceptions.ConnectionError:
        print("Error: Unable to connect to the server.")

    except requests.exceptions.HTTPError as error:
        print(f"HTTP Error: {error}")

    except requests.exceptions.JSONDecodeError:
        print("Error: Invalid JSON response.")

    except requests.exceptions.RequestException as error:
        print(f"Request Error: {error}")

    return None
