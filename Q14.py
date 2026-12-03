# Q14: Calculate simple interest using principal, rate, and time
principal = float(input("Enter principal amount: "))
rate = float(input("Enter rate of interest (%): "))
time = float(input("Enter time (in years): "))

simple_interest = (principal * rate * time) / 100
print(f"Simple Interest: {simple_interest:.2f}")
