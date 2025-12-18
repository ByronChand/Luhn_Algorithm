# Credit Card Validator Using the Luhn Algorithm

## Overview

This project implements a **credit card validator** using the **Luhn Algorithm**, a widely used checksum formula that helps verify the validity of identification numbers like credit cards, IMEI numbers, and other numeric IDs. The validator takes a credit card number as input (with or without spaces or dashes) and determines if it is **VALID** or **INVALID** according to the Luhn algorithm.

---

## What is the Luhn Algorithm?

The **Luhn Algorithm**, also called **modulus 10** or **mod 10**, is a simple mathematical formula used to check whether a number (like a credit card number) is valid. It was created by **Hans Peter Luhn** in 1954.

The algorithm works as follows:

1. **Starting from the rightmost digit (the check digit), move left.**
2. **Double every second digit** (excluding the check digit).
3. **If doubling results in a number greater than 9, subtract 9** (or sum the digits).
4. **Sum all the digits** (including the check digit).
5. **If the total is divisible by 10, the number is valid; otherwise, it is invalid.**

---

### Example

Let's take the number `453914881`:

| Account Number     | 4                                      | 5  | 3 | 9  | 1 | 4 | 8 | 8  | 1 |
| ------------------ | -------------------------------------- | -- | - | -- | - | - | - | -- | - |
| Double every other | 4                                      | 10 | 3 | 18 | 1 | 8 | 8 | 16 | 1 |
| Sum digits > 9     | 4                                      | 1  | 3 | 9  | 1 | 8 | 8 | 7  | 1 |
| Sum all digits     | 4 + 1 + 3 + 9 + 1 + 8 + 8 + 7 + 1 = 42 |    |   |    |   |   |   |    |   |

Since 42 is **not divisible by 10**, the card number is **INVALID**.

---

## Why Use the Luhn Algorithm?

* To **quickly validate credit card numbers** without contacting a bank.
* To **prevent simple data entry errors**, like typos in card numbers.
* Widely used in **banking, e-commerce, and identification systems**.

It **does not** detect fraud but ensures that the number **follows a correct structure**.

---

## Code Explanation

```python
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
```

### Step-by-Step:

1. **Cleaning Input:**
   The code removes spaces or dashes so that inputs like `4111-1111-1111-1111` or `1234 5678 9012 3456` work seamlessly.

2. **Validation of Digits:**
   Checks if the cleaned input contains only numbers. If not, it immediately returns `INVALID!`.

3. **Convert to List of Integers:**
   The card number string is converted into a list of integers for easy manipulation.

4. **Luhn Doubling Process:**

   * Starting from the **second-to-last digit**, double every other digit moving left.
   * If doubling gives a number > 9, subtract 9 to reduce it to a single digit.

5. **Summing Digits:**
   The code sums all digits after doubling adjustments.

6. **Final Check:**
   If the total sum is divisible by 10, the card is `VALID!`; otherwise, it is `INVALID!`.

---

## Example Usage

```python
print(verify_card_number('453914889'))                # VALID!
print(verify_card_number('4111-1111-1111-1111'))     # VALID!
print(verify_card_number('453914881'))               # INVALID!
print(verify_card_number('1234 5678 9012 3456'))     # INVALID!
```

---

## Diagram (Text Representation)

```
Card Number:      4   5   3   9   1   4   8   8   1
Double every other -> 4  10   3  18   1   8   8  16   1
Subtract 9 if > 9 -> 4   1   3   9   1   8   8   7   1
Sum all digits -> 42
Result divisible by 10? -> No -> INVALID
```

---

## Conclusion

This project provides a **simple and reliable way to validate credit card numbers** using Python. The Luhn algorithm ensures that numbers **follow a structurally valid pattern**, which is a crucial first step in payment processing and data validation.