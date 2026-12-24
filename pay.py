hrs = input("Enter your hours:")
rate= input("Enter your hourly rate:")
try:
  h = float(hrs)
  r = float(rate)
except ValueError:
  print("Error: invalid input")
if h <= 40:
  regular = 40 * r
  print("Pay:", regular)
else:
  overtime = (h - 40)  * (r * 1.5)
  Pay= regular + overtime
  print("Your Total Pay is:",Pay)
