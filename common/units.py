"""Human-readable formatting of sizes."""


def human_size(n):
    """Bytes -> "1.75 MiB" (binary units, 2 decimals; whole bytes below 1 KiB)."""
    for unit in ("B", "KiB", "MiB", "GiB", "TiB"):
        if n < 1024 or unit == "TiB":
            return f"{n:.0f} {unit}" if unit == "B" else f"{n:.2f} {unit}"
        n /= 1024
