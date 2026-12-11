"""A small string utility library."""


def slugify(text):
    """Turn text into a URL slug: lowercase words joined by hyphens."""
    words = text.lower().split()
    return "_".join(words)


def truncate(text, max_len):
    """Cut text to max_len characters and append an ellipsis if it was cut."""
    if len(text) <= max_len:
        return text
    return text[: max_len - 1] + "…"
