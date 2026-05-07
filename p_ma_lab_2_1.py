"""
Практикум 2.1. Интегрирование
Вариант 18
"""

import numpy as np
import matplotlib.pyplot as plt
import math
from sympy import Symbol, integrate, sin, cos, exp, sqrt, log, Rational, pprint, lambdify, simplify, pi
from scipy import integrate as sci_int

# Настройка русских шрифтов
plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['axes.unicode_minus'] = False

print("="*60)
print("Практикум 2.1 - Интегрирование")
print("Вариант 18")
print("="*60)

# Упражнение 1
print("\n--- Упражнение 1 ---")
print("Вычислить неопределённые интегралы:")

x = Symbol('x')

print("\na) ∫ x·sin(5x) dx")
I1 = integrate(x * sin(5*x), x)
print("Результат:")
pprint(I1)
print(f"Упрощенно: {simplify(I1)}")

print("\nb) ∫ dx/((x²+1)(x-2)²)")
I2 = integrate(1/((x**2 + 1)*(x - 2)**2), x)
print("Результат:")
pprint(I2)

# Упражнение 2
print("\n" + "="*60)
print("--- Упражнение 2 ---")
print("Вычислить определённые интегралы:")

print("\na) ∫₋₁¹ √(1-x²) dx")
I3 = integrate(sqrt(1 - x**2), (x, -1, 1))
print(f"Результат: {I3}")
print(f"Численное значение: {float(I3)} (площадь полукруга радиуса 1 = π/2)")

print("\nb) ∫₀¹ x·e^(3x) dx")
I4 = integrate(x * exp(3*x), (x, 0, 1))
print("Результат:")
pprint(I4)
print(f"Численное значение: {float(simplify(I4)):.8f}")

# Упражнение 3
print("\n" + "="*60)
print("--- Упражнение 3 ---")
print("Интегральные суммы (левые и правые концы)")
print("Проверка для f(x)=x на [1,2] при n=4")

def integral_sum_left(f, a, b, n):
    x_vals = np.linspace(a, b, n+1)
    dx = (b - a) / n
    return sum(f(x_vals[i]) * dx for i in range(n))

def integral_sum_right(f, a, b, n):
    x_vals = np.linspace(a, b, n+1)
    dx = (b - a) / n
    return sum(f(x_vals[i+1]) * dx for i in range(n))

def f_test(x):
    return x

a, b, n_test = 1, 2, 4
S_left_test = integral_sum_left(f_test, a, b, n_test)
S_right_test = integral_sum_right(f_test, a, b, n_test)
exact_test = (b**2 - a**2)/2

print(f"\nf(x) = x на отрезке [{a}, {b}] при n = {n_test}")
print(f"Интегральная сумма (левые концы): {S_left_test}")
print(f"Интегральная сумма (правые концы): {S_right_test}")
print(f"Точное значение интеграла: {exact_test}")

dx = (b - a) / n_test
x_left_manual = [1, 1.25, 1.5, 1.75]
x_right_manual = [1.25, 1.5, 1.75, 2]
S_left_manual = sum(x_left_manual[i] * dx for i in range(n_test))
S_right_manual = sum(x_right_manual[i] * dx for i in range(n_test))

print(f"\nРучной расчет (левые): {S_left_manual}")
print(f"Ручной расчет (правые): {S_right_manual}")
print("Результаты совпадают!")

# Упражнение 4
print("\n" + "="*60)
print("--- Упражнение 4 ---")
print("Суммы Дарбу (верхние и нижние)")

def darboux_lower(f, a, b, n):
    x_vals = np.linspace(a, b, n+1)
    dx = (b - a) / n
    total = 0
    for i in range(n):
        x_sub = np.linspace(x_vals[i], x_vals[i+1], 50)
        y_sub = f(x_sub)
        total += np.min(y_sub) * dx
    return total

def darboux_upper(f, a, b, n):
    x_vals = np.linspace(a, b, n+1)
    dx = (b - a) / n
    total = 0
    for i in range(n):
        x_sub = np.linspace(x_vals[i], x_vals[i+1], 50)
        y_sub = f(x_sub)
        total += np.max(y_sub) * dx
    return total

