"""
TechMart Solutions Pvt. Ltd.
Internal Developer Code — Product & Order Management Module
Author: Rajesh Kumar (Senior Developer, now on leave)
Last Modified: 2024-11-12

WARNING: This file has been flagged by QA Team for multiple bugs.
Your task: Find and fix ALL bugs. Do NOT modify this file directly.
Create a new file called: solved_ecommerce.py
"""


class Product:
    total_products = 0

    def __init__(self, name, price, category):
        self.name = name
        self.price = price
        self.category = category
        Product.total_products += 1

    def apply_tax(self, tax_rate=0.18):
        return self.price + (self.price * tax_rate)

    def __str__(self):
        return f"Product({self.name}, ₹{self.price})"


class PremiumProduct(Product):
    """Premium products get an extra discount on top of their price."""

    def __init__(self, name, price, category, discount_percent):
        # BUG 1: Parent class __init__ is never called.
        # Product attributes (name, price, category, total_products) won't be set correctly.
        self.discount_percent = discount_percent

    def discounted_price(self):
        return self.price - (self.price * self.discount_percent / 100)

    def apply_tax(self, tax_rate=0.18):
        # BUG 2: Should apply tax on discounted price, not original.
        # Currently ignores the discount completely.
        return self.price + (self.price * tax_rate)


def add_to_cart(product_name, cart=[]):
    """
    Adds a product name to a shopping cart and returns the updated cart.
    Each call with no cart argument should start with a fresh cart.
    """
    # BUG 3: Mutable default argument. 'cart' persists across all function
    # calls that don't pass a cart, so items accumulate across sessions.
    cart.append(product_name)
    return cart


def calculate_total(prices):
    """Returns the total price of all items in the cart."""
    total = 0
    for i in range(len(prices) + 1):   # BUG 4: Off-by-one error. Should be range(len(prices))
        total += prices[i]
    return total


def apply_loyalty_discount(price, levels):
    """
    Recursively applies a 10% loyalty discount per level.
    E.g., 2 levels on ₹1000 => ₹1000 * 0.9 * 0.9 = ₹810
    """
    if levels == 0:
        return price
    # BUG 5: Missing 'return' keyword. Result of recursive call is discarded,
    # so the function always returns None.
    apply_loyalty_discount(price * 0.9, levels - 1)


def get_top_products(product_list, n=5):
    """
    Returns the top-N most expensive products from a list of dicts.
    Each dict has keys: 'name' and 'price'.
    """
    # BUG 6: sorted() without reverse=True gives ascending order,
    # so we get the CHEAPEST products, not the most expensive.
    sorted_products = sorted(product_list, key=lambda x: x['price'])
    return sorted_products[:n]


def summarize_orders(orders):
    """
    Given a list of order dicts with 'amount' key,
    returns the total revenue across all orders.
    """
    total_revenue = 0

    def add_revenue(amount):
        # BUG 7: 'total_revenue' is a nonlocal variable but 'nonlocal' keyword
        # is missing. Python will raise UnboundLocalError.
        total_revenue += amount

    for order in orders:
        add_revenue(order['amount'])

    return total_revenue


def format_product_label(name, price, currency="INR"):
    """Returns a formatted label: e.g., 'LAPTOP | INR 45000.00'"""
    name_upper = name.upper
    # BUG 8: .upper is a method reference, not a call. Missing parentheses ().
    return f"{name_upper} | {currency} {price:.2f}"


def validate_email(email):
    """
    Returns True if the email belongs to a corporate domain (not gmail/yahoo/hotmail).
    """
    import re
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    if not re.match(pattern, email):
        return False

    # BUG 9: Logic is inverted. 'not in' should be 'in' — or the return values
    # should be swapped. Currently accepts gmail/yahoo and rejects corporate emails.
    free_domains = ['gmail.com', 'yahoo.com', 'hotmail.com']
    domain = email.split('@')[1]
    return domain not in free_domains   # Should return False for free domains


