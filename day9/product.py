'''
21. Create a program that asks for:
Product name
Quantity
Price per item
Tax rate (as a percentage)
Then calculates and displays a formatted receipt showing subtotal, tax amount, and total.
'''




if __name__ == "__main__":
    # Asking for inputs
    product_name = input("Enter product name: ")
    quantity = int(input("Enter quantity: "))
    price_per_item = float(input("Enter price per item: "))
    tax_rate = float(input("Enter tax rate (%): "))

    # Calculations
    subtotal = quantity * price_per_item
    tax_amount = subtotal * (tax_rate / 100)
    total = subtotal + tax_amount

    # Displaying formatted receipt
    print("\n========== RECEIPT ==========")
    print(f"Product:      {product_name}")
    print(f"Quantity:     {quantity}")
    print(f"Price/item:   ${price_per_item:.2f}")
    print(f"Subtotal:     ${subtotal:.2f}")
    print(f"Tax ({tax_rate}%): ${tax_amount:.2f}")
    print(f"TOTAL:        ${total:.2f}")
    print("=============================")
