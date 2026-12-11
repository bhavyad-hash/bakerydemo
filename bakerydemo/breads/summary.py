def bread_summary(bread):
    """A one-line summary of a bread for listings: its title and where it comes from."""
    origin = bread.origin.title if bread.origin else "unknown origin"
    return f"{bread.title} ({origin})"