def read_product_csv(filepath):
    """
    Reads a CSV file and returns a list of product dicts.
    Handles file-not-found gracefully.
    """
    import csv
    products = []
    try:
        with open(filepath, 'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                products.append(row)
    except:
        # BUG 10: Bare except swallows ALL exceptions including KeyboardInterrupt,
        # SystemExit, etc. Should specifically catch FileNotFoundError (and optionally
        # other relevant exceptions like csv.Error).
        print("Something went wrong.")
    return products


def get_common_customers(order_set_a, order_set_b):
    """
    Returns customer IDs that appear in BOTH order sets.
    Input: two sets of customer IDs.
    """
    # BUG 11: .union() returns all elements from BOTH sets (OR operation).
    # To find common customers, we need .intersection() (AND operation).
    return order_set_a.union(order_set_b)


def merge_product_catalogs(catalog1, catalog2):
    """
    Merges two product catalogs (dicts). If a product key exists in both,
    catalog2's value should take priority (overwrite catalog1).
    """
    # BUG 12: Order of merge is reversed. catalog1.update(catalog2) is correct,
    # but here catalog2 is being updated with catalog1, so catalog1 values WIN
    # instead of catalog2 values winning.
    merged = catalog2.copy()
    merged.update(catalog1)
    return merged


def apply_bulk_discount(prices, threshold=1000):
    """
    Applies a 15% discount to all prices ABOVE the threshold.
    Prices at or below threshold remain unchanged.
    """
    # BUG 13: Condition is inverted. Should be `p > threshold` for high-value items.
    # Currently discounts cheap items and keeps expensive ones at full price.
    discounted = [p * 0.85 if p <= threshold else p for p in prices]
    return discounted


def repeat_twice(func):
    """Decorator that runs a function twice and returns results as a list."""
    def wrapper(*args, **kwargs):
        result1 = func(*args, **kwargs)
        result2 = func(*args, **kwargs)
        # BUG 14: Returns a tuple, but the docstring says list.
        # Also, the outer function name is 'repeat_twice' but wrapper doesn't
        # preserve the original function's __name__ and __doc__ (missing @functools.wraps).
        return (result1, result2)
    return wrapper


@repeat_twice
def fetch_latest_orders(limit):
    """Simulates fetching latest orders from DB."""
    return [f"Order_{i}" for i in range(limit)]


if __name__ == "__main__":
    print("=== Section 1: OOP ===")
    try:
        p = PremiumProduct("Laptop", 45000, "Electronics", 10)
        print("Premium product created:", p)
        print("Discounted price:", p.discounted_price())
    except Exception as e:
        print(f"ERROR in Section 1: {e}")

    print("\n=== Section 2: Cart ===")
    cart1 = add_to_cart("Laptop")
    cart2 = add_to_cart("Phone")   # Expected: ['Phone'], Got: ['Laptop', 'Phone']
    print("Cart1:", cart1)
    print("Cart2:", cart2)

    print("\n=== Section 3: Recursion ===")
    result = apply_loyalty_discount(1000, 2)
    print(f"Expected: 810.0 | Got: {result}")   # Will print None

    print("\n=== Section 4: Data Processing ===")
    prods = [{"name": "A", "price": 500}, {"name": "B", "price": 1500},
             {"name": "C", "price": 300}, {"name": "D", "price": 2000}]
    print("Top products:", get_top_products(prods, 2))  # Should return B and D

    print("\n=== Section 5: String Utils ===")
    try:
        label = format_product_label("laptop", 45000)
        print("Label:", label)
    except Exception as e:
        print(f"ERROR in Section 5: {e}")

    print("\n=== Section 7: Sets ===")
    setA = {101, 102, 103}
    setB = {102, 103, 104}
    print("Common customers:", get_common_customers(setA, setB))  # Expected: {102, 103}

    print("\n=== Section 8: Lambda ===")
    prices = [500, 800, 1200, 2000]
    print("Discounted:", apply_bulk_discount(prices))
    # Expected: [500, 800, 1020.0, 1700.0]  (only 1200 and 2000 get discounted)
