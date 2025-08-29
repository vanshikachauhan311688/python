# List of numbers
#numbers = [5, 2, 7, 1, 9, 3]

# Sorting the numbers in ascending order
#sorted_numbers = sorted(numbers)

# Printing the sorted numbers
#print("Numbers in ascending order:", sorted_numbers)
def fibonacci(n):
    fib_series = [0, 1]  # Initial values of Fibonacci series

    # Generate Fibonacci series up to the nth term
    for i in range(2, n):
        next_term = fib_series[-1] + fib_series[-2]
        fib_series.append(next_term)

    return fib_series

# Example: Generate Fibonacci series up to 10 terms
n = 10
fib_series = fibonacci(n)
print("Fibonacci series up to", n, "terms:", fib_series)
