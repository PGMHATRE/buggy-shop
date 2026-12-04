ORDERS = []


def add_order(price, quantity):
    ORDERS.append({"price": price, "quantity": quantity})


def order_total(order):
    return order["price"] * order["quantity"]


def last_order_total():
    return order_total(ORDERS[-1])          # BUG 3: IndexError when no orders


def find_customer(customers, name):
    for c in customers:
        if c["name"] == name:
            return c


def customer_email_domain(customers, name):
    customer = find_customer(customers, name)
    return customer["email"].split("@")[1]  # BUG 4: TypeError when customer is None
