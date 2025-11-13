# Calculator App  (CLI)

def add(x, y):
    return x + y

def sub(x, y):
    return x - y

def mul(x, y):
    return x * y

def div(x, y):
    if y == 0:
        return "Cannot divide by zero!"
    return x / y

def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")

def main():
    while True:
        print("\n===== CALCULATOR =====")
        print("a) Add")
        print("b) Subtract")
        print("c) Multiply")
        print("d) Divide")
        print("e) Exit")
        choice = input("Choose (a-e): ").strip().lower()

        if choice == 'e':
            print("Goodbye!")
            break

        if choice not in ('a', 'b', 'c', 'd'):
            print("Invalid option — try again.")
            continue

        n1 = get_number("Enter first number: ")
        n2 = get_number("Enter second number: ")

        if choice == 'a':
            print("Result =", add(n1, n2))
        elif choice == 'b':
            print("Result =", sub(n1, n2))
        elif choice == 'c':
            print("Result =", mul(n1, n2))
        elif choice == 'd':
            print("Result =", div(n1, n2))

if __name__ == "__main__":
    main()
