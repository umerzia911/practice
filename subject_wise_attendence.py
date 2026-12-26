def get_number(prompt, low, high):
  while True:
    try:
       value = int(input(prompt))
       if low <= value <= high:
          return value 
    except ValueError:
       pass
    print(f"Enter a Number between {low} & {high}")

count = get_number("Enter your Total Subjects (1-20): ",1,20)

total_attendence= 0
total_classes = 0
results = []

for i in range(count):
  print(f"\nSubjects {i + 1}")
  name = input("Enter Class name: ")
  classes = get_number("Enter the total number of classes(0-20)",0,20)
  attended = get_number("Enter the total Classes you have attended(0-20)",0,classes)
  attendence_class = attended/classes * 100

  total_attendence += attended
  total_classes  += classes
  results.append((name, attendence_class))
  x = total_attendence/total_classes * 100
print("\nSubject-wise Attendance")
for name, percent in results:
    print(f"{name}: {percent:.1f}%")

if x >= 100:
  print("\nInvalid Input")
elif x >= 80:
  print("\nYou will get 10 marks")
elif x >= 70:
  print("\nYou will get 8 marks")
elif x >= 60:
  print("\nYou will get 6 marks")
else:
  print("\nYou Cannot attend your final Exams")
print("\nYour total Semester Attendence is ",x)
print("\nSubject-wise Attendance")
