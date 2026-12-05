ORDERS = []


def add_order(price, quantity):
    ORDERS.append({"price": price, "quantity": quantity})


def order_total(order):
    return order["price"] * order["quantity"]


def last_order_total():
    if not ORDERS:
    return 0
return order_total(ORDERS[-1])


def find_customer(customers, name):
    for c in customers:
        if c["name"] == name:
            return c


def customer_email_domain(customers, name):
    customer = find_customer(customers, name)
    return customer["email"].split("@")[1]  # BUG 4: TypeError when customer is None
