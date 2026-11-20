#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["mcp>=1.26,<2", "httpx>=0.28,<1"]
# ///
"""Command-line client for alphaXiv's MCP server (https://www.alphaxiv.org/docs/mcp).

The tool list is read from the server, so new or renamed tools work without changes here.

Auth, in order:
  1. ALPHAXIV_API_KEY, or the key in ~/.config/alphaxiv/api_key (alphaXiv Settings > API Keys).
  2. OAuth tokens cached by `alphaxiv.py login` in ~/.config/alphaxiv/oauth.json (refreshed automatically).

Examples:
  alphaxiv.py tools                                  # names and one-line descriptions
  alphaxiv.py schema discover_papers                 # full input schema of one tool
  alphaxiv.py discover --question "de novo structure generation from MS/MS" \\
      --keywords "mass spectrometry" "de novo" "molecular generation" --after 2025-11-01
  alphaxiv.py paper 2510.12345 [--full]              # AI report, or raw full text
  alphaxiv.py ask 2510.12345 "What is the training objective?" "Which benchmarks?"
  alphaxiv.py call get_hot_feed limit=50             # any tool; values parse as JSON, else string
  alphaxiv.py call discover_papers --json '{"keywords": [...], ...}'
"""

from __future__ import annotations

import argparse
import asyncio
import json
import os
import sys
import threading
from contextlib import AsyncExitStack
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, urlparse

SERVER_URL = "https://api.alphaxiv.org/mcp/v1"
CONFIG_DIR = Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config")) / "alphaxiv"
KEY_PATH = CONFIG_DIR / "api_key"
OAUTH_PATH = CONFIG_DIR / "oauth.json"
REDIRECT_PORT = 8765
REDIRECT_URI = f"http://127.0.0.1:{REDIRECT_PORT}/callback"
TIMEOUT_S = 180.0


class AuthMissing(RuntimeError):
    pass


def parse_assignments(items: list[str]) -> dict[str, Any]:
    """`k=v` pairs into tool arguments. Values parse as JSON when they can, else stay strings;
    a repeated key collects a list."""
    out: dict[str, Any] = {}
    for item in items:
        key, sep, raw = item.partition("=")
        if not sep or not key:
            raise ValueError(f"expected key=value, got {item!r}")
        try:
            value: Any = json.loads(raw)
        except json.JSONDecodeError:
            value = raw
        if key in out:
            prev = out[key]
            out[key] = (prev if isinstance(prev, list) else [prev]) + [value]
        else:
            out[key] = value
    return out


def paper_ref(ref: str) -> str:
    """Bare arXiv IDs become abs URLs (get_paper_content requires a URL); anything else passes through."""
    if "://" in ref:
        return ref
    return f"https://arxiv.org/abs/{ref}"


def result_text(result: Any) -> str:
    parts: list[str] = []
    for block in result.content:
        text = getattr(block, "text", None)
        parts.append(text if text is not None else json.dumps(block.model_dump(mode="json"), ensure_ascii=False))
    if not parts and getattr(result, "structuredContent", None) is not None:
        parts.append(json.dumps(result.structuredContent, indent=2, ensure_ascii=False))
    return "\n".join(parts)


def api_key() -> str | None:
    key = os.environ.get("ALPHAXIV_API_KEY", "").strip()
    if key:
        return key
    if KEY_PATH.is_file():
        return KEY_PATH.read_text().strip() or None
    return None


