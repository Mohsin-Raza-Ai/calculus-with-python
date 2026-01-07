import math

# Derivative function using the limit definition
def derivative(f, x, h=1e-5):
    return (f(x + h) - f(x)) / h

# Function f(x) = sin(x)
def sin_func(x):
    return math.sin(x)

# Point of evaluation
x = math.pi / 4

# Approximate derivative
approx_derivative = derivative(sin_func, x)

# Exact value
exact_value = math.cos(x)

print("Approximate derivative of sin(x) at x = pi/4:", approx_derivative)
print("Exact value cos(pi/4):", exact_value)
