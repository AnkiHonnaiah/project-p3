from corelib import add, subtract, shout, calc_discount

print("P3 using corelib v1.2.0")

# Basic math
print("Add:", add(100, 250))
print("Subtract:", subtract(500, 175))

# Updated shout (v1.2.0 trims spaces, adds !!!)
print("Shout:", shout("   hello from P3   "))

# Discount calculation
print("Discount:", calc_discount(200, 15))  # expect 170.0
