"""Offline tests for the Kuroneko Yamato request."""
import ssl
from unittest.mock import MagicMock

import aiohttp

from custom_components.japan_tracker.carriers import kuroneko
from custom_components.japan_tracker.carriers.base import CarrierError


async def test_request_offers_rsa_key_exchange_and_verifies_certificate() -> None:
    """Yamato rejects Python's default ciphers: it only accepts RSA key exchange."""
    session = MagicMock()
    session.post.side_effect = aiohttp.ClientError("offline")

    result = await kuroneko.fetch_many(session, ["111122223333"])

    assert isinstance(result["111122223333"], CarrierError)
    context = session.post.call_args.kwargs["ssl"]
    assert "AES128-GCM-SHA256" in {c["name"] for c in context.get_ciphers()}
    assert context.verify_mode == ssl.CERT_REQUIRED
    assert context.check_hostname
