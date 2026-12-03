# Q15: Calculate the total and average of five subject marks
m1 = float(input("Enter marks for subject 1: "))
m2 = float(input("Enter marks for subject 2: "))
m3 = float(input("Enter marks for subject 3: "))
m4 = float(input("Enter marks for subject 4: "))
m5 = float(input("Enter marks for subject 5: "))

total = m1 + m2 + m3 + m4 + m5
average = total / 5

print(f"Total Marks: {total}")
print(f"Average Marks: {average:.2f}")
