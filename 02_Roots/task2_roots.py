"""
Індивідуальне завдання 2. Нелінійне рівняння, варіант 8.
Методи: половинного поділу, хорд, Ньютона, простої ітерації.
Запуск: pip install matplotlib && python task2_roots.py
"""
import math
import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return x*x - 2*math.sin(2*x) - 0.5

def df(x):
    return 2*x - 4*math.cos(2*x)

def bisection(a, b, tol=1e-8, max_iter=1000):
    fa, fb = f(a), f(b)
    if fa * fb > 0:
        raise ValueError("На кінцях інтервалу функція має однакові знаки.")
    for k in range(1, max_iter + 1):
        c = (a + b) / 2
        fc = f(c)
        if abs(fc) < tol or (b - a) / 2 < tol:
            return c, k
        if fa * fc < 0:
            b, fb = c, fc
        else:
            a, fa = c, fc
    raise RuntimeError("Метод половинного поділу не збігся.")

def chords(a, b, tol=1e-8, max_iter=1000):
    fa, fb = f(a), f(b)
    if fa * fb > 0:
        raise ValueError("На кінцях інтервалу функція має однакові знаки.")
    for k in range(1, max_iter + 1):
        c = (a*fb - b*fa) / (fb-fa)
        fc = f(c)
        if abs(fc) < tol:
            return c, k
        if fa * fc < 0:
            b, fb = c, fc
        else:
            a, fa = c, fc
    raise RuntimeError("Метод хорд не збігся.")

def newton(x, tol=1e-8, max_iter=100):
    for k in range(1, max_iter + 1):
        derivative = df(x)
        if abs(derivative) < 1e-14:
            raise ZeroDivisionError("Похідна близька до нуля.")
        xn = x - f(x) / derivative
        if abs(xn-x) < tol:
            return xn, k
        x = xn
    raise RuntimeError("Метод Ньютона не збігся.")

def simple_iteration(x, lam, tol=1e-8, max_iter=1000):
    # φ(x)=x-λf(x); на вибраних інтервалах |φ'(x)|<1.
    for k in range(1, max_iter + 1):
        xn = x - lam*f(x)
        if abs(xn-x) < tol:
            return xn, k
        x = xn
    raise RuntimeError("Метод простої ітерації не збігся.")

def main():
    intervals = [(-0.2, -0.1, -0.15, -0.2),
                 (1.2, 1.4, 1.3, 0.15)]
    print("f(x)=x^2-2sin(2x)-0.5; точність 1e-8")
    for idx, (a,b,x0,lam) in enumerate(intervals, 1):
        print(f"\\nКорінь {idx}, інтервал [{a}, {b}]")
        results = [
            ("Половинний поділ", *bisection(a,b)),
            ("Хорди", *chords(a,b)),
            ("Ньютона", *newton(x0)),
            ("Проста ітерація", *simple_iteration(x0,lam)),
        ]
        for name, root, iterations in results:
            print(f"{name:20s}: x={root:.10f}; f(x)={f(root):.3e}; ітерацій={iterations}")

    grid = np.linspace(-1.6, 1.6, 1000)
    values = [f(float(x)) for x in grid]
    plt.figure(figsize=(9,5))
    plt.plot(grid, values, label="f(x)")
    plt.axhline(0, color="black", linewidth=0.8)
    plt.axvline(0, color="black", linewidth=0.5)
    plt.scatter([-0.1224711797, 1.2732509223], [0,0], color="red", zorder=3, label="Знайдені корені")
    plt.grid(True)
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.title("Графік f(x)=x²−2sin(2x)−0,5")
    plt.legend()
    plt.tight_layout()
    plt.savefig("task2_graph.png", dpi=160)
    plt.show()

if __name__ == "__main__":
    main()
