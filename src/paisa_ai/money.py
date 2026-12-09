"""Formatting helpers for monetary values."""


def format_inr(amount: int | float) -> str:
    """Format an amount with the rupee sign and Indian digit grouping."""
    negative = amount < 0
    value = abs(amount)
    formatted = str(int(value)) if value == int(value) else f"{value:.2f}"
    integer, separator, fraction = formatted.partition(".")

    if len(integer) > 3:
        prefix, last_three = integer[:-3], integer[-3:]
        groups = []
        while prefix:
            groups.append(prefix[-2:])
            prefix = prefix[:-2]
        integer = ",".join(reversed(groups)) + "," + last_three

    return ("-" if negative else "") + "₹" + integer + (separator + fraction if separator else "")
