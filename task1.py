'''
Beckett Pizza Plaza – Four-for-Three Pricing System

This program calculates the payable amount for a pizza order
consisting of exactly four pizzas. Under the Four-for-Three offer,
the cheapest pizza is provided free of charge. The program also
computes and displays the percentage discount obtained by the customer.
'''

def get_valid_price(pizza_number):
    """
    Prompts the user for a valid pizza price.
    Ensures the price is a positive numeric value.
    """
    while True:
        try:
            price = float(input(f"Enter price of Pizza #{pizza_number}: "))
            if price > 0:
                return price
            else:
                print("Price must be greater than zero.")
        except ValueError:
            print("Invalid input. Please enter a numeric value.")

def main():
    print("Beckett Pizza Plaza 4-for-3 Offer")
    print("=" * 40)

    prices = []

    # Collect prices for four pizzas
    for i in range(1, 5):
        prices.append(get_valid_price(i))

    # Calculate totals
    original_total = sum(prices)
    cheapest_price = min(prices)
    final_total = original_total - cheapest_price
    discount_percentage = (cheapest_price / original_total) * 100

    # Display results
    print("\nOrder Summary")
    print("-" * 40)
    print(f"Total before discount : £{original_total:.2f}")
    print(f"Discount applied      : £{cheapest_price:.2f}")
    print(f"Amount to be paid     : £{final_total:.2f}")
    print(f"Discount achieved     : {discount_percentage:.2f}%")

if __name__ == "__main__":
    main()
