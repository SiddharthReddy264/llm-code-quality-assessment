# Task: Calculate the final price after a discount.
# I wrote this to show how a basic AI might miss real-world edge cases.

def get_final_price(price, discount_percent):
    """
    Standard logic that most basic models would provide.
    """
    # BUG: If discount_percent is 100+, it should be free, not negative.
    # BUG: If price is a string (common in web forms), this crashes.
    reduction = price * (discount_percent / 100)
    return price - reduction

# --- MY IMPROVED VERSION ---

def get_final_price_robust(price, discount_percent):
    """
    This is how I'd actually write it to prevent crashes.
    """
    try:
        price = float(price)
        discount = float(discount_percent)
    except (ValueError, TypeError):
        return "Error: Please provide numeric values."

    if price < 0:
        return 0
    
    # Ensuring the discount stays between 0% and 100%
    actual_discount = max(0, min(100, discount))
    
    final = price * (1 - (actual_discount / 100))
    return round(final, 2)

# Testing it out
print(f"Standard: {get_final_price(100, 110)}")       # Returns -10 (Wrong)
print(f"My Version: {get_final_price_robust(100, 110)}") # Returns 0.0 (Correct)