
fuel = input("Enter fuel type (Petrol/Diesel): ")
quantity = float(input("Enter quantity in litres: "))
price = float(input("Enter price per litre: "))

total = quantity * price

print("\n----- FUEL BILL -----")
print("Fuel Type:", fuel)
print("Quantity:", quantity, "litres")
print("Price per litre:", price)
print("Total Cost:", total)
