import asyncio

from fastmcp import Client


async def main():
    async with Client("ytt_mcp/server.py") as client:
        result = await client.call_tool(
            "get_youtube_transcript",
            arguments={"url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ"},
        )
        print(result)


if __name__ == "__main__":
    asyncio.run(main())
