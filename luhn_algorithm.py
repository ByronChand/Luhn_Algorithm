def verify_card_number(card_number):
    """
    Verifies whether a credit card number is valid using the Luhn algorithm.
    
    Parameters:
    card_number (str): The credit card number as a string, which may contain spaces or dashes.
    
    Returns:
    str: 'VALID!' if the card number is valid according to Luhn's algorithm, otherwise 'INVALID!'.
    """
    # Remove spaces and dashes
    cleaned = card_number.replace(" ", "").replace("-", "")
    
    # Ensure all characters are digits
    if not cleaned.isdigit():
        return "INVALID!"
    
    # Convert to a list of integers
    digits = [int(d) for d in cleaned]
    
    # Apply Luhn algorithm: double every second digit from the right (excluding the check digit)
    for i in range(len(digits) - 2, -1, -2):
        doubled = digits[i] * 2
        if doubled > 9:
            doubled -= 9
        digits[i] = doubled
    
    # Sum all digits
    total = sum(digits)
    
    # Check if divisible by 10
    if total % 10 == 0:
        return "VALID!"
    else:
        return "INVALID!"


# Tests
print(verify_card_number('453914889'))                # VALID!
print(verify_card_number('4111-1111-1111-1111'))     # VALID!
print(verify_card_number('453914881'))               # INVALID!
print(verify_card_number('1234 5678 9012 3456'))     # INVALID!