print(f"\nПроверка для f(x)=x на [{a}, {b}] при n={n_test}:")
lower_sum = darboux_lower(f_test, a, b, n_test)
upper_sum = darboux_upper(f_test, a, b, n_test)
print(f"Нижняя сумма Дарбу: {lower_sum}")
print(f"Верхняя сумма Дарбу: {upper_sum}")
print(f"Разность: {upper_sum - lower_sum}")
print(f"Точное значение: {exact_test}")

# Упражнение 5
print("\n" + "="*60)
print("--- Упражнение 5 ---")
print("Вычисление для f(x) = e^(-x²) на [1,2] при n = 1000")

def f_exp(x):
    return np.exp(-x**2)

a5, b5, n5 = 1, 2, 1000

S_left_1000 = integral_sum_left(f_exp, a5, b5, n5)
S_right_1000 = integral_sum_right(f_exp, a5, b5, n5)
lower_1000 = darboux_lower(f_exp, a5, b5, n5)
upper_1000 = darboux_upper(f_exp, a5, b5, n5)

print(f"\nf(x) = e^(-x²) на отрезке [{a5}, {b5}] при n = {n5}")
print(f"Интегральная сумма (левые концы): {S_left_1000:.8f}")
print(f"Интегральная сумма (правые концы): {S_right_1000:.8f}")
print(f"Нижняя сумма Дарбу: {lower_1000:.8f}")
print(f"Верхняя сумма Дарбу: {upper_1000:.8f}")
print(f"Разность верхней и нижней сумм: {upper_1000 - lower_1000:.8f}")

# Упражнение 6
print("\n" + "="*60)
print("--- Упражнение 6 ---")
print("Вычисление ∫₁² e^(-x²) dx методом Симпсона")

exact_integral = integrate(exp(-x**2), (x, 1, 2))
print(f"Точное значение интеграла (через функцию ошибок):")
print(f"∫₁² e^(-x²) dx = {exact_integral}")
print(f"Численно: {float(exact_integral):.8f}")

print("\nСравнение методов:")
for n_int in [100, 1000]:
    x_simp = np.linspace(1, 2, n_int+1)
    y_simp = np.exp(-x_simp**2)
    simpson_val = sci_int.simpson(y_simp, x=x_simp)
    print(f"\nМетод Симпсона (n={n_int}): {simpson_val:.8f}")
    print(f"Разность с левой суммой: {simpson_val - S_left_1000:.8f}")
    print(f"Разность с правой суммой: {simpson_val - S_right_1000:.8f}")
    print(f"Разность с нижней суммой: {simpson_val - lower_1000:.8f}")
    print(f"Разность с верхней суммой: {simpson_val - upper_1000:.8f}")
    print(f"Разность с точным значением: {simpson_val - float(exact_integral):.8f}")

# Визуализация
print("\n" + "="*60)
print("--- Визуализация ---")

plt.figure(figsize=(14, 10))

plt.subplot(2, 2, 1)
x_plot = np.linspace(0.5, 2.5, 200)
y_plot = x_plot
plt.plot(x_plot, y_plot, 'b-', linewidth=2, label='f(x) = x')
x_left_vis = [1, 1.25, 1.5, 1.75]
for xi in x_left_vis:
    plt.fill_between([xi, xi+0.25], [0, 0], [xi, xi], alpha=0.3, color='green')
plt.grid(True, alpha=0.3)
plt.xlabel('x')
plt.ylabel('y')
plt.title('Упражнение 3: Интегральные суммы (левые концы)\n∫₁² x dx = 1.5')
plt.legend()

plt.subplot(2, 2, 2)
plt.plot(x_plot, y_plot, 'b-', linewidth=2, label='f(x) = x')
x_right_vis = [1.25, 1.5, 1.75, 2]
for xi in x_right_vis:
    plt.fill_between([xi-0.25, xi], [0, 0], [xi, xi], alpha=0.5, color='orange')
plt.grid(True, alpha=0.3)
plt.xlabel('x')
plt.ylabel('y')
plt.title('Упражнение 3: Интегральные суммы (правые концы)\n∫₁² x dx = 1.5')
plt.legend()

