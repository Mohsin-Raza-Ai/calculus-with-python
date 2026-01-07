import math

def shifted_bell(x):
    return math.exp(-(x - 1)**2)
def integrate(f, a, b, n=2000):
    dx = (b - a) / n
    total = 0.5 * (f(a) + f(b))
    for i in range(1, n):
        total += f(a + i * dx)
    return total * dx

area_0_2 = integrate(shifted_bell, 0, 2)

print("Area under shifted bell curve from 0 to 2:", area_0_2)
