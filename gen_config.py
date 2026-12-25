from utils import Json

CONFIG_FILE = "config.json"
REQUIRED_COOKIES = ("sessionid", "csrftoken")

def _load_config() -> dict:
    try:
        config = Json.load_nowait(CONFIG_FILE)
    except (FileNotFoundError, ValueError):
        return {}
    return config if isinstance(config, dict) else {}

def parse_cookies(raw_cookies: str) -> dict[str, str]:
    cookies = {}
    for cookie in raw_cookies.split(";"):
        key, sep, value = cookie.partition("=")
        if sep and key.strip():
            cookies[key.strip()] = value.strip()
    return cookies

def is_configured() -> bool:
    config = _load_config()
    cookies = config.get("cookies") or {}
    headers = config.get("headers") or {}
    return (
        all(cookies.get(name) for name in REQUIRED_COOKIES)
        and bool(headers.get("x-csrftoken"))
        and bool(headers.get("x-ig-app-id"))
    )

def gen_CONFIG():
    # Only the account fields are written here, configs/config.py fills in the other defaults.
    config = _load_config()

    while True:
        cookies = parse_cookies(input("Your Cookies: "))
        missing = [name for name in REQUIRED_COOKIES if not cookies.get(name)]
        if not missing:
            break
        print(f"Missing cookies: {', '.join(missing)}. Paste the whole Cookie header.")

    app_id = ""
    while not app_id:
        app_id = input("Your X-IG-APP-ID: ").strip()

    config["cookies"] = cookies
    config["headers"] = {
        **(config.get("headers") or {}),
        "x-csrftoken": cookies["csrftoken"],
        "x-ig-app-id": app_id,
    }

    Json.dump_nowait(CONFIG_FILE, config)

if __name__ == "__main__":
    gen_CONFIG()
