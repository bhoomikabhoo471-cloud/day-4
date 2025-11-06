

# Type Casting Example in Python

# Taking input as string
num_str = input("Enter a number: ")

# Converting (type casting) string to integer
num_int = int(num_str)

# Converting integer to float
num_float = float(num_int)

# Converting integer to string again
num_again_str = str(num_int)

# Displaying the results
print("String value:", num_str, " (type:", type(num_str), ")")
print("Integer value:", num_int, " (type:", type(num_int), ")")
print("Float value:", num_float, " (type:", type(num_float), ")")
print("Converted back to String:", num_again_str, " (type:", type(num_again_str), ")")

