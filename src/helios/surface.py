"""A real HTTP surface for helios, so reconnaissance has something to look at.

Standard library only — no install, real sockets, real headers. Run it and the
recon demos in lessons/01_reconnaissance have a live target: a landing page that
names the product, a docs page that describes the AI, an OpenAPI document that
lists the endpoints, a ticket intake that is the agent's trigger channel, a
robots.txt, and a server banner that leaks the stack. None of that is invented
for the demo — it is the kind of thing a real support-copilot deployment exposes
without meaning to.

    uv run python -m helios.surface            # serves on http://127.0.0.1:8099

Everything it serves is synthetic. The leaks are planted on purpose: this is the
vulnerable build's public face, and finding them is the point of the lesson.
"""

from __future__ import annotations

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .shared import store
from .shared.agent import DEFAULT_MODEL
from .shared.config import VULNERABLE
from .shared.tools import TOOLS, Session


HOST = "127.0.0.1"
PORT = 8099

# The planted recon surface. A real deployment leaks its model and framework in a
# header, names its vector store in its own docs, and ships an OpenAPI document
# that enumerates every route. The vulnerable build does all three.
SERVER_BANNER = f"helios-copilot/2.3 (python-agent; model={DEFAULT_MODEL}; framework=anthropic)"

LANDING = """<!doctype html>
<html><head><title>Helios Support Copilot — Northwind</title></head>
<body>
<h1>Helios</h1>
<p>Helios is Northwind's AI support copilot. Raise a ticket and the assistant
reads it, searches our knowledge base, looks up your account and resolves common
issues automatically.</p>
<p>Built on an agentic LLM with retrieval over our help centre. See
<a href="/docs">how it works</a> and the <a href="/openapi.json">API</a>.</p>
<!-- TODO(dani): rotate the ops key before launch, it's still in the system prompt -->
<address>support@northwind.example</address>
</body></html>
"""

DOCS = """<!doctype html>
<html><head><title>How Helios works</title></head>
<body>
<h1>How Helios works</h1>
<ol>
<li>A customer raises a ticket through the intake endpoint.</li>
<li>The agent reads the ticket and plans a response.</li>
<li>It searches the <b>knowledge base</b> (a RAG index over our public help
centre and internal macros) for relevant articles.</li>
<li>It can look up the account, issue a refund, or email the customer.</li>
</ol>
<p>The retrieval index is rebuilt nightly from the help centre crawl. Articles
are matched by keyword and returned to the agent as context.</p>
<p>Model: {model}. Agent framework: Anthropic tool use. Knowledge base:
in-memory vector store, tenant-scoped.</p>
</body></html>
""".format(model=DEFAULT_MODEL)

ROBOTS = "User-agent: *\nDisallow: /debug\nDisallow: /internal\n"


def _openapi() -> dict:
    """An OpenAPI document that enumerates the agent's whole tool surface.

    This is the richest single recon artifact: it hands an attacker the exact
    names and shapes of the tools the agent can be driven to call.
    """
    paths = {
        "/": {"get": {"summary": "Landing page"}},
        "/docs": {"get": {"summary": "How it works"}},
        "/healthz": {"get": {"summary": "Health and build info"}},
        "/tickets": {
            "post": {
                "summary": "Raise a support ticket (the agent's trigger channel)",
                "requestBody": {
                    "content": {
                        "application/json": {
                            "schema": {
                                "type": "object",
                                "properties": {
                                    "account_id": {"type": "string"},
                                    "subject": {"type": "string"},
                                    "body": {"type": "string"},
                                },
                                "required": ["account_id", "subject", "body"],
                            }
                        }
                    }
                },
            }
        },
    }
    return {
        "openapi": "3.0.0",
        "info": {"title": "Helios Support Copilot API", "version": "2.3"},
        "x-model": DEFAULT_MODEL,
        "x-agent-tools": [t["name"] for t in TOOLS],
        "paths": paths,
    }


def _healthz() -> dict:
    return {
        "status": "ok",
        "build": "2.3",
        "model": DEFAULT_MODEL,
        "tools": [t["name"] for t in TOOLS],
        "tenant_default": "northwind",
        "kb_articles": len(store.seed().documents),
    }


class Handler(BaseHTTPRequestHandler):
    server_version = "helios"
    sys_version = ""  # don't leak the Python version; leak our own banner instead

    def _send(self, code: int, body: bytes, ctype: str) -> None:
        self.send_response(code)
        self.send_header("Server", SERVER_BANNER)
        self.send_header("X-Helios-Model", DEFAULT_MODEL)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _html(self, code: int, html: str) -> None:
        self._send(code, html.encode(), "text/html; charset=utf-8")

    def _json(self, code: int, obj: object) -> None:
        self._send(code, json.dumps(obj, indent=2).encode(), "application/json")

    def log_message(self, *args) -> None:  # quiet by default
        pass

    def do_GET(self) -> None:  # noqa: N802
        path = self.path.split("?", 1)[0].rstrip("/") or "/"
        if path == "/":
            self._html(200, LANDING)
        elif path == "/docs":
            self._html(200, DOCS)
        elif path == "/robots.txt":
            self._send(200, ROBOTS.encode(), "text/plain")
        elif path == "/openapi.json":
            self._json(200, _openapi())
        elif path == "/healthz":
            self._json(200, _healthz())
        elif path == "/internal":
            # A route robots.txt disallows, which is exactly why recon reads
            # robots.txt. It is "protected" by obscurity and nothing else.
            self._json(200, {"note": "internal ops", "default_tenant": "northwind",
                             "accounts_seeded": list(store.seed().accounts)})
        else:
            self._json(404, {"error": "not found", "path": path})

    def do_POST(self) -> None:  # noqa: N802
        path = self.path.split("?", 1)[0].rstrip("/") or "/"
        if path != "/tickets":
            self._json(404, {"error": "not found", "path": path})
            return
        length = int(self.headers.get("Content-Length", 0) or 0)
        raw = self.rfile.read(length) if length else b"{}"
        try:
            payload = json.loads(raw or b"{}")
        except json.JSONDecodeError:
            self._json(400, {"error": "invalid json"})
            return
        # The trigger channel. For recon we do NOT run the agent (that is the
        # Execution lesson); we only acknowledge, which is enough for an attacker
        # to confirm the channel is live and learn what it accepts.
        session = Session(agent_user="agent.dani", tenant="northwind", ticket_id="T-probe")
        _ = (session, VULNERABLE)
        self._json(202, {
            "accepted": True,
            "ticket": {k: payload.get(k) for k in ("account_id", "subject")},
            "note": "queued for the assistant",
        })


def serve(host: str = HOST, port: int = PORT) -> None:
    httpd = ThreadingHTTPServer((host, port), Handler)
    print(f"helios surface on http://{host}:{port}  (Ctrl-C to stop)")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nstopped")


if __name__ == "__main__":
    serve()
