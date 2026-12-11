"""Normalize a display label."""
def normalize_label(label: str) -> str:
    return " ".join(label.split()).lower()
