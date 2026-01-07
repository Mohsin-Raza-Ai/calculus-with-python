def predict(x, m, c):
    return [m * xi + c for xi in x]

def mse(y_pred, y):
    n = len(y)
    return sum((y_pred[i] - y[i])**2 for i in range(n)) / n
def gradients(x, y, m, c):
    n = len(x)
    dm = 0
    dc = 0

    for i in range(n):
        error = (m * x[i] + c) - y[i]
        dm += error * x[i]
        dc += error

    dm *= 2 / n
    dc *= 2 / n

    return dm, dc
def gradient_descent(x, y, m, c, lr):
    dm, dc = gradients(x, y, m, c)
    m = m - lr * dm
    c = c - lr * dc
    return m, c
def train(x, y, lr=0.01, epochs=1000):
    m, c = 0.0, 0.0  # initial guess

    for epoch in range(epochs):
        y_pred = predict(x, m, c)
        loss = mse(y_pred, y)
        m, c = gradient_descent(x, y, m, c, lr)

        if epoch % 100 == 0:
            print(f"Epoch {epoch}: m={m:.4f}, c={c:.4f}, loss={loss:.6f}")

    return m, c
x = [1, 2, 3, 4]
y = [2, 4, 6, 8]

m, c = train(x, y, lr=0.01, epochs=1000)

print("\nFinal parameters:")
print("m =", m)
print("c =", c)
m = 2
c = 0