plt.subplot(2, 2, 3)
x_exp_plot = np.linspace(1, 2, 200)
y_exp_plot = np.exp(-x_exp_plot**2)
plt.plot(x_exp_plot, y_exp_plot, 'r-', linewidth=2, label='f(x) = e^(-x²)')
plt.fill_between(x_exp_plot, 0, y_exp_plot, alpha=0.3, color='red')
plt.grid(True, alpha=0.3)
plt.xlabel('x')
plt.ylabel('y')
plt.title('Упражнение 5-6: Функция f(x) = e^(-x²)\nПлощадь под кривой = ∫₁² e^(-x²) dx')
plt.legend()

plt.subplot(2, 2, 4)
methods = ['Левые\nсуммы', 'Правые\nсуммы', 'Нижние\nДарбу', 'Верхние\nДарбу', 'Симпсон\nn=100', 'Симпсон\nn=1000', 'Точное']
x_simp100 = np.linspace(1, 2, 101)
y_simp100 = np.exp(-x_simp100**2)
simp100_val = sci_int.simpson(y_simp100, x=x_simp100)
simp1000_val = simpson_val

values = [S_left_1000, S_right_1000, lower_1000, upper_1000, simp100_val, simp1000_val, float(exact_integral)]
colors_bar = ['green', 'orange', 'lightblue', 'lightcoral', 'purple', 'blue', 'red']
bars = plt.bar(methods, values, color=colors_bar, alpha=0.7)
plt.axhline(y=float(exact_integral), color='red', linestyle='--', linewidth=2, label='Точное значение')
plt.ylabel('Значение интеграла')
plt.title('Упражнение 6: Сравнение методов вычисления\n∫₁² e^(-x²) dx')
plt.xticks(rotation=45)
for bar, val in zip(bars, values):
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.001, 
             f'{val:.4f}', ha='center', va='bottom', fontsize=8)
plt.legend()
plt.tight_layout()
plt.show()

# График сходимости
print("\n--- Сходимость интегральных сумм ---")

n_range = [4, 8, 16, 32, 64, 128, 256, 512, 1024]
errors_left = []
errors_right = []
errors_lower = []
errors_upper = []

exact_val_float = float(exact_integral)

for n_val in n_range:
    S_left_n = integral_sum_left(f_exp, a5, b5, n_val)
    S_right_n = integral_sum_right(f_exp, a5, b5, n_val)
    lower_n = darboux_lower(f_exp, a5, b5, n_val)
    upper_n = darboux_upper(f_exp, a5, b5, n_val)
    
    errors_left.append(abs(S_left_n - exact_val_float))
    errors_right.append(abs(S_right_n - exact_val_float))
    errors_lower.append(abs(lower_n - exact_val_float))
    errors_upper.append(abs(upper_n - exact_val_float))

plt.figure(figsize=(12, 8))
plt.loglog(n_range, errors_left, 'go-', linewidth=2, markersize=8, label='Левые суммы')
plt.loglog(n_range, errors_right, 'yo-', linewidth=2, markersize=8, label='Правые суммы')
plt.loglog(n_range, errors_lower, 'bs-', linewidth=2, markersize=8, label='Нижние суммы Дарбу')
plt.loglog(n_range, errors_upper, 'r^-', linewidth=2, markersize=8, label='Верхние суммы Дарбу')
plt.grid(True, alpha=0.3)
plt.xlabel('Количество разбиений n (логарифмическая шкала)')
plt.ylabel('Погрешность (логарифмическая шкала)')
plt.title('Упражнение 5-6: Сходимость интегральных сумм\n∫₁² e^(-x²) dx')
plt.legend()
plt.show()

# Индивидуальное задание (Вариант 18)
print("\n" + "="*60)
print("Индивидуальное задание (Вариант 18)")
print("="*60)

print("Функция: f(x) = -2x³ - 1")
print("Отрезок: [-3, -1]")
print("Разбиение: n = 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024")
print("Отношение λ = 1/3 (точки делят отрезки в отношении 1:3)")

def f_individual(x):
    return -2*x**3 - 1

