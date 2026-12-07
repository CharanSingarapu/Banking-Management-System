def validate_amount(amount, allow_zero=False):  # Amount ni check chese function; zero default ga allow kaadu.
    if type(amount) is not int:  # Mana demo lo whole rupees (integers) matrame accept chestham.
        raise TypeError("Amount must be a whole number")  # Wrong data type ni reject chestham.
    if amount < 0 or (amount == 0 and not allow_zero):  # Negative amount leda allow kaani zero check.
        raise ValueError("Enter a valid positive amount")  # Invalid amount tho operation aapestham.
    return amount  # Valid amount ni caller ki return chestham.


def validate_customer(name, age, mobile, email, address):  # Customer fields anni validate chestham.
    if not name.strip() or not address.strip():  # Empty name/address ni check chestham.
        raise ValueError("Name and address are required")  # Details compulsory ani cheptham.
    if type(age) is not int or not 1 <= age <= 120:  # Age integer ga 1-120 madhyalo undali.
        raise ValueError("Enter a valid age")  # Age valid kaakapothe error.
    if len(mobile) != 10 or not mobile.isascii() or not mobile.isdigit():  # Demo kosam 10 ASCII digit mobile number rule.
        raise ValueError("Mobile number must contain 10 digits")  # Wrong mobile number reject chestham.
    parts = email.split("@")  # Email ni @ daggara split chesi list ga teesukuntam.
    if len(parts) != 2 or not parts[0] or "." not in parts[1] or any(c.isspace() for c in email):  # Basic email format check; full validation kaadu.
        raise ValueError("Enter a valid email")  # Basic format correct kaakapothe error.