def _private_write(path: Path, data: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    tmp = path.with_suffix(".tmp")
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as f:
        f.write(data)
    tmp.replace(path)


class FileTokenStorage:
    """mcp TokenStorage backed by one private JSON file."""

    def __init__(self, path: Path):
        self.path = path

    def _read(self) -> dict[str, Any]:
        return json.loads(self.path.read_text()) if self.path.is_file() else {}

    def _write(self, data: dict[str, Any]) -> None:
        _private_write(self.path, json.dumps(data, indent=2))

    async def get_tokens(self):
        from mcp.shared.auth import OAuthToken

        raw = self._read().get("tokens")
        return OAuthToken.model_validate(raw) if raw else None

    async def set_tokens(self, tokens) -> None:
        data = self._read()
        data["tokens"] = tokens.model_dump(mode="json", exclude_none=True)
        self._write(data)

    async def get_client_info(self):
        from mcp.shared.auth import OAuthClientInformationFull

        raw = self._read().get("client")
        return OAuthClientInformationFull.model_validate(raw) if raw else None

    async def set_client_info(self, info) -> None:
        data = self._read()
        data["client"] = info.model_dump(mode="json", exclude_none=True)
        self._write(data)


def _wait_for_callback() -> tuple[str, str | None]:
    """Serve one request on the redirect URI and return (code, state)."""
    got: dict[str, list[str]] = {}

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):  # noqa: N802 (http.server API)
            url = urlparse(self.path)
            if url.path != "/callback":
                self.send_response(404)
                self.end_headers()
                return
            got.update(parse_qs(url.query))
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.end_headers()
            self.wfile.write(b"alphaXiv login complete; you can close this tab.")
            threading.Thread(target=self.server.shutdown, daemon=True).start()

        def log_message(self, format, *args):  # noqa: A002 (base-class signature)
            pass

    server = HTTPServer(("127.0.0.1", REDIRECT_PORT), Handler)
    try:
        server.serve_forever()
    finally:
        server.server_close()
    if "error" in got:
        raise RuntimeError(f"OAuth error: {got['error'][0]}")
    if "code" not in got:
        raise RuntimeError("OAuth callback carried no code")
    return got["code"][0], got.get("state", [None])[0]


def _oauth_provider(interactive: bool):
    from mcp.client.auth import OAuthClientProvider
    from mcp.shared.auth import OAuthClientMetadata
    from pydantic import AnyUrl

    async def redirect_handler(url: str) -> None:
        if not interactive:
            raise AuthMissing("alphaXiv login required: run `alphaxiv.py login` once, or set ALPHAXIV_API_KEY")
        print(f"Open this URL to sign in to alphaXiv:\n\n{url}\n", file=sys.stderr, flush=True)

    async def callback_handler() -> tuple[str, str | None]:
        return await asyncio.to_thread(_wait_for_callback)

    return OAuthClientProvider(
        server_url=SERVER_URL,
        client_metadata=OAuthClientMetadata(
            client_name="reading-list alphaxiv CLI",
            redirect_uris=[AnyUrl(REDIRECT_URI)],
            grant_types=["authorization_code", "refresh_token"],
            response_types=["code"],
            token_endpoint_auth_method="none",
            scope="openid profile email offline_access",
        ),
        storage=FileTokenStorage(OAUTH_PATH),
        redirect_handler=redirect_handler,
        callback_handler=callback_handler,
        timeout=TIMEOUT_S,
    )


async def _with_session(action, *, interactive: bool = False):
    import httpx
    from mcp import ClientSession
    from mcp.client.streamable_http import streamable_http_client

    key = api_key()
    if key:
        client = httpx.AsyncClient(headers={"Authorization": f"Bearer {key}"}, timeout=TIMEOUT_S)
    else:
        if not interactive and not OAUTH_PATH.is_file():
            raise AuthMissing("alphaXiv login required: run `alphaxiv.py login` once, or set ALPHAXIV_API_KEY")
        client = httpx.AsyncClient(auth=_oauth_provider(interactive), follow_redirects=True, timeout=TIMEOUT_S)
    async with AsyncExitStack() as stack:
        await stack.enter_async_context(client)
        read, write, _ = await stack.enter_async_context(streamable_http_client(SERVER_URL, http_client=client))
        session = await stack.enter_async_context(ClientSession(read, write))
        await session.initialize()
        return await action(session)


async def _call(name: str, arguments: dict[str, Any]) -> int:
    async def action(session):
        return await session.call_tool(name, arguments=arguments)

    result = await _with_session(action)
    text = result_text(result)
    if result.isError:
        print(text, file=sys.stderr)
        return 1
    print(text)
    return 0