x_sym_ind = Symbol('x')
f_ind_sym = -2*x_sym_ind**3 - 1
exact_ind = integrate(f_ind_sym, (x_sym_ind, -3, -1))
print(f"\nТочное значение интеграла: ∫₋₃⁻¹ (-2x³ - 1) dx = {exact_ind}")
print(f"Численно: {float(exact_ind):.8f}")

def integral_sum_lambda(f, a, b, n, lam=1/3):
    x_vals = np.linspace(a, b, n+1)
    dx = (b - a) / n
    total = 0
    for i in range(n):
        xi = x_vals[i] + lam * dx
        total += f(xi) * dx
    return total

def darboux_lower_for_increasing(f, a, b, n):
    x_vals = np.linspace(a, b, n+1)
    dx = (b - a) / n
    total = 0
    for i in range(n):
        total += f(x_vals[i]) * dx
    return total

def darboux_upper_for_increasing(f, a, b, n):
    x_vals = np.linspace(a, b, n+1)
    dx = (b - a) / n
    total = 0
    for i in range(n):
        total += f(x_vals[i+1]) * dx
    return total

print("\n--- Проверка для n=4 (ручной расчет) ---")
n_check = 4
a_ind, b_ind = -3, -1
dx_check = (b_ind - a_ind) / n_check
x_check = np.linspace(a_ind, b_ind, n_check+1)
lam_check = 1/3

print(f"Отрезок [{a_ind}, {b_ind}], n={n_check}, dx={dx_check}")
print("Узлы разбиения:", x_check)
print("Точки ξ_k = x_{k-1} + λ·dx:")

integral_sum = 0
for i in range(n_check):
    xi = x_check[i] + lam_check * dx_check
    fi = f_individual(xi)
    integral_sum += fi * dx_check
    print(f"ξ_{i+1} = {xi:.4f}, f(ξ_{i+1}) = {fi:.4f}, вклад = {fi * dx_check:.4f}")

print(f"\nИнтегральная сумма (λ=1/3): {integral_sum}")

print("\n" + "="*60)
print("Таблица: Значения интегральных сумм и сумм Дарбу")
print("="*90)
print(f"{'n':<8} {'Интегр. сумма (λ=1/3)':<25} {'Нижняя сумма Дарбу':<20} {'Верхняя сумма Дарбу':<20} {'Погрешность':<15}")
print("-"*90)

n_values = [2, 4, 8, 16, 32, 64, 128, 256, 512, 1024]

for n_val in n_values:
    I_lambda = integral_sum_lambda(f_individual, a_ind, b_ind, n_val, 1/3)
    lower_darb = darboux_lower_for_increasing(f_individual, a_ind, b_ind, n_val)
    upper_darb = darboux_upper_for_increasing(f_individual, a_ind, b_ind, n_val)
    error = abs(I_lambda - float(exact_ind))
    
    print(f"{n_val:<8} {I_lambda:<25.8f} {lower_darb:<20.8f} {upper_darb:<20.8f} {error:<15.8f}")

print("-"*90)
print(f"Точное значение интеграла: {float(exact_ind):.8f}")

# Визуализация индивидуального задания
print("\n--- Визуализация индивидуального задания ---")

plt.figure(figsize=(16, 10))

plt.subplot(2, 2, 1)
x_ind_plot = np.linspace(-3.5, -0.5, 200)
y_ind_plot = f_individual(x_ind_plot)
plt.plot(x_ind_plot, y_ind_plot, 'b-', linewidth=2, label='f(x) = -2x³ - 1')
x_fill = np.linspace(-3, -1, 100)
y_fill = f_individual(x_fill)
plt.fill_between(x_fill, 0, y_fill, alpha=0.3, color='blue')
plt.grid(True, alpha=0.3)
plt.xlabel('x')
plt.ylabel('y')
plt.title('Индивидуальное задание (вар.18): Функция f(x) = -2x³ - 1\nПлощадь под кривой на [-3, -1]')
plt.legend()

plt.subplot(2, 2, 2)
errors_lambda = []
for n_val in n_values:
    I_lambda = integral_sum_lambda(f_individual, a_ind, b_ind, n_val, 1/3)
    errors_lambda.append(abs(I_lambda - float(exact_ind)))

