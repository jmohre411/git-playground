def greet(name: str = "World") -> str:
    """Return a greeting for name (default: World)."""
    return f"Hallo, {name}!"


def main() -> None:
    """Print a greeting to stdout."""
    print(greet())
