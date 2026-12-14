def calculate_percentage(obtained_marks, total_marks):
    percentage = (obtained_marks / total_marks) * 100
    return percentage

obtained = float(input("Enter Your obtained marks: "))
total = float(input("Enter Total Marks: "))

print(f"Your Percentage is: {calculate_percentage(obtained, total):.2f}%")
