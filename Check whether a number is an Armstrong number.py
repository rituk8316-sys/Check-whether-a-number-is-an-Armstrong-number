# Check whether a number is an Armstrong number

# Taking input from user
num = int(input("Enter a number: "))

# Store original number
original_num = num

# Count number of digits
num_digits = len(str(num))

# Calculate sum of powers
sum_of_powers = 0

while num > 0:
    digit = num % 10
    sum_of_powers += digit ** num_digits
    num = num // 10

# Check Armstrong
if original_num == sum_of_powers:
    print("The number is an Armstrong number.")
else:
    print("The number is not an Armstrong number.")
