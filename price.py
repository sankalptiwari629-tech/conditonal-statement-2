house_price = 1000000
buyer_creditscore = input("What is the buyer's credit score? (good/bad): ")
if buyer_creditscore == "good":
    down_payment = 0.1 * house_price
else:
    down_payment = 0.2 * house_price

print(f"down payment: {down_payment}")
