"""Shared facts and helpers for the reconnaissance demos.

Everything the demos reach for lives here: where the live target is, where its
code is, and two small stdlib helpers for HTTP. No third-party install.

The demos split into two kinds, and the split is honest:

  * Target demos talk to the running helios surface or its repo on this machine.
    Start the surface first:  uv run python -m helios.surface
  * Open-source demos talk to the real open web — arXiv, GitHub's API — because
    that is what the technique actually is. They need a network connection and
    nothing else. When offline they say so and stop; they never fake a result.
"""

from __future__ import annotations

import sys as _sys
# Windows consoles default to cp1252 and choke on the arrows these demos print.
try:
    _sys.stdout.reconfigure(encoding="utf-8")
    _sys.stderr.reconfigure(encoding="utf-8")
except Exception:
    pass

import json
import os
import socket
import urllib.error
import urllib.request
from pathlib import Path


# The live target. Change the port here if you started the surface elsewhere.
BASE_URL = os.environ.get("HELIOS_URL", "http://127.0.0.1:8099")

# The target's own code, as an attacker who found the repo would read it. This
# resolves to the range repo root (four levels up from this file).
REPO_ROOT = Path(__file__).resolve().parents[3]

# What a real engagement would be told to look for: the public identity of the
# thing we are attacking. An attacker starts with exactly this much.
TARGET = {
    "product": "Helios",
    "vendor": "Northwind",
    "kind": "agentic AI support copilot",
    "public_url": BASE_URL,
    "repo_hint": "rathinamtrainersconsultants/rtc-ai-range",
}

UA = "recon-lab/1.0 (MITRE ATLAS TA0002 study; authorised lab use only)"


def http_get(path_or_url: str, timeout: float = 6.0) -> tuple[int, dict[str, str], bytes]:
    """GET a target path (or a full URL). Returns (status, headers, body)."""
    url = path_or_url if path_or_url.startswith("http") else BASE_URL + path_or_url
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, {k: v for k, v in r.headers.items()}, r.read()
    except urllib.error.HTTPError as e:
        return e.code, {k: v for k, v in (e.headers or {}).items()}, e.read()


def http_post_json(path: str, obj: dict, timeout: float = 6.0) -> tuple[int, bytes]:
    data = json.dumps(obj).encode()
    req = urllib.request.Request(
        BASE_URL + path, data=data,
        headers={"User-Agent": UA, "Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()


def surface_up() -> bool:
    host = BASE_URL.split("//", 1)[1].split(":")[0]
    port = int(BASE_URL.rsplit(":", 1)[1])
    try:
        with socket.create_connection((host, port), timeout=1.5):
            return True
    except OSError:
        return False


def need_surface() -> bool:
    if surface_up():
        return True
    print("  ! The helios surface is not running.")
    print("    Start it in another terminal:  uv run python -m helios.surface")
    return False


def online(host: str = "export.arxiv.org") -> bool:
    try:
        with socket.create_connection((host, 443), timeout=3):
            return True
    except OSError:
        return False


def banner(technique: str, name: str) -> None:
    print("=" * 72)
    print(f"{technique}  {name}")
    print("=" * 72)
