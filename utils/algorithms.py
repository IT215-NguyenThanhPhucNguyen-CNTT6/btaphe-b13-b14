import re


def clean_and_validate_products(products):

    result = []

    pattern = r"^P\d{3}$"

    for product in products:

        code = product["product_code"].strip().upper()

        if re.match(pattern, code):

            product["product_code"] = code

            result.append(product)

    return result

def binary_search_product(products, target_code):

    target_code = target_code.strip().upper()

    left = 0
    right = len(products) - 1

    while left <= right:

        mid = (left + right) // 2

        current_code = products[mid]["product_code"]

        if current_code == target_code:
            return products[mid]

        elif current_code < target_code:
            left = mid + 1

        else:
            right = mid - 1

    return None

def sort_products_by_price_desc(products):

    if len(products) <= 1:
        return products

    mid = len(products) // 2

    left = sort_products_by_price_desc(
        products[:mid]
    )

    right = sort_products_by_price_desc(
        products[mid:]
    )

    return merge(left, right)


def merge(left, right):

    result = []

    i = 0
    j = 0

    while i < len(left) and j < len(right):

        if left[i]["price"] >= right[j]["price"]:
            result.append(left[i])
            i += 1

        else:
            result.append(right[j])
            j += 1

    while i < len(left):
        result.append(left[i])
        i += 1

    while j < len(right):
        result.append(right[j])
        j += 1

    return result

def analyze_order_stats(orders):

    total_revenue = 0

    max_order = None

    for order in orders:

        if order["status"] == "COMPLETED":
            total_revenue += order["amount"]

        if (
            max_order is None
            or order["amount"] > max_order["amount"]
        ):
            max_order = order

    return {
        "total_revenue": total_revenue,
        "max_order": max_order
    }