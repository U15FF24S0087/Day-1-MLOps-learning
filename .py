unit = int(input("Enter electricity units: "))

if unit <= 200:
    charges = unit * 0.5

elif unit <= 400:
    charges = unit * 0.65 + 100

elif unit <= 600:
    charges = unit * 0.8 + 200

else:
    charges = unit * 1.0 + 300

print("Electricity Bill:", charges)
