#currency exchange

amount = float(input("Enter the amount : "))

source_currency = input("Enter the source currency (CAD,INR): ").upper()
target_currency = input("Enter the target currency (CAD,INR): ").upper()

try:
    if source_currency == "CAD":
        if target_currency == "INR":
            converted_amount = amount * 56.0
    elif source_currency == "INR":
        if target_currency == "CAD":
            converted_amount = amount * 0.018
    else:
        raise ValueError("Invalid source currency")
    print(f"{amount} {source_currency} is equal to {converted_amount:.2f} {target_currency}")
except ValueError as e:
    print(e)
