from firstock.Variables.common_imports import *

# Reports can be slow to generate
REPORT_TIMEOUT = 60


def post_report(url, userId, params=None):
    """
    Send a Reports API request using the jKey saved at login.

    Parameters that are None are left out, so the API applies its own default.

    :return: The API response, for both success and failure.
    """
    try:
        with open(CONFIG_PATH) as file:
            config_data = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return not_logged_in_user()

    if userId not in config_data:
        return not_logged_in_user()

    payload = {
        "userId": userId,
        "jKey": config_data[userId]['jKey']
    }
    for key, value in (params or {}).items():
        if value is not None:
            payload[key] = value

    # No automatic retry: reports are limited to one request per minute and
    # 8 per day, and repeating an add can record the same trade twice.
    try:
        return requests.post(url, json=payload, timeout=REPORT_TIMEOUT).json()
    except (requests.RequestException, ValueError) as e:
        return {"status": "failed", "message": str(e)}
