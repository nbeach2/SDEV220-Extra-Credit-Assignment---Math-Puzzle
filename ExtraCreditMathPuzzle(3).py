import time

def reverse_number(num):
    # This converts the number to a string, reverses it, andd then turns it back into an integrgr.
    return int(str(num)[::-1])

def verify_number(num):
    # Checks if num * 4 equals the reverse of num
    product = str(num * 4)
    reversed_num = str(num)[::-1]
    return product == reversed_num

def find_reversed_numbers(digits):
    # Finds all numbers with a certain number of digits
    solutions = []

    start = 10 ** (digits - 1)
    end = 10 ** digits - 1

    # Shortcut - since the reversed number has the same number of digits, num * 4 also has to stay in that same digit range.

    end = end // 4

    for num in range(start, end + 1):
        if verify_number(num):
            solutions.append(num)

    return solutions

# Starts timing the program
start_time = time.time()

# Verifies example
num = 2178
print("Checking the example:")
print(f"{num} reversed is {reverse_number(num)}")
print(f"{num} * 4 = {num * 4}")

if verify_number(num):
    print("This works because the product equals the reversed number.")
else:
    print("This does not work.")

print()

# Check different digit lengths
for digits in range(4, 8):
    print(f"Checking {digits}-digit numbers...")
    answers = find_reversed_numbers(digits)

    if len(answers) == 0:
        print("No solutions found.")
    else:
        for value in answers:
            print(f"{value} * 4 = {value * 4}")

    print()

# Ends the timing of the program
end_time = time.time()
runtime = end_time - start_time

print(f"Program runtime: {runtime:.6f} seconds")