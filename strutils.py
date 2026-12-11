"""A small string utility library."""


def slugify(text):
    """Turn text into a URL slug: lowercase words joined by hyphens."""
    words = text.lower().split()
    return "-".join(words)


def title_case(text):
    """Capitalize the first letter of each word in text."""
    return " ".join(word.capitalize() for word in text.split())


def truncate(text, max_len):
    """Cut text to max_len characters and append an ellipsis if it was cut."""
    if len(text) <= max_len:
        return text
    return text[: max_len - 1] + "…"
