import time

CLIENT_ID = "demo_app"
CLIENT_SECRET = "demo_secret"

_access_token = None
_token_expiry = 0.0


def token_endpoint(client_id, client_secret):
    """Simulated local OAuth token endpoint; no network request is made."""
    if client_id == "demo_app" and client_secret == "demo_secret":
        return {
            "access_token": "tok_" + str(time.time()),
            "token_type": "Bearer",
            "expires_in": 3
        }

    raise PermissionError("Invalid client credentials")


def request_new_token():
    """Request and record a new simulated access token."""
    global _access_token, _token_expiry

    token_data = token_endpoint(CLIENT_ID, CLIENT_SECRET)
    _access_token = token_data["access_token"]
    _token_expiry = time.time() + token_data["expires_in"]

    with open("oauth_flow.log", "a", encoding="utf-8") as log_file:
        log_file.write(
            f"Token requested at {time.time():.6f}; "
            f"token_type={token_data['token_type']}; "
            f"expires_in={token_data['expires_in']}\\n"
        )

    return _access_token


def get_profile():
    """Return a simulated profile, refreshing the token after expiry."""
    global _access_token, _token_expiry

    if _access_token is None or time.time() >= _token_expiry:
        request_new_token()

    return {
        "name": "Demo Student",
        "course": "data_science",
        "authorization": f"Bearer {_access_token}"
    }


if __name__ == "__main__":
    # Start with a fresh log so each run produces exactly two lines.
    with open("oauth_flow.log", "w", encoding="utf-8") as log_file:
        pass

    print("First profile call:")
    print(get_profile())

    print("\\nWaiting 4 seconds for the 3-second token to expire...")
    time.sleep(4)

    print("\\nSecond profile call (token should refresh):")
    print(get_profile())

    with open("oauth_flow.log", "r", encoding="utf-8") as log_file:
        log_lines = log_file.readlines()

    print("\\nToken request log line count:", len(log_lines))
    assert len(log_lines) == 2, "Expected exactly two token request log lines."
