def get_number (prompt, low, high):
    while True:
        try:
            value = float(input(prompt))
        except ValueError:
            print("Enter a valid Number")
            continue
        if low <= value <= high:
            return value
            print("Enter a number between {low} & {high}")

count = int(get_number("How many Subjects?", 1, 15))

total_points = 0
total_credits = 0
for i in range(count):
     print(f"\nSubject {i + 1}")
     get_points = get_number("Enter your points (0-4): ", 0, 4)
     get_credits = get_number("Enter your credits (1-5): ",1, 5)

     total_points +=  get_points * get_credits
     total_credits += get_credits

     gpa = total_points/total_credits
print("Your GPA is : ",gpa)  
