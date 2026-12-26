name = input("Enter Your Full Name: ")
father_name = input("Enter Your Father Name: ")
roll_no = input("Enter Your Roll No: ")
obtained_marks = float(input("Enter Obtained Marks: "))
total_marks = float(input("Enter Total Marks: "))
percentage = (obtained_marks / total_marks) * 100


print("\n---- Result Card ----\n")
print(f"{percentage:.2f} %")

if percentage >= 65:
  print(f"Congratulations {name} {father_name}! You Have Passed.")

else:
  percentage = 65 - percentage
  print(f"Short by {percentage:.2f}%")
