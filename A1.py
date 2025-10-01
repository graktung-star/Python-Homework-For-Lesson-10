def decimal_to_binary(decimal_number):
    if decimal_number == 0:
        return "0"
    binary = ""
    while decimal_number > 0:
        remainder = decimal_number % 2
        binary = str(remainder) + binary
        decimal_number = decimal_number // 2
    return binary

try:
    user_input = int(input("Enter a decimal number: "))
    if user_input < 0:
        print("Please enter a non-negative integer.")
    else:
        binary_result = decimal_to_binary(user_input)
        print(f"Binary equivalent: {binary_result}")
except ValueError:
    print("Invalid input. Please enter an integer.")