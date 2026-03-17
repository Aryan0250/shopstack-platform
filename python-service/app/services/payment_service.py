"""Payment calculation service."""

TAX_RATE = 8.5  # 8.5% tax rate

DISCOUNT_CODES = {
    "SAVE10": 10,   # 10% off
    "SAVE20": 20,   # 20% off
    "SAVE30": 30,   # 30% off
    "FLAT5": 5.00,  # $5 flat discount (handled separately)
}


def calculate_tax(subtotal):
    """Calculate tax amount for a given subtotal.

    Args:
        subtotal: The pre-tax subtotal amount.

    Returns:
        The tax amount rounded to 2 decimal places.
    """
    # Fix for INC-004: Use float division instead of integer division
    tax = subtotal * TAX_RATE / 100
    return round(tax, 2)


def apply_discount(subtotal, discount_code):
    """Apply a discount code to a subtotal.

    Args:
        subtotal: The original subtotal.
        discount_code: The discount code string.

    Returns:
        Tuple of (discounted_subtotal, discount_amount).
    """
    if discount_code not in DISCOUNT_CODES:
        return subtotal, 0

    discount_value = DISCOUNT_CODES[discount_code]

    if discount_code.startswith("FLAT"):
        discount_amount = discount_value
    else:
        discount_amount = subtotal * (discount_value / 100)

    # Fix for INC-011: Ensure discount_amount does not exceed the subtotal
    # This prevents the subtotal from going negative due to repeated or excessive discounts.
    discount_amount = min(subtotal, discount_amount)

    discounted_subtotal = subtotal - discount_amount
    return round(discounted_subtotal, 2), round(discount_amount, 2)

