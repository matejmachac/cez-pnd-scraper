import aiohttp
import pytest
from custom_components.cez_pnd.api import PndTransport, TransportError


@pytest.mark.asyncio
async def test_supervisor_dns_discovery_needs_no_supervisor_api_token(monkeypatch):
    monkeypatch.delenv("SUPERVISOR_TOKEN", raising=False)
    async with aiohttp.ClientSession() as session:
        api = PndTransport(
            session, "supervisor://a894bec6_cez_pnd_scraper", "transport-secret"
        )
        assert await api._base_url() == "http://a894bec6-cez-pnd-scraper:8099"
        bad = PndTransport(session, "supervisor://../x", "transport-secret")
        with pytest.raises(TransportError):
            await bad._base_url()