async def _tools(schema_of: str | None) -> int:
    async def action(session):
        return (await session.list_tools()).tools

    tools = await _with_session(action)
    if schema_of is None:
        for t in tools:
            first = (t.description or "").strip().splitlines()
            print(f"{t.name}\t{first[0] if first else ''}")
        return 0
    for t in tools:
        if t.name == schema_of:
            print(f"{t.name}\n\n{(t.description or '').strip()}\n")
            print(json.dumps(t.inputSchema, indent=2, ensure_ascii=False))
            return 0
    print(f"no tool named {schema_of!r}", file=sys.stderr)
    return 1


async def _login() -> int:
    async def action(session):
        return len((await session.list_tools()).tools)

    n = await _with_session(action, interactive=True)
    print(f"logged in; {n} tools available", file=sys.stderr)
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="alphaxiv.py", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("login", help="one-time OAuth sign-in (opens a callback listener on 127.0.0.1:8765)")
    sub.add_parser("logout", help="delete cached OAuth tokens")
    sub.add_parser("tools", help="list the server's tools")
    s = sub.add_parser("schema", help="show one tool's description and input schema")
    s.add_argument("name")

    d = sub.add_parser("discover", help="discover_papers: ranked papers for a question")
    d.add_argument("--question", required=True)
    d.add_argument("--keywords", nargs="+", required=True, help="3-4 keywords")
    d.add_argument("--difficulty", type=int, default=7, help="1-10 (default 7)")
    d.add_argument("--after", help="published_after, YYYY-MM-DD")
    d.add_argument("--before", help="published_before, YYYY-MM-DD")
    d.add_argument("--prioritize", help="see `schema discover_papers` for accepted values")

    g = sub.add_parser("paper", help="get_paper_content: AI report, or raw text with --full")
    g.add_argument("ref", help="arXiv ID or URL")
    g.add_argument("--full", action="store_true")

    a = sub.add_parser("ask", help="answer_pdf_queries: questions answered from the paper's pages")
    a.add_argument("ref", help="arXiv ID, URL or title")
    a.add_argument("queries", nargs="+")

    c = sub.add_parser("call", help="call any tool")
    c.add_argument("name")
    c.add_argument("args", nargs="*", help="key=value (JSON values allowed)")
    c.add_argument("--json", help="arguments as one JSON object (merged under key=value pairs)")
    return p


def arguments_for(ns: argparse.Namespace) -> tuple[str, dict[str, Any]]:
    if ns.cmd == "discover":
        args: dict[str, Any] = {"question": ns.question, "keywords": ns.keywords, "difficulty": ns.difficulty}
        for key, val in (("published_after", ns.after), ("published_before", ns.before), ("prioritize", ns.prioritize)):
            if val:
                args[key] = val
        return "discover_papers", args
    if ns.cmd == "paper":
        args = {"url": paper_ref(ns.ref)}
        if ns.full:
            args["fullText"] = True
        return "get_paper_content", args
    if ns.cmd == "ask":
        return "answer_pdf_queries", {"paper": ns.ref, "queries": ns.queries}
    if ns.cmd == "call":
        args = json.loads(ns.json) if ns.json else {}
        if not isinstance(args, dict):
            raise ValueError("--json must be an object")
        args.update(parse_assignments(ns.args))
        return ns.name, args
    raise ValueError(ns.cmd)


def main(argv: list[str] | None = None) -> int:
    ns = build_parser().parse_args(argv)
    try:
        if ns.cmd == "login":
            return asyncio.run(_login())
        if ns.cmd == "logout":
            OAUTH_PATH.unlink(missing_ok=True)
            return 0
        if ns.cmd == "tools":
            return asyncio.run(_tools(None))
        if ns.cmd == "schema":
            return asyncio.run(_tools(ns.name))
        name, args = arguments_for(ns)
        return asyncio.run(_call(name, args))
    except AuthMissing as e:
        print(e, file=sys.stderr)
        return 2
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
