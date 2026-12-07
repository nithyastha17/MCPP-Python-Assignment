import mymath
def show_menu():
    print("1.Factorial")
    print("2.Prime check")
    print("3.Reverse number")
    print("4.Palindrome check")
    print("5.Exit")
while True:
    show_menu()
    choice = input("Choose an option:")
    if choice == "5":
        print("Goodbye! Program closed.")
        break
    if choice not in ("1", "2", "3", "4"):
        print("Invalid choice! Please enter a number from 1 to 5.")
        continue
    num = int(input("Enter a whole number:"))
    if choice == "1":
        answer = mymath.factorial(num)
        if answer is None:
            print("Factorial is not defined for negative numbers.")
        else:
            print(f"Factorial of {num} is {answer}")
    elif choice == "2":
        if mymath.is_prime(num):
            print(f"{num} is a prime number.")
        else:
            print(f"{num} is NOT a prime number.")
    elif choice == "3":
        answer = mymath.reverse_number(num)
        if answer is None:
            print("Please enter a non-negative number to reverse.")
        else:
            print(f"Reverse of {num} is {answer}")
    else:
        if mymath.is_palindrome(num):
            print(f"{num} is a palindrome.")
        else:
            print(f"{num} is NOT a palindrome.")