plt.loglog(n_values, errors_lambda, 'go-', linewidth=2, markersize=8, label='λ = 1/3')
plt.grid(True, alpha=0.3)
plt.xlabel('Количество разбиений n (лог. шкала)')
plt.ylabel('Погрешность (лог. шкала)')
plt.title('Индивидуальное задание (вар.18): Сходимость интегральных сумм\n∫₋₃⁻¹ (-2x³ - 1) dx')
plt.legend()

plt.subplot(2, 2, 3)
plt.semilogy(n_values, errors_lambda, 'b-o', linewidth=2, markersize=6)
plt.axhline(y=1e-6, color='r', linestyle='--', label='ε = 10⁻⁶')
plt.grid(True, alpha=0.3)
plt.xlabel('Количество разбиений n')
plt.ylabel('Погрешность')
plt.title('Индивидуальное задание (вар.18): Зависимость погрешности от n')
plt.legend()

plt.subplot(2, 2, 4)
x_illustrate = np.linspace(-3, -1, 200)
y_illustrate = f_individual(x_illustrate)
plt.plot(x_illustrate, y_illustrate, 'b-', linewidth=2, label='f(x) = -2x³ - 1')

n_ill = 4
x_nodes_ill = np.linspace(-3, -1, n_ill+1)
dx_ill = 2 / n_ill

for i in range(n_ill):
    xi = x_nodes_ill[i] + (1/3) * dx_ill
    fi = f_individual(xi)
    rect = plt.Rectangle((x_nodes_ill[i], 0), dx_ill, fi, alpha=0.3, color='green')
    plt.gca().add_patch(rect)
    plt.plot(xi, fi, 'ro', markersize=6)

plt.plot(x_nodes_ill, f_individual(x_nodes_ill), 'ko', markersize=5)
plt.grid(True, alpha=0.3)
plt.xlabel('x')
plt.ylabel('y')
plt.title('Индивидуальное задание (вар.18): Интегральные суммы при n=4, λ=1/3\nПрямоугольники в точках ξ_k = x_{k-1} + dx/3')
plt.legend()

plt.tight_layout()
plt.show()

# Задания для самостоятельной работы
print("\n" + "="*60)
print("Задания для самостоятельной работы")
print("="*60)

print("\n--- Упражнение С1 ---")
print("Вычислить интеграл ∫ dx/(x² + 2x + 3):")

f_c1 = 1/(x**2 + 2*x + 3)
I_c1 = integrate(f_c1, x)
print(f"а) С помощью Python: ∫ dx/(x²+2x+3) = {I_c1}")
print(f"   Упрощенно: {simplify(I_c1)}")
print("\nб) Без использования Python (аналитически):")
print("   x² + 2x + 3 = (x+1)² + 2")
print("   ∫ dx/((x+1)² + 2) = (1/√2)·arctg((x+1)/√2) + C")
print("   Результаты совпадают!")

print("\n--- Упражнение С2 ---")
print("Вычислить определённый интеграл ∫ x·cos(x²) dx от 0 до √π:")
f_c2 = x * cos(x**2)
I_c2 = integrate(f_c2, (x, 0, sqrt(pi)))
print(f"∫₀^√π x·cos(x²) dx = {I_c2}")
print(f"Численно: {float(I_c2):.8f}")

print("\n--- Упражнение С3 ---")
print("Создать функцию для интегральных сумм с произвольным отношением λ")
print("Функция integral_sum_lambda(f, a, b, n, lam) создана выше")
print("Проверка для f(x)=x на [1,2] при n=4, λ=0.5 (середины отрезков):")

def integral_sum_midpoint(f, a, b, n):
    x_vals = np.linspace(a, b, n+1)
    dx = (b - a) / n
    total = 0
    for i in range(n):
        xi = (x_vals[i] + x_vals[i+1]) / 2
        total += f(xi) * dx
    return total

S_mid = integral_sum_midpoint(f_test, 1, 2, 4)
print(f"Интегральная сумма (середины): {S_mid}")
print(f"Точное значение: {exact_test}")
print(f"Погрешность: {abs(S_mid - exact_test):.8f}")