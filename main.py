from math_utils.prime import is_prime
from math_utils.fibonacci import generate_fibonacci
from math_utils.factorial import factorial
from string_utils.palindrome import is_palindrome

def main():
    while True:
        print("\n🧩Logical Toolkit")
        print("1. Check Prime Number")
        print("2. Generate Fibonacci Sequence")
        print("3. Calculate Factorial")
        print("4. Check Palindrome String")
        print("5. Exit")

        choice = input("Enter your choice: ")
 
        if choice == '1':
            num = int(input("Enter a number: "))
            print(f"{num} is {'prime' if is_prime(num) else 'not prime'}.")

        elif choice == '2':
            limit = int(input("Generate Fibonacci up to: "))
            print("Sequence:", generate_fibonacci(limit))

        elif choice == '3':
            num = int(input("Enter a number: "))
            print(f"Factorial of {num} = {factorial(num)}")
        
        elif choice == '4':
            text = input("Enter a string: ")
            print(f"'{text}' is {'a palindrome' if is_palindrome(text) else 'not a palindrome'}.")
 
        elif choice == '5':
            print("Exiting... Goodbye!")
            break
        
        else:
            print("Invalid choice. Try again.")
if __name__ == "__main__":
    main()