def add(n1, n2):
    return n1 + n2
def subtract(n1, n2):
    return n1 - n2
def multiply(n1, n2):
    return n1 * n2
def divide(n1, n2):
    return n1 / n2

operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide
}
def Calculator():
    should_continue = True
    num1 = float(input("Enter a number: "))
    while should_continue:
        for symbol in operations:
            print(symbol)
        operations_symbol = input("Enter a operation: ")
        num2 = float(input("Enter another number: "))
        answer = operations[operations_symbol](num1, num2)
        print(f"{num1} {operations_symbol} {num2} = {answer}")

        choice = input(f"Type 'y' to continue with your answer: {answer} or 'n' to exit: ")
        if choice == "y":
            num1=answer
        else:
            should_continue = False
            print("Thank you for using this program!")
            Calculator()
Calculator()

