# Name: Komal Sahu
# ERP: RU-25-10691
# Unit: 2
# Question No: 2.2

# Global variable
count = 0

# Recursive Fibonacci
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

# Recursive Factorial
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n-1)

# Recursive List Sum
def list_sum(numbers):
    if len(numbers) == 0:
        return 0
    return numbers[0] + list_sum(numbers[1:])

# Recursive Binary Search
def binary_search(arr, key, low=0, high=None):
    if high is None:
        high = len(arr) - 1

    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == key:
        return mid
    elif key < arr[mid]:
        return binary_search(arr, key, low, mid-1)
    else:
        return binary_search(arr, key, mid+1, high)

# Function with default and keyword arguments
def calculate(a, b=10):
    global count
    count += 1
    return a + b

# Main Program
print("--- RECURSIVE TOOLKIT ---")

n = int(input("Enter a number: "))

if n >= 0:
    print("Fibonacci:", fibonacci(n))
    print("Factorial:", factorial(n))
else:
    print("Enter a non-negative number.")

numbers = list(map(int, input("Enter numbers separated by space: ").split()))

print("List Sum:", list_sum(numbers))

# Sorting for binary search
numbers.sort()
print("Sorted List:", numbers)

key = int(input("Enter number to search: "))
result = binary_search(numbers, key)

if result != -1:
    print("Element found at index:", result)
else:
    print("Element not found.")

# Lambda, Map and Filter
squares = list(map(lambda x: x*x, numbers))
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))

print("Squares:", squares)
print("Even Numbers:", even_numbers)

# Function call
print("Addition:", calculate(20, b=30))
print("Function calls:", count)