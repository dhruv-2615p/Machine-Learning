import numpy as np
import matplotlib.pyplot as plt

X = np.linspace(0, 10, 50)
true_m, true_c = 2, 1
y = true_m * X + true_c + np.random.normal(0, 2, X.shape)

# plt.figure(figsize=(10, 6))
# plt.scatter(X, y, label='Data points', color='blue')
# plt.title('Input Data')
# plt.xlabel('X')
# plt.ylabel('y')
# plt.legend()
# plt.show()

m, c = 0.0, 0.0
learning_rate = 0.01
iterations = 2000

loss_history = []

for i in range(iterations):
    y_pred = m * X + c
    
    m_grad = (-2 / len(X)) * np.sum(X * (y - y_pred))
    c_grad = (-2 / len(X)) * np.sum(y - y_pred)

    m = m - learning_rate * m_grad
    c = c - learning_rate * c_grad

    loss = np.mean((y - y_pred) ** 2)
    loss_history.append(loss)

    if i % 10 == 0:
        print(f"Iteration {i}: m = {m:.4f}, c = {c:.4f}, loss = {loss:.4f}")

print(f"Final parameters: m = {m:.4f}, c = {c:.4f}")

plt.figure(figsize=(10, 6))
plt.scatter(X, y, label='Data points', color='blue')
plt.plot(X, m * X + c, label=f'Fitted line: y = {m:.4f}x + {c:.4f}', color='red')
plt.title('Gradient Descent: Line Fitting')
plt.xlabel('X')
plt.ylabel('y')
plt.legend()
plt.show()