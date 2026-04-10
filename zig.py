print("=== Unit Converter ===")
print("1. USD to ZWG")
print("2. Rands to ZWG")
print("3. Pounds to ZWG")

choice = input("Choose an option (1/2/3): ")
amount = float(input("Enter amount: "))

# Conversion rates (example values – you can change them)
usd_to_zwg = 13
rand_to_zwg = 0.7
pound_to_zwg = 16

if choice == "1":
    print("ZWG:", amount * usd_to_zwg)

elif choice == "2":
    print("ZWG:", amount * rand_to_zwg)

elif choice == "3":
    print("ZWG:", amount * pound_to_zwg)

else:
    print("Invalid option")