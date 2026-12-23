"""Does an MCP server accept a token that was issued for a different service?

Starts two copies of a tiny server on localhost. Both check the token's signature.
Only the second one also checks who the token was issued for. The script then sends
each server two tokens: one made for it, and one made for another API.

    pip install "mcp>=2.4,<3" pyjwt httpx uvicorn
    python audience_check.py

It talks only to 127.0.0.1 and uses a throwaway signing key.
"""

import logging
import threading
import time
import warnings

import httpx
import jwt
import uvicorn
from mcp.server import MCPServer
from mcp.server.auth.provider import AccessToken
from mcp.server.auth.settings import AuthSettings

warnings.filterwarnings("ignore")  # the SDK warns about exactly this; see README check 2

KEY = "throwaway-key-for-a-local-demo-only"
ISSUER = "http://127.0.0.1:9999/"
VERSION = "2026-07-28"


class SignatureOnlyVerifier:
    """Checks the signature and expiry, and reports the audience without judging it."""

    async def verify_token(self, token: str) -> AccessToken | None:
        try:
            claims = jwt.decode(token, KEY, algorithms=["HS256"], options={"verify_aud": False})
        except jwt.PyJWTError:
            return None
        return AccessToken(
            token=token,
            client_id=claims["sub"],
            scopes=["read"],
            expires_at=claims["exp"],
            resource=claims.get("aud"),
        )


def start(port: int, check_audience: bool) -> str:
    url = f"http://127.0.0.1:{port}/mcp"
    server = MCPServer(
        "audience-demo",
        token_verifier=SignatureOnlyVerifier(),
        auth=AuthSettings(
            issuer_url=ISSUER,
            resource_server_url=url,
            required_scopes=["read"],
            validate_token_resource=check_audience,
        ),
    )

    @server.tool()
    def echo(text: str) -> str:
        """Return the text."""
        return text

    config = uvicorn.Config(server.streamable_http_app(), host="127.0.0.1", port=port, log_level="error")
    threading.Thread(target=uvicorn.Server(config).run, daemon=True).start()
    return url


def token_for(audience: str) -> str:
    claims = {"sub": "demo-client", "iss": ISSUER, "aud": audience, "exp": int(time.time()) + 300}
    return jwt.encode(claims, KEY, algorithm="HS256")


def list_tools(url: str, token: str) -> int:
    body = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/list",
        "params": {
            "_meta": {
                "io.modelcontextprotocol/protocolVersion": VERSION,
                "io.modelcontextprotocol/clientCapabilities": {},
            }
        },
    }
    headers = {
        "Accept": "application/json, text/event-stream",
        "MCP-Protocol-Version": VERSION,
        "Mcp-Method": "tools/list",
        "Authorization": f"Bearer {token}",
    }
    with httpx.Client(trust_env=False) as client:
        return client.post(url, json=body, headers=headers).status_code


if __name__ == "__main__":
    logging.disable(logging.CRITICAL)
    servers = {
        "audience check off": start(8111, check_audience=False),
        "audience check on": start(8112, check_audience=True),
    }
    time.sleep(2)
    for name, url in servers.items():
        own = list_tools(url, token_for(url))
        other = list_tools(url, token_for("https://some-other-api.example"))
        print(f"{name}: token for this server {own}, token for another service {other}")
