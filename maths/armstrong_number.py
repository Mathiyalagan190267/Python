"""
Check whether a number is an Armstrong number or not.

An Armstrong number (also known as a narcissistic number) is a number that is
equal to the sum of its own digits each raised to the power of the number of digits.

For example:
- 153 = 1³ + 5³ + 3³ = 153
- 9474 = 9⁴ + 4⁴ + 7⁴ + 4⁴ = 9474
"""

def is_armstrong(number: int) -> bool:
    """
    Check if the given integer is an Armstrong number.

    >>> is_armstrong(153)
    True
    >>> is_armstrong(9474)
    True
    >>> is_armstrong(10)
    False
    >>> is_armstrong(370)
    True
    """
    if number < 0:
        raise ValueError("Number must be non-negative")

    digits = [int(d) for d in str(number)]
    power = len(digits)
    return number == sum(d ** power for d in digits)


if __name__ == "__main__":
    import doctest
    doctest.testmod()
