
# Program to show the use of identity operators

a = 10
b = 10
c = [1, 2, 3]
d = [1, 2, 3]

print(a is b)      # True  (same memory location)
print(c is d)      # False (different memory locations)
print(c is not d)  # True  (they are not the same object)

