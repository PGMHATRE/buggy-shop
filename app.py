"""Buggy Shop - a tiny demo app with intentional bugs for testing AutoCure."""
import sys
from utils.calculator import average
from utils.inventory import get_stock
from utils.orders import last_order_total, customer_email_domain


def scenario_1():
    print(average([]))


def scenario_2():
    print(get_stock("banana"))


def scenario_3():
    print(last_order_total())


def scenario_4():
    customers = [{"name": "Asha", "email": "asha@example.com"}]
    print(customer_email_domain(customers, "Rohan"))


SCENARIOS = {"1": scenario_1, "2": scenario_2, "3": scenario_3, "4": scenario_4}

if __name__ == "__main__":
    SCENARIOS[sys.argv[1] if len(sys.argv) > 1 else "1"]()
