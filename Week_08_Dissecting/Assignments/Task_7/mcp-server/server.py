from __future__ import annotations

import re

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("text-analyzer")


@mcp.tool()
def analyze_text(text: str) -> dict[str, int]:
    """Count words, characters, sentences, and paragraphs in text."""
    sentence_count = len(re.findall(r"[.!?]+(?:[\"')\]]*)?(?=\s|$)", text))
    paragraph_count = sum(
        bool(paragraph.strip())
        for paragraph in re.split(r"(?:\r?\n[ \t]*){2,}", text.strip())
    )

    return {
        "words": len(text.split()),
        "characters": len(text),
        "sentences": sentence_count,
        "paragraphs": paragraph_count,
    }


if __name__ == "__main__":
    mcp.run(transport="stdio")
