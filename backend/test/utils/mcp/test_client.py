from unittest.mock import AsyncMock

import pytest
from open_webui.utils.mcp.client import MCPClient


@pytest.mark.asyncio
async def test_call_tool_preserves_structured_content():
    client = MCPClient()
    client.session = AsyncMock()
    client.session.call_tool.return_value = type(
        'ToolResult',
        (),
        {
            'isError': False,
            'model_dump': lambda self, mode=None: {
                'content': [{'type': 'text', 'text': 'summary'}],
                'structuredContent': {'page': 'full content'},
            },
        },
    )()

    result = await client.call_tool('scrape', {'url': 'https://example.com'})

    assert result == {
        'content': [{'type': 'text', 'text': 'summary'}],
        'structuredContent': {'page': 'full content'},
    }
