import random
import numpy as np
import matplotlib.pyplot as plt


def f(x: float) -> float:
    return x ** 2


a = 0  # нижня межа
b = 2  # верхня межа


def monte_carlo_integral(func, a: float, b: float, n: int, seed: int | None = 42) -> float:
    if seed is not None:
        random.seed(seed)

    s = 0.0
    for _ in range(n):
        x = random.uniform(a, b)
        s += func(x)

    return (b - a) * (s / n)


def main():
    x = np.linspace(-0.5, 2.5, 400)
    y = f(x)

    fig, ax = plt.subplots()
    ax.plot(x, y, linewidth=2)

    ix = np.linspace(a, b, 200)
    iy = f(ix)
    ax.fill_between(ix, iy, alpha=0.3)

    ax.set_xlim([x[0], x[-1]])
    ax.set_ylim([0, float(max(y)) + 0.1])
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.axvline(x=a, linestyle="--")
    ax.axvline(x=b, linestyle="--")
    ax.set_title(f"Графік інтегрування f(x)=x^2 від {a} до {b}")
    ax.grid(True)
    plt.show()

    # Метод Монте-Карло
    N = 200_000  
    mc_result = monte_carlo_integral(f, a, b, N)

    # Аналітична перевірка
    # ∫ x^2 dx = x^3/3, тому ∫_0^2 x^2 dx = 8/3
    analytic_result = (b ** 3 - a ** 3) / 3

    print("=== Обчислення визначеного інтеграла (Монте-Карло) ===")
    print(f"Функція: f(x) = x^2")
    print(f"Межі інтегрування: [{a}; {b}]")
    print(f"N (кількість випадкових точок): {N}")
    print(f"Monte-Carlo результат: {mc_result}")

    print("\n=== Перевірка (аналітично) ===")
    print(f"Аналітичний результат: {analytic_result}")
    print(f"Абсолютна похибка: {abs(mc_result - analytic_result)}")


if __name__ == "__main__":
    main()
