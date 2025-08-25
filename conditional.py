 1. Check if a number is even or odd
from os import name


def check_even_odd(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"

# 2. Find the largest of three numbers
def find_largest(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c

# 3. Categorize age
def categorize_age(age):
    if age < 13:
        return "Child"
    elif 13 <= age <= 19:
        return "Teen"
    else:
        return "Adult"

# 4. Determine triangle type
def triangle_type(a, b, c):
    if a == b == c:
        return "Equilateral"
    elif a == b or a == c or b == c:
        return "Isosceles"
    else:
        return "Scalene"

# Test all functions
if name == "main":
    # Test 1
    num = 7
    print(f"1. {num} is {check_even_odd(num)}")
    
    # Test 2
    a, b, c = 15, 8, 22
    print(f"2. Largest of {a}, {b}, {c} is {find_largest(a, b, c)}")
    
    # Test 3
    age = 16
    print(f"3. Age {age} is categorized as {categorize_age(age)}")
    
    # Test 4
    side1, side2, side3 = 5, 5, 5
    print(f"4. Triangle with sides {side1}, {side2}, {side3} is {triangle_type(side1, side2, side3)}")
    
    # Additional test cases
    print("\nAdditional test cases:")
    print(f"Even/Odd check: 10 is {check_even_odd(10)}")
    print(f"Largest of (3, 3, 3): {find_largest(3, 3, 3)}")
    print(f"Age 12: {categorize_age(12)}")
    print(f"Age 19: {categorize_age(19)}")
    print(f"Age 25: {categorize_age(25)}")
    print(f"Triangle (4, 4, 6): {triangle_type(4, 4, 6)}")
    print(f"Triangle (3, 4, 5): {triangle_type(3, 4, 5)}")
