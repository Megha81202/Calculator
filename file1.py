print("Hello!")
x = float(input("Enter the first digit : "))
y = float(input("Enter the second digit : "))

operation = input("choose one among +, -, /, * : ")
if operation == "+" :
  addition = x+y
  print("Sum of x and y is", addition)
elif operation == "-" :
  sub = x-y
  print("Difference is :", sub)
elif operation == "*":
  mul = x*y
  print("product of x and y is", mul)
elif operation== "/" :
    if y==0:
     print("Invalid")
    else:
     div = x/y
     print("x divided by y is", div)
else:
  print("Invalid INPUT")