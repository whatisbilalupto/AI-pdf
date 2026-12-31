"""Tests for --public-key-url verification in gateway/verify_gateway.py."""

from __future__ import annotations

import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pytest
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
from cryptography.hazmat.primitives.asymmetric.mldsa import MLDSA65PrivateKey

from gateway.verify_gateway import TrustDecision, VerificationGateway


REPO_ROOT = Path(__file__).resolve().parent.parent
SAMPLE_PDF = REPO_ROOT / "out" / "01-simple-narrative" / "policy.pdf"
MLDSA_PUBLIC_KEY_PATH = REPO_ROOT / "keys" / "ai-trust-mldsa65-public.pem"
LEGACY_PUBLIC_KEY_PATH = REPO_ROOT / "keys" / "ai-trust-public.pem"


def _start_key_server(routes: dict[str, bytes]) -> tuple[ThreadingHTTPServer, int]:
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self) -> None:
            body = routes.get(self.path)
            if body is None:
                self.send_response(404)
                self.end_headers()
                return
            self.send_response(200)
            self.send_header("Content-Type", "application/x-pem-file")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, format: str, *args: object) -> None:
            return

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server, port


def _load_valid_pub_pem() -> bytes | None:
    import os

    env_pub = os.environ.get("AI_TRUST_PUBLIC_KEY", "").strip()
    if env_pub:
        if "-----BEGIN PUBLIC KEY-----" in env_pub:
            return env_pub.encode("utf-8")
        p = Path(env_pub)
        if p.is_file():
            return p.read_bytes()
    for cand in (MLDSA_PUBLIC_KEY_PATH, REPO_ROOT / "keys" / "ci-public.pem", LEGACY_PUBLIC_KEY_PATH):
        if cand.is_file():
            return cand.read_bytes()
    return None


def test_public_key_url_trusted_and_revoked() -> None:
    valid_pem = _load_valid_pub_pem()
    if not SAMPLE_PDF.is_file() or valid_pem is None:
        pytest.skip("Sample PDF or dev/CI public key not present; run DITA-OT build first.")

    loaded_key = serialization.load_pem_public_key(valid_pem)
    allow_legacy = isinstance(loaded_key, Ed25519PublicKey)

    wrong_key = MLDSA65PrivateKey.generate().public_key()
    wrong_pem = wrong_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo,
    )

    server, port = _start_key_server({
        "/public.pem": valid_pem,
        "/wrong.pem": wrong_pem,
    })
    try:
        valid_url = f"http://127.0.0.1:{port}/public.pem"
        wrong_url = f"http://127.0.0.1:{port}/wrong.pem"

        # 1. Default policy rejects http:// URLs unless allow_insecure_local=True
        gw_strict = VerificationGateway(trusted_public_key_url=valid_url, allow_legacy_ed25519=allow_legacy)
        with pytest.raises(ValueError, match="https://"):
            gw_strict.verify(SAMPLE_PDF)

        # 2. Valid public key URL returns TRUSTED
        gw_valid = VerificationGateway(
            trusted_public_key_url=valid_url,
            allow_insecure_local=True,
            allow_legacy_ed25519=allow_legacy,
        )
        res_valid = gw_valid.verify(SAMPLE_PDF)
        assert res_valid.status == TrustDecision.TRUSTED
        assert res_valid.payload_for_llm is not None

        # 3. Mismatched public key URL returns TRUST_REVOKED
        gw_wrong = VerificationGateway(
            trusted_public_key_url=wrong_url,
            allow_insecure_local=True,
            allow_legacy_ed25519=allow_legacy,
        )
        res_wrong = gw_wrong.verify(SAMPLE_PDF)
        assert res_wrong.status == TrustDecision.TRUST_REVOKED
    finally:
        server.shutdown()
        server.server_close()
