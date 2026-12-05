import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def get_json(path, params=None):
    """Fetch JSON from JSONPlaceholder; return data only for HTTP 200."""
    response = requests.get(
        f"{BASE_URL}{path}",
        params=params,
        timeout=10
    )

    if response.status_code == 200:
        return response.json()

    raise RuntimeError(
        f"API request failed with status code {response.status_code}"
    )


if __name__ == "__main__":
    print("Testing /todos/1:")
    try:
        print(get_json("/todos/1"))
    except RuntimeError as error:
        print("Error:", error)

    print("\nTesting /todos/9999:")
    try:
        print(get_json("/todos/9999"))
    except RuntimeError as error:
        print("Caught error:", error)
