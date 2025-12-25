import random
import scipy.integrate as spi

def f(x):
    return x ** 2

def monte_carlo_integration(func, a, b, num_samples=10000):
    y_max = func(b)
    count = 0

    for _ in range(num_samples):
        x_rand = random.uniform(a, b)
        y_rand = random.uniform(0, y_max)
        
        if y_rand <= func(x_rand):
            count += 1

    rectangle_area = (b - a) * y_max
    return (count / num_samples) * rectangle_area

# Параметри
a = 0
b = 2
N = 10000

# Розрахунки
mc_result = monte_carlo_integration(f, a, b, N)
quad_result, error = spi.quad(f, a, b)

print(f"Monte Carlo result: {mc_result}")
print(f"Quad result: {quad_result}")
print(f"Error: {abs(mc_result - quad_result)}")