import math

# 1. Define the function f(x) = 1/x
def f(x):
    return 1 / x

# 2. Use the integral function provided in your screenshot
def integral(f, a, b, n=1000):
    delta_x = (b - a) / n
    total = 0
    for i in range(n):
        x_i = a + i * delta_x  # This is a Left Riemann Sum
        total += f(x_i) * delta_x
    return total

# 3. Calculate approximation for n = 5000
approx_value = integral(f, 1, 2, n=5000)
exact_value = math.log(2) # ln(2)

print(f"Approximation (n=5000): {approx_value:.5f}")
print(f"Exact Value (ln(2)):    {exact_value:.5f}")
print(f"Difference:            {abs(exact_value - approx_value):.5f}")