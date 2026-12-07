def add(a,b):
    return a + b
def subtract(a,b):
    return a - b
def multiply(a,b):
    return a * b
def divide(a,b):
    if b == 0:
        return "Error: Division by zero is not allowed"
    return a / b
def show_menu():
    print("\n------ MY CALCULATOR  ------")
    print("1.Add")
    print("2.Subtract")
    print("3.Multiply")
    print("4.Divide")
    print("5.Exit")
while True:
    show_menu()
    choice = input("Choose an option:")
    if choice == "5":
        print("Goodbye! Calculator closed.")
        break
    if choice not in ("1","2","3","4"):
        print("Invalid choice! Please enter a number from 1 to 5.")
        continue
    num1 = float(input("Enter the first number:"))
    num2 = float(input("Enter the second number:"))
    if choice == "1":
        print(f"Sum of {num1} and {num2} is {add(num1,num2)}")
    elif choice == "2":
        print(f"Difference of {num1} and {num2} is {subtract(num1,num2)}")
    elif choice == "3":
        print(f"Product of {num1} and {num2} is {multiply(num1,num2)}")
    else:
        answer = divide(num1,num2)
        if answer is None:
            print("Error: You cannot divide by zero!")
        else:
            print(f"Qoutient of {num1} and {num2} is {answer:.2f}")
