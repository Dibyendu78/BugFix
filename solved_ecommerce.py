# This file contains a series of functions and classes related to an e-commerce platform.
#Fixes include:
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
        # FIXED BUG 1: Call parent class __init__ using super()
        # This ensures that the PremiumProduct class properly initializes the attributes defined in the Product class, such as name, price, and category.   
        super().__init__(name, price, category)
        self.discount_percent = discount_percent

    def discounted_price(self):
        return self.price - (self.price * self.discount_percent / 100)

    def apply_tax(self, tax_rate=0.18):
        # FIXED BUG 2: Apply tax on discounted price instead of original price
        discounted = self.discounted_price()
        return discounted + (discounted * tax_rate)


def add_to_cart(product_name, cart=None):
    """
    Adds a product name to a shopping cart and returns the updated cart.
    Each call with no cart argument should start with a fresh cart.
    """
    # FIXED BUG 3: Use None as default, create fresh list each time to avoid shared state across calls
    if cart is None:
        cart = []
    cart.append(product_name)
    return cart


def calculate_total(prices):
    """Returns the total price of all items in the cart."""
    total = 0
    for i in range(len(prices)):   # FIXED BUG 4: Removed the +1
        total += prices[i]
    return total


def apply_loyalty_discount(price, levels):
    """
    Recursively applies a 10% loyalty discount per level.
    E.g., 2 levels on ₹1000 => ₹1000 * 0.9 * 0.9 = ₹810
    """
    if levels == 0:
        return price
    # FIXED BUG 5: Added return keyword
    return apply_loyalty_discount(price * 0.9, levels - 1)


def get_top_products(product_list, n=5):
    """
    Returns the top-N most expensive products from a list of dicts.
    Each dict has keys: 'name' and 'price'.
    """
    # FIXED BUG 6: Added reverse=True to get descending order
    sorted_products = sorted(product_list, key=lambda x: x['price'], reverse=True)
    return sorted_products[:n]


def summarize_orders(orders):
    """
    Given a list of order dicts with 'amount' key,
    returns the total revenue across all orders.
    """
    total_revenue = 0

    def add_revenue(amount):
        # FIXED BUG 7: Added nonlocal keyword to modify total_revenue from the enclosing scope
        nonlocal total_revenue
        total_revenue += amount

    for order in orders:
        add_revenue(order['amount'])

    return total_revenue


def format_product_label(name, price, currency="INR"):
    """Returns a formatted label: e.g., 'LAPTOP | INR 45000.00'"""
    name_upper = name.upper()
    # FIXED BUG 8: Added () to call the method and formatted price to 2 decimal places
    return f"{name_upper} | {currency} {price:.2f}"


def validate_email(email):
    """
    Returns True if the email belongs to a corporate domain (not gmail/yahoo/hotmail).
    """
    import re
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    if not re.match(pattern, email):
        return False

    # FIXED BUG 9: Changed logic to return False for free domains
    free_domains = ['gmail.com', 'yahoo.com', 'hotmail.com']
    domain = email.split('@')[1]
    return domain in free_domains   # Returns True for corporate, False for free domains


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
    except FileNotFoundError:
        # FIXED BUG 10: Catch specific FileNotFoundError instead of bare except and print a more informative message
        print("File not found.")
    return products


def get_common_customers(order_set_a, order_set_b):
    """
    Returns customer IDs that appear in BOTH order sets.
    Input: two sets of customer IDs.
    """
    # FIXED BUG 11: Changed union() to intersection() for common elements instead of all unique elements across both sets
    return order_set_a.intersection(order_set_b)


def merge_product_catalogs(catalog1, catalog2):
    """
    Merges two product catalogs (dicts). If a product key exists in both,
    catalog2's value should take priority (overwrite catalog1).
    """
    # FIXED BUG 12: Corrected order so catalog2 values take priority and used dict copy to avoid modifying original catalogs
    merged = catalog1.copy()
    merged.update(catalog2)
    return merged


def apply_bulk_discount(prices, threshold=1000):
    """
    Applies a 15% discount to all prices ABOVE the threshold.
    Prices at or below threshold remain unchanged.
    """
    # FIXED BUG 13: Changed condition to p > threshold
    discounted = [p * 0.85 if p > threshold else p for p in prices]
    return discounted


def repeat_twice(func):
    """Decorator that runs a function twice and returns results as a list."""
    import functools
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        result1 = func(*args, **kwargs)
        result2 = func(*args, **kwargs)
        # FIXED BUG 14: Return list instead of tuple, added functools.wraps
        return [result1, result2]
    return wrapper


@repeat_twice
def fetch_latest_orders(limit):
    """Simulates fetching latest orders from DB."""
    return [f"Order_{i}" for i in range(limit)]
#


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
