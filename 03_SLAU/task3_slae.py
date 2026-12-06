"""
Індивідуальне завдання 3. Розв'язання СЛАР, варіант 8.
Методи Гаусса, Холецького, Зейделя та простої (Якобі) ітерації.
Для ітерацій використано нормальну систему A.T*A*x=A.T*b, оскільки
початкова матриця не є симетричною і додатно визначеною.
Запуск: pip install numpy && python task3_slae.py
"""
import numpy as np

A = np.array([[ 2., -5.,  2.],
              [ 1.,  1., -4.],
              [-7.,  3.,  2.]])
b = np.array([-2., -4., -4.])
EPS = 0.5e-3
EXACT = np.array([2., 2., 2.])

def gaussian(A, b):
    return np.linalg.solve(A, b)

def cholesky_normal_equations(A, b):
    B, c = A.T @ A, A.T @ b
    L = np.linalg.cholesky(B)
    y = np.linalg.solve(L, c)
    return np.linalg.solve(L.T, y)

def jacobi(B, c, eps=EPS, max_iter=100000):
    x = np.zeros(len(c))
    D = np.diag(B)
    R = B - np.diagflat(D)
    for k in range(1, max_iter + 1):
        xn = (c - R @ x) / D
        if np.max(np.abs(xn-x)) < eps:
            return xn, k
        x = xn
    raise RuntimeError("Метод простої ітерації не збігся.")

def seidel(B, c, eps=EPS, max_iter=100000):
    x = np.zeros(len(c))
    for k in range(1, max_iter + 1):
        old = x.copy()
        for i in range(len(c)):
            left = B[i, :i] @ x[:i]
            right = B[i, i+1:] @ old[i+1:]
            x[i] = (c[i] - left - right) / B[i, i]
        if np.max(np.abs(x-old)) < eps:
            return x, k
    raise RuntimeError("Метод Зейделя не збігся.")

def report(name, x, iterations=None):
    error = np.max(np.abs(x-EXACT))
    residual = np.linalg.norm(A@x-b, ord=np.inf)
    extra = f"; ітерацій={iterations}" if iterations is not None else ""
    print(f"{name:28s}: x={x}; max|x-xточн|={error:.8f}; ||Ax-b||∞={residual:.3e}{extra}")

def main():
    B, c = A.T @ A, A.T @ b
    print("Початкова система:")
    print(A, "\\nx =", b)
    print("\\nНормальна система для Холецького та ітерацій:")
    print(B, "\\nc =", c)
    report("Метод Гаусса", gaussian(A,b))
    report("Метод Холецького", cholesky_normal_equations(A,b))
    xj, kj = jacobi(B,c)
    report("Проста ітерація (Якобі)", xj, kj)
    xs, ks = seidel(B,c)
    report("Метод Зейделя", xs, ks)
    print("\\nТочний розв'язок для контролю:", EXACT)

if __name__ == "__main__":
    main()
