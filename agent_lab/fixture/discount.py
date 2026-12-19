"""Synthetic bug-fix task for the isolated coding-agent evaluation."""

def discounted_total(price: float, discount_percent: float) -> float:
    """Return the price after applying a percentage discount."""
    # Deliberate bug: subtracts percentage points as currency.
    return round(price - discount_percent, 2)
