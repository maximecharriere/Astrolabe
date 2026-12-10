"""Settings shared by all tools, read from the .env file at the repo root."""

import os
import sys
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]

# Real env vars take precedence over the .env file
load_dotenv(ROOT / ".env")


def env(name, default=None, required=False):
    v = os.environ.get(name, default)
    if required and not v:
        sys.exit(f"Missing env var {name}")
    return v
