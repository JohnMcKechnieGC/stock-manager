LOW_STOCK_THRESHOLD = 10


def validate_equipment_name(name):
    """Check whether an equipment name has been supplied."""

    return bool(name.strip())


def is_low_stock(quantity):
    """Return True when stock is below the reorder threshold."""

    return quantity < LOW_STOCK_THRESHOLD


def get_stock_status(quantity):
    """Return a human-readable description of stock status."""

    if is_low_stock(quantity):
        return "Low stock"

    return "In stock"


def count_low_stock(equipment):
    """Count equipment records below the stock threshold."""

    count = 0

    for name, quantity in equipment:
        if is_low_stock(quantity):
            count += 1

    return count
