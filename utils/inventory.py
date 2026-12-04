INVENTORY = {"apple": 10, "orange": 4, "mango": 0}


def get_stock(item):
    """Return how many units of an item are in stock."""
    return INVENTORY[item]        # BUG 2: KeyError for unknown items
