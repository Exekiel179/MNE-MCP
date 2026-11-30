"""The server serves its bundled skills over MCP (skill:// resources; SEP-2640 where fastmcp has it)."""

import asyncio

import pytest

from mne_mcp import server


@pytest.mark.skipif(
    not server.SKILLS_SERVED, reason="this fastmcp has no skills providers"
)
def test_bundled_skills_are_resources():
    from fastmcp import Client

    async def run():
        async with Client(server.mcp) as client:
            uris = {str(r.uri) for r in await client.list_resources()}
            assert "skill://mne-erp/SKILL.md" in uris
            assert any(u.startswith("skill://mne-analyst/references/") for u in uris)
            text = (await client.read_resource("skill://mne-erp/SKILL.md"))[0].text
            assert text.lstrip().startswith("---") and "name: mne-erp" in text

    asyncio.run(run())
