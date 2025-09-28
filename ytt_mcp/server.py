import re
import tempfile
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from pathlib import Path

import yt_dlp
from fastmcp import FastMCP
from yt_dlp.utils import DownloadError

mcp = FastMCP("YouTube Transcript MCP Server")


def download_subtitles(url, path, sub_format, sub_lang) -> Path:
    """
    https://github.com/yt-dlp/yt-dlp?tab=readme-ov-file#subtitle-options
    """
    ydl_opts = {
        "skip_download": True,
        "writesubtitles": True,
        "writeautomaticsub": True,
        "subtitleslangs": [sub_lang],
        "subtitlesformat": sub_format,
        "outtmpl": f"{path}/transcript.%(ext)s",
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
    except DownloadError as e:
        raise RuntimeError(
            f"yt-dlp failed to download content.\n"
            f"This could be due to missing subtitles, anti-bot measures, or other issues.\n"
            f"Try updating yt-dlp to the latest version first.\n\n"
            f"To update yt-dlp, run one of these commands:\n"
            f"  • Recommended: llm install -U llm-yt-transcript\n"
            f"  • If using pip: pip install --upgrade yt-dlp\n"
            f"  • If using uv: uv pip install --upgrade yt-dlp\n"
            f"  • If using pipx: pipx upgrade yt-dlp\n\n"
            f"Original error: {e}"
        ) from e

    out = Path(path) / f"transcript.{sub_lang}.{sub_format}"

    if not out.exists():
        raise NameError(f"no such file: {out}")

    return out


@dataclass
class Subtitle:
    begin_time: str
    end_time: str
    begin_seconds: float
    end_seconds: float
    text: str


class TtmlParser:
    def __init__(self, ttml_content):
        self.ttml_content = ttml_content
        self.subtitles = self.parse_ttml(ttml_content)

    def parse_ttml(self, ttml_content):
        """
        Parse TTML (Timed Text Markup Language) content and extract subtitles with timing information.

        Args:
            ttml_content (str): The TTML content as a string

        Returns:
            list: A list of Subtitle objects containing begin time, end time, and text for each subtitle
        """
        # Define the namespaces used in the TTML file
        namespaces = {
            "ttml": "http://www.w3.org/ns/ttml",
            "tts": "http://www.w3.org/ns/ttml#styling",
            "ttp": "http://www.w3.org/ns/ttml#parameter",
        }

        # Parse the XML content
        try:
            root = ET.fromstring(ttml_content)
        except ET.ParseError as e:
            print(f"Error parsing TTML content: {e}")
            return []

        # Convert time format (HH:MM:SS.mmm) to seconds
        def time_to_seconds(time_str):
            time_pattern = r"(\d{2}):(\d{2}):(\d{2})\.(\d{3})"
            match = re.match(time_pattern, time_str)
            if match:
                hours, minutes, seconds, milliseconds = map(int, match.groups())
                return hours * 3600 + minutes * 60 + seconds + milliseconds / 1000
            return 0

        # Find all paragraph elements and extract subtitles
        _subtitles = []

        # The path uses namespaces to find the p elements in the TTML body
        for p in root.findall(".//ttml:body//ttml:p", namespaces):
            begin = p.get("begin")
            end = p.get("end")
            text = p.text or ""

            # Some TTML files might have nested spans
            for span in p.findall(".//ttml:span", namespaces):
                if span.text:
                    text += span.text

            if begin and end:
                subtitle = Subtitle(
                    begin_time=begin,
                    end_time=end,
                    begin_seconds=time_to_seconds(begin),
                    end_seconds=time_to_seconds(end),
                    text=text,
                )
                _subtitles.append(subtitle)

        # Sort subtitles by begin time
        _subtitles.sort(key=lambda x: x.begin_seconds)

        return _subtitles

    def to_text(self, sep="\n"):
        """
        Extract just the text content from TTML, joining all subtitles into a single string.

        Args:
            ttml_content (str): The TTML content as a string

        Returns:
            str: The combined text of all subtitles
        """
        text = sep.join(subtitle.text for subtitle in self.subtitles)
        return text


@mcp.tool()
def get_youtube_transcript(url: str, lang: str = "en") -> str:
    """
    Fetches the transcript for a YouTube video.

    Args:
        url: The URL of the YouTube video.
        lang: The language of the transcript to fetch (defaults to "en").

    Returns:
        The transcript of the video as a single string.
    """
    with tempfile.TemporaryDirectory() as td:
        out = download_subtitles(url=url, path=td, sub_format="ttml", sub_lang=lang)

        ttml = out.read_text()

    parser = TtmlParser(ttml)
    return parser.to_text()


if __name__ == "__main__":
    mcp.run()
