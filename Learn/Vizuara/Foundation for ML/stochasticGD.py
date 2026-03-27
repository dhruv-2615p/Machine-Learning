import numpy as np
import matplotlib.pyplot as plt
import time

def generate_data(num_samples):
    np.random.seed(42)
    X = np.random.rand(num_samples, 1) * 10
    y = 3 * X + 7 + np.random.randn(num_samples, 1)

    return X, y

def compute_loss(y_true, y_pred):
    return np.mean((y_true - y_pred) ** 2)

def batch_gradient_descent(X, y, epochs, lr=0.01):
    m, n = X.shape
    X = np.c_[np.ones((m, 1)), X]  # Add bias term
    theta = np.random.randn(n + 1, 1)
    losses = []

    for epoch in range(epochs):
        pred = X.dot(theta)
        errors = pred - y 
        gradients = 2 / m * X.T.dot(errors)
        theta -= lr * gradients
        loss = compute_loss(y, pred)
        losses.append(loss)

    return theta, losses

def stochastic_gradient_descent(X, y, epochs, lr=0.01):
    m, n = X.shape
    X = np.c_[np.ones((m, 1)), X]  # Add bias term
    theta = np.random.randn(n + 1, 1)
    losses = []

    for epoch in range(epochs):
        random_indices = np.random.randint(m)
        xi = X[random_indices : random_indices + 1]
        yi = y[random_indices : random_indices + 1]
        prediction = xi.dot(theta)
        error = prediction - yi
        gradients = 2 * xi.T.dot(error)
        theta -= lr * gradients
        loss = compute_loss(y, X.dot(theta))
        losses.append(loss)
    return theta, losses

small_dataset_size = 1000
large_dataset_size = 100000

X_small, y_small = generate_data(small_dataset_size)
X_large, y_large = generate_data(large_dataset_size)

start_time = time.time()
theta_bgd_small, losses_bgd_small = batch_gradient_descent(X_small, y_small, epochs=1000, lr=0.01)
time_bgd_small = time.time() - start_time

start_time = time.time()
theta_bgd_large, losses_bgd_large = batch_gradient_descent(X_large, y_large, epochs=1000, lr=0.01)
time_bgd_large = time.time() - start_time

start_time = time.time()
theta_sgd_small, losses_sgd_small = stochastic_gradient_descent(X_small, y_small, epochs=1000, lr=0.01)
time_sgd_small = time.time() - start_time

start_time = time.time()
theta_sgd_large, losses_sgd_large = stochastic_gradient_descent(X_large, y_large, epochs=1000, lr=0.01)
time_sgd_large = time.time() - start_time

print(f"Batch Gradient Descent (Small Dataset) Time: {time_bgd_small:.4f} s, final loss: {losses_bgd_small[-1]:.4f}")
print(f"Batch Gradient Descent (Large Dataset) Time: {time_bgd_large:.4f} s, final loss: {losses_bgd_large[-1]:.4f}")
print(f"Stochastic Gradient Descent (Small Dataset) Time: {time_sgd_small:.4f} s, final loss: {losses_sgd_small[-1]:.4f}")
print(f"Stochastic Gradient Descent (Large Dataset) Time: {time_sgd_large:.4f} s, final loss: {losses_sgd_large[-1]:.4f}")

plt.figure(figsize=(12, 6))
plt.subplot(1, 2, 1)
plt.plot(losses_bgd_small, label="Batch GD (Small Dataset)")
plt.plot(losses_sgd_small, label="Stochastic GD (Small Dataset)")
plt.xlabel("Epochs")
plt.ylabel("Loss")
plt.legend()
plt.title("Small Dataset")

plt.subplot(1, 2, 2)
plt.plot(losses_bgd_large, label="Batch GD (Large Dataset)")
plt.plot(losses_sgd_large, label="Stochastic GD (Large Dataset)")
plt.title("Large Dataset")
plt.xlabel("Epochs")
plt.ylabel("Loss")
plt.legend()
plt.title("Large Dataset")
plt.tight_layout()
plt.show()