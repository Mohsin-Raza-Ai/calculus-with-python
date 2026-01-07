Below is a **clean, well-structured `README.md`** you can directly use for this lab manual.
It is written in **Markdown**, suitable for GitHub or course submission.

---

# 📘 Lab Manual: Functions and Calculus in Python

**Module:** Data Science – L-19
**Instructor:** Haffiz-Ud-Din

---

## 🎯 Objective

This lab introduces **basic calculus concepts** implemented in **pure Python** using **functional programming**, without relying on external scientific or machine learning libraries. Students will learn numerical differentiation, integration, optimization, and apply these concepts to a simple machine learning task.

---

## 🧩 Requirements

* Python 3.x
* Standard library only (`math` allowed)
* No external libraries (NumPy, SciPy, etc.)

---

## 📌 Part 1: Understanding Functions in Python

### Objective

Define and work with mathematical functions using Python.

### Example

```python
def f(x):
    return x ** 2

print("f(2) =", f(2))
print("f(5) =", f(5))
```

### 🔹 Challenge 1

Define a function:
[
g(x) = 3x + 2
]
Compute:

* `g(4)`
* `g(-1)`

---

## 📌 Part 2: Numerical Derivative Approximation

### Objective

Approximate derivatives using the **limit definition**:
[
f'(x) = \lim_{h \to 0} \frac{f(x+h) - f(x)}{h}
]

### Example

```python
def derivative(f, x, h=1e-5):
    return (f(x + h) - f(x)) / h
```

### Tests

* ( f(x) = x^2 ) at `x = 3`
* ( f(x) = x^3 ) at `x = 2`

### 🔹 Challenge 2

Approximate:
[
\frac{d}{dx}(\sin x) \text{ at } x = \frac{\pi}{4}
]
Compare with:
[
\cos\left(\frac{\pi}{4}\right) \approx 0.707
]

---

## 📌 Part 3: Numerical Integration (Riemann Sum)

### Objective

Approximate definite integrals using **Riemann sums**:
[
\int_a^b f(x),dx \approx \sum f(x_i^*) \Delta x
]

### Example

```python
def integral(f, a, b, n=1000):
    delta_x = (b - a) / n
    total = 0
    for i in range(n):
        x_i = a + i * delta_x
        total += f(x_i) * delta_x
    return total
```

### Tests

* ( \int_0^1 x^2 dx )
* ( \int_0^3 2x dx )

### 🔹 Challenge 3

Approximate:
[
\int_1^2 \frac{1}{x} dx
]
Compare with:
[
\ln(2) \approx 0.693
]

---

## 📌 Part 4: Gradient Descent (Optimization)

### Objective

Find the minimum of a function using **gradient descent**.

### Example

```python
def gradient_descent(f, initial_x, learning_rate=0.01, epochs=100):
    x = initial_x
    for _ in range(epochs):
        grad = derivative(f, x)
        x = x - learning_rate * grad
    return x
```

### Test Function

[
f(x) = (x - 3)^2
]

### 🔹 Challenge 4

Minimize:
[
f(x) = x^4 - 5x^2 + 6
]

* Start from `x = 2`
* Try different learning rates

---

## 📌 Part 5: Area Under Curve for Probability Density

### Objective

Approximate probability under a **normal-like curve** using numerical integration.

### Example

```python
import math

def bell_curve(x):
    return math.exp(-x**2)
```

### Test

Approximate area from `-2` to `2` and normalize by `√π`.

### 🔹 Challenge 5

Modify the function:
[
f(x) = e^{-(x-1)^2}
]

* Compute area from `0` to `2`
* Interpret result as probability

---

## 🚀 Final Project Challenge: Linear Regression from Scratch

### Objective

Implement **simple linear regression using gradient descent** without ML libraries.

### Requirements

* Loss function:
  [
  \text{MSE} = \frac{1}{n} \sum (y_{pred} - y)^2
  ]
* Compute gradients w.r.t.:

  * slope `m`
  * intercept `c`
* Update parameters using gradient descent
* Test on:

```python
x = [1, 2, 3, 4]
y = [2, 4, 6, 8]
```

---

## 📝 Notes to Students

* ✅ Use only the `math` library if needed
* ✅ Follow **functional programming** principles
* ❌ Avoid classes
* ✅ Test functions with multiple inputs
* ✅ Compare numerical results with analytical solutions

---

## 📚 Learning Outcomes

By completing this lab, students will:

* Understand numerical calculus concepts
* Implement optimization algorithms from scratch
* Build intuition for machine learning foundations
* Gain confidence in functional Python programming

---

✨ **End of Lab Manual** ✨
