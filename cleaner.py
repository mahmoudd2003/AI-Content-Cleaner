import re


def clean_content(text: str) -> str:
    """
    Removes code/markup formatting only.
    Does not rewrite, improve, summarize, or change the meaning of the text.
    """
    if not text:
        return ""

    cleaned = text

    # Remove fenced code block markers but keep inner text if it is normal content.
    cleaned = re.sub(r"```[a-zA-Z0-9_-]*", "", cleaned)
    cleaned = cleaned.replace("```", "")

    # Remove inline code backticks only.
    cleaned = cleaned.replace("`", "")

    # Remove HTML tags while keeping text inside tags.
    cleaned = re.sub(r"<[^>]+>", "", cleaned)

    # Remove common Markdown heading/list/quote markers at line starts.
    cleaned = re.sub(r"(?m)^\s{0,3}#{1,6}\s*", "", cleaned)
    cleaned = re.sub(r"(?m)^\s*>\s?", "", cleaned)
    cleaned = re.sub(r"(?m)^\s*[-*_]{3,}\s*$", "", cleaned)
    cleaned = re.sub(r"(?m)^\s*[-*+]\s+", "", cleaned)

    # Convert numbered list markers to plain lines: "1. text" -> "text"
    cleaned = re.sub(r"(?m)^\s*\d+[\.)]\s+", "", cleaned)

    # Remove Markdown bold/italic markers without changing text.
    cleaned = cleaned.replace("**", "")
    cleaned = cleaned.replace("__", "")
    cleaned = cleaned.replace("*", "")
    cleaned = cleaned.replace("_", "")

    # Convert Markdown links/images to visible text only.
    cleaned = re.sub(r"!\[([^\]]*)\]\([^\)]*\)", r"\1", cleaned)
    cleaned = re.sub(r"\[([^\]]+)\]\([^\)]*\)", r"\1", cleaned)

    # Remove leftover Markdown table separators.
    cleaned = re.sub(r"(?m)^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)+\|?\s*$", "", cleaned)

    # Clean extra spaces and repeated blank lines.
    cleaned = re.sub(r"[ \t]+", " ", cleaned)
    cleaned = re.sub(r"\n{3,}", "\n\n", cleaned)

    return cleaned.strip()
