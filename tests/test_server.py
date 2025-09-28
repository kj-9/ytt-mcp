from pathlib import Path

import pytest
from fastmcp import Client

from ytt_mcp.server import mcp


@pytest.fixture
def mock_download_subtitles(monkeypatch):
    def mock_download(url, path, sub_format, sub_lang):
        ttml_content = """
<tt xmlns="http://www.w3.org/ns/ttml">
  <body>
    <div>
      <p begin="0:00:01.000" end="0:00:02.000">Hello</p>
      <p begin="0:00:03.000" end="0:00:04.000">World</p>
    </div>
  </body>
</tt>
"""
        out_path = Path(path) / f"transcript.{sub_lang}.{sub_format}"
        out_path.write_text(ttml_content)
        return out_path

    monkeypatch.setattr("ytt_mcp.server.download_subtitles", mock_download)


@pytest.mark.asyncio
async def test_get_youtube_transcript(mock_download_subtitles):
    async with Client(mcp) as client:
        result = await client.call_tool(
            "get_youtube_transcript",
            arguments={"url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ"},
        )
        assert result.content[0].text == "Hello\nWorld"
