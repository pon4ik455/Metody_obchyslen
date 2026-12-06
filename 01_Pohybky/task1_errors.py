"""
Індивідуальне завдання 1. Теорія похибок, варіант 8.
Запуск: python task1_errors.py
"""
import math

EPS = 1e-4

def rel_error(abs_error, approx):
    return abs_error / abs(approx) if approx else float("inf")

def task1():
    print("1. Округлення до трьох значущих цифр")
    for x in (315.55356, -0.5432, 7.62564):
        # Для заданих значень округлення до трьох значущих цифр:
        digits = 3 - math.floor(math.log10(abs(x))) - 1
        rounded = round(x, digits)
        delta = abs(x - rounded)
        print(f"x={x:g}; x*={rounded:g}; Δ={delta:.10g}; δ={rel_error(delta, rounded):.10g}")

def task2():
    print("\n2. Завдання на правильні цифри та похибки")
    # a) Кількість правильних значущих цифр:
    x, dx = 1.802, 0.1e-2
    print(f"a) x*={x}; Δ={dx}; гарантовано правильні значущі цифри: 3")
    # b) Кількість правильних десяткових знаків:
    x, dx = 0.06366, 0.5e-3
    print(f"b) x*={x}; Δ={dx}; гарантовано правильні десяткові знаки: 3")
    # c) Абсолютна похибка для трьох правильних значущих цифр.
    x, m = 1.729111, 3
    order = math.floor(math.log10(abs(x)))
    dx = 0.5 * 10 ** (order - m + 1)
    print(f"c) x*={x}; m={m}; гранична Δ={dx}")
    # d) Абсолютна похибка за відносною похибкою 0,5%.
    x, delta_rel = 0.3766, 0.005
    dx = abs(x) * delta_rel
    print(f"d) x*={x}; δ={delta_rel}; Δ={dx}")
    # e) Відносна похибка за абсолютною похибкою.
    x, dx = 32.61416, 0.11e-2
    print(f"e) x*={x}; Δ={dx}; δ={rel_error(dx, x):.10g}")
    # f) z=e^y/x; оцінка через повний диференціал.
    x, y, dx, dy = 3.0, 2.0, 0.5e-3, 0.5e-2
    z = math.exp(y) / x
    dz = abs(-math.exp(y) / x**2) * dx + abs(math.exp(y) / x) * dy
    print(f"f) z=e^y/x={z:.10f}; Δz≈{dz:.10f}; δz≈{dz/abs(z):.10f}")

def task3():
    print("\n3. Площа поверхні куба")
    a, da = 20.0, 0.01
    area = 6 * a**2
    darea = abs(12 * a) * da
    print(f"S=6a²={area:.6f} см²; ΔS≈12aΔa={darea:.6f} см²; δS≈{darea/area:.8f} ({100*darea/area:.4f}%)")

def task4():
    print("\n4. Похибка f=x/y")
    x, y = 215.21, 2.5943
    dx, dy = 0.5e-3, 0.5e-2
    value = x / y
    dvalue = abs(1/y)*dx + abs(-x/y**2)*dy
    print(f"f={value:.10f}; Δf≈{dvalue:.10f}; δf≈{dvalue/abs(value):.10f}")

def task5():
    print("\n5. Сума ряду з точністю ε=0,0001")
    # Варіант 8: sum_{n=1}^∞ (2n-3)/(9n²-1)².
    # Для n>=2: 0 < a_n <= 1/(32 n³), тому залишок після N
    # не перевищує інтегральної оцінки 1/(64 N²).
    total = 0.0
    N = 13
    for n in range(1, N + 1):
        total += (2*n - 3) / (9*n*n - 1)**2
    bound = 1 / (64 * N*N)
    print(f"S_{{{N}}}={total:.10f}; оцінка залишку <= {bound:.10f} < {EPS}")

if __name__ == "__main__":
    task1()
    task2()
    task3()
    task4()
    task5()
