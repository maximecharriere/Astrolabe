"""Access to the C411 tracker API with a logged-in browser cookie.

Config (env vars or .env):
  C411_BASE        default https://c411.org
  C411_COOKIE      full Cookie header copied from a logged-in browser
  C411_USER_AGENT  must match the browser's UA if the cookie includes cf_clearance
  C411_APIKEY      optional, sent as Bearer token
"""

import sys

import requests

from common.config import env


def base_url():
    return env("C411_BASE", "https://c411.org").rstrip("/")


def site_headers():
    # cf_clearance-style cookies are tied to the browser's User-Agent, so allow overriding it
    h = {"User-Agent": env("C411_USER_AGENT", "Mozilla/5.0")}
    if env("C411_APIKEY"):
        h["Authorization"] = f"Bearer {env('C411_APIKEY')}"
    if env("C411_COOKIE"):
        h["Cookie"] = env("C411_COOKIE")
    return h


def get_json(path, headers, params=None):
    """GET {C411_BASE}{path} and return the decoded JSON, exiting on any error."""
    r = requests.get(f"{base_url()}{path}", headers=headers, timeout=60, params=params)
    try:
        r.raise_for_status()
        return r.json()
    except Exception:
        sys.exit(f"{path} failed (HTTP {r.status_code}): {r.text[:300]}")
