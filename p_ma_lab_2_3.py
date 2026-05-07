"""
Практикум 2.3. Числовые ряды
Вариант 18
"""

import numpy as np
import matplotlib.pyplot as plt
import math
from sympy import Symbol, summation, limit, oo, sqrt, Rational, sin, cos, pi, exp, factorial, log, tan, integrate, pprint, diff, simplify, Matrix, Function, solve, symbols, I

# Настройка русских шрифтов
plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['axes.unicode_minus'] = False

print("="*60)
print("Практикум 2.3 - Числовые ряды")
print("Вариант 18")
print("="*60)

# Упражнение 1
print("\n--- Упражнение 1 ---")

def plot_partial_sums(an_formula, n_max, title, exercise_num=1):
    """Строит график последовательности частичных сумм ряда"""
    n = Symbol('n')
    partial_sums = []
    n_values = list(range(1, n_max+1))
    
    for k in n_values:
        S = summation(an_formula, (n, 1, k))
        partial_sums.append(float(S))
    
    plt.figure(figsize=(10, 5))
    plt.plot(n_values, partial_sums, 'bo-', markersize=4)
    plt.grid(True, alpha=0.3)
    plt.xlabel('n')
    plt.ylabel('S_n')
    plt.title(f'Упражнение {exercise_num}: {title}')
    plt.text(0.02, 0.95, f'Частичные суммы ряда', transform=plt.gca().transAxes, 
             fontsize=10, verticalalignment='top', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
    plt.show()
    return partial_sums

print("Функция plot_partial_sums создана")

# Упражнение 2
print("\n--- Упражнение 2 ---")

n_sym = Symbol('n')
q_values = [0.5, 1, 2]

fig, axes = plt.subplots(1, 3, figsize=(15, 5))

for idx, q in enumerate(q_values):
    an_geom = q**n_sym
    partial_sums = []
    n_vals = list(range(1, 21))
    
    for k in n_vals:
        S = summation(an_geom, (n_sym, 1, k))
        partial_sums.append(float(S))
    
    axes[idx].plot(n_vals, partial_sums, 'bo-', markersize=4)
    axes[idx].grid(True, alpha=0.3)
    axes[idx].set_xlabel('n')
    axes[idx].set_ylabel('S_n')
    axes[idx].set_title(f'Упражнение 2: q = {q}')
    
    if q < 1:
        S_inf = summation(an_geom, (n_sym, 1, oo))
        axes[idx].axhline(y=float(S_inf), color='r', linestyle='--', 
                         label=f'Сумма = {float(S_inf):.2f}')
        axes[idx].legend()
        print(f"q = {q}: Ряд сходится, сумма = {S_inf}")
    elif q == 1:
        axes[idx].text(0.5, 0.5, 'Ряд расходится\n(q = 1)', 
                      transform=axes[idx].transAxes, ha='center', fontsize=12)
        print(f"q = {q}: Ряд расходится")
    else:
        axes[idx].text(0.5, 0.5, 'Ряд расходится\n(q > 1)', 
                      transform=axes[idx].transAxes, ha='center', fontsize=12)
        print(f"q = {q}: Ряд расходится")

plt.suptitle('Упражнение 2 - Геометрические ряды', fontsize=14)
plt.tight_layout()
plt.show()

# Упражнение 3
print("\n--- Упражнение 3 ---")

alpha_values = [0.5, 1, 2]

fig, axes = plt.subplots(1, 3, figsize=(15, 5))

for idx, alpha in enumerate(alpha_values):
    an_harm = 1/n_sym**alpha
    partial_sums = []
    n_vals = list(range(1, 101))
    
    for k in n_vals:
        S = summation(an_harm, (n_sym, 1, k))
        partial_sums.append(float(S))
    
    axes[idx].plot(n_vals, partial_sums, 'ro-', markersize=2)
    axes[idx].grid(True, alpha=0.3)
    axes[idx].set_xlabel('n')
    axes[idx].set_ylabel('S_n')
    axes[idx].set_title(f'Упражнение 3: α = {alpha}')
    
    if alpha > 1:
        axes[idx].text(0.5, 0.5, f'Ряд сходится\n(α = {alpha} > 1)', 
                      transform=axes[idx].transAxes, ha='center', fontsize=10)
        print(f"α = {alpha}: Ряд сходится")
    else:
        axes[idx].text(0.5, 0.5, f'Ряд расходится\n(α = {alpha} ≤ 1)', 
                      transform=axes[idx].transAxes, ha='center', fontsize=10)
        print(f"α = {alpha}: Ряд расходится")

plt.suptitle('Упражнение 3 - Обобщённые гармонические ряды', fontsize=14)
plt.tight_layout()
plt.show()

# Упражнение 4
print("\n--- Упражнение 4 ---")
print("Необходимый признак сходимости")

print("\nТаблица 1. Анализ сходимости рядов")
print("-"*70)
print("Ряд                          | lim a_n | Сходится?")
print("-"*70)

series_data = [
    ("∑ 1/n", 1/n_sym, "Нет (расходится)"),
    ("∑ 1/n²", 1/n_sym**2, "Да (сходится)"),
    ("∑ 1.1^n", 1.1**n_sym, "Нет (расходится)"),
    ("∑ 1/√n", 1/sqrt(n_sym), "Нет (расходится)")
]

for name, an, converges in series_data:
    lim_val = limit(an, n_sym, oo)
    print(f"{name:<25} | {str(lim_val):<10} | {converges}")

print("-"*70)
print("Вывод: Стремление n-го члена к 0 - необходимое, но не достаточное условие")

# Построение графиков для упражнения 4
fig, axes = plt.subplots(2, 2, figsize=(12, 10))

for idx, (name, an, converges) in enumerate(series_data):
    row, col = idx // 2, idx % 2
    a_vals = []
    n_vals = list(range(1, 50))
    
    for k in n_vals:
        a_val = float(an.subs(n_sym, k))
        a_vals.append(a_val)
    
    axes[row, col].plot(n_vals, a_vals, 'g-', linewidth=2)
    axes[row, col].axhline(y=0, color='k', linestyle='--', alpha=0.5)
    axes[row, col].grid(True, alpha=0.3)
    axes[row, col].set_xlabel('n')
    axes[row, col].set_ylabel('a_n')
    axes[row, col].set_title(f'Упражнение 4: {name}')
    axes[row, col].text(0.5, 0.9, f'lim a_n = 0\n{converges}', 
                       transform=axes[row, col].transAxes, ha='center', fontsize=9,
                       bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

plt.suptitle('Упражнение 4 - Необходимый признак сходимости', fontsize=14)
plt.tight_layout()
plt.show()

# Упражнение 5
print("\n--- Упражнение 5 ---")
print("Свойства сходимости рядов")

print("а) Сумма двух расходящихся рядов:")
print("   Ряды ∑1/n и ∑(-1/n) расходятся, но их сумма ∑0 сходится")
print("   Пример: расходящийся + расходящийся = сходящийся")

# Построение графиков для упражнения 5а
fig, axes = plt.subplots(1, 3, figsize=(15, 4))

n_vals = list(range(1, 50))
S1_vals, S2_vals, S_sum_vals = [], [], []

for k in n_vals:
    S1 = summation(1/n_sym, (n_sym, 1, k))
    S2 = summation(-1/n_sym, (n_sym, 1, k))
    S1_vals.append(float(S1))
    S2_vals.append(float(S2))
    S_sum_vals.append(float(S1 + S2))

axes[0].plot(n_vals, S1_vals, 'r-', linewidth=2)
axes[0].set_title('Упражнение 5а: ∑ 1/n (расходится)')
axes[0].grid(True, alpha=0.3)
axes[0].set_xlabel('n')
axes[0].set_ylabel('S_n')

axes[1].plot(n_vals, S2_vals, 'b-', linewidth=2)
axes[1].set_title('Упражнение 5а: ∑ (-1/n) (расходится)')
axes[1].grid(True, alpha=0.3)
axes[1].set_xlabel('n')

axes[2].plot(n_vals, S_sum_vals, 'g-', linewidth=2)
axes[2].set_title('Упражнение 5а: ∑ 0 (сходится)')
axes[2].grid(True, alpha=0.3)
axes[2].set_xlabel('n')

plt.suptitle('Упражнение 5а: Сумма двух расходящихся рядов', fontsize=14)
plt.tight_layout()
plt.show()

print("\nб) Сходимый + расходящийся = расходящийся")
print("   Пример: ∑1/n² (сходится) + ∑1/n (расходится) → расходится")

fig, axes = plt.subplots(1, 3, figsize=(15, 4))

S_conv_vals, S_div_vals, S_sum2_vals = [], [], []

for k in n_vals:
    S_conv = summation(1/n_sym**2, (n_sym, 1, k))
    S_div = summation(1/n_sym, (n_sym, 1, k))
    S_conv_vals.append(float(S_conv))
    S_div_vals.append(float(S_div))
    S_sum2_vals.append(float(S_conv + S_div))

axes[0].plot(n_vals, S_conv_vals, 'g-', linewidth=2)
axes[0].axhline(y=np.pi**2/6, color='k', linestyle='--', alpha=0.5, label='π²/6')
axes[0].set_title('Упражнение 5б: ∑ 1/n² (сходится)')
axes[0].grid(True, alpha=0.3)
axes[0].set_xlabel('n')
axes[0].legend()

axes[1].plot(n_vals, S_div_vals, 'r-', linewidth=2)
axes[1].set_title('Упражнение 5б: ∑ 1/n (расходится)')
axes[1].grid(True, alpha=0.3)
axes[1].set_xlabel('n')

axes[2].plot(n_vals, S_sum2_vals, 'm-', linewidth=2)
axes[2].set_title('Упражнение 5б: ∑ (1/n² + 1/n) (расходится)')
axes[2].grid(True, alpha=0.3)
axes[2].set_xlabel('n')

plt.suptitle('Упражнение 5б: Сходимый + расходящийся = расходящийся', fontsize=14)
plt.tight_layout()
plt.show()

# Упражнение 6
print("\n--- Упражнение 6 ---")
print("Признак сравнения")

# Построение графиков для признака сравнения
n_vals6 = list(range(1, 50))
a1_vals = [float((1/n_sym).subs(n_sym, k)) for k in n_vals6]
a2_vals = [float((1/(n_sym+1)).subs(n_sym, k)) for k in n_vals6]
b1_vals = [float((2/n_sym).subs(n_sym, k)) for k in n_vals6]

fig, axes = plt.subplots(2, 2, figsize=(12, 10))

axes[0,0].plot(n_vals6, a1_vals, 'b-', linewidth=2, label='a_n = 1/n')
axes[0,0].plot(n_vals6, a2_vals, 'r--', linewidth=2, label='a_n = 1/(n+1)')
axes[0,0].set_title('Упражнение 6: Сравнение рядов (1)')
axes[0,0].grid(True, alpha=0.3)
axes[0,0].set_xlabel('n')
axes[0,0].set_ylabel('a_n')
axes[0,0].legend()

axes[0,1].plot(n_vals6, b1_vals, 'g-', linewidth=2, label='b_n = 2/n')
axes[0,1].set_title('Упражнение 6: Ряд для сравнения')
axes[0,1].grid(True, alpha=0.3)
axes[0,1].set_xlabel('n')
axes[0,1].legend()

# Частичные суммы для сравнения
S1_vals6 = [float(summation(1/n_sym, (n_sym, 1, k))) for k in n_vals6]
S2_vals6 = [float(summation(2/n_sym, (n_sym, 1, k))) for k in n_vals6]

axes[1,0].plot(n_vals6, S1_vals6, 'b-', linewidth=2, label='∑ 1/n')
axes[1,0].set_title('Упражнение 6: Частичные суммы сравниваемого ряда')
axes[1,0].grid(True, alpha=0.3)
axes[1,0].set_xlabel('n')
axes[1,0].legend()

axes[1,1].plot(n_vals6, S2_vals6, 'r-', linewidth=2, label='∑ 2/n')
axes[1,1].plot(n_vals6, [2*np.log(k) for k in n_vals6], 'g--', linewidth=1, label='~ 2 ln n')
axes[1,1].set_title('Упражнение 6: Частичные суммы исследуемого ряда')
axes[1,1].grid(True, alpha=0.3)
axes[1,1].set_xlabel('n')
axes[1,1].legend()

plt.suptitle('Упражнение 6 - Признак сравнения', fontsize=14)
plt.tight_layout()
plt.show()

# Упражнение 7
print("\n--- Упражнение 7 ---")

def sum_series_with_tolerance(an_func, epsilon, max_iter=1000):
    """Вычисляет сумму ряда с заданной точностью"""
    S = 0
    n = 1
    while True:
        a_n = an_func(n)
        S += a_n
        if abs(a_n) < epsilon or n > max_iter:
            break
        n += 1
    return S, n

def an_example(n):
    return 1/(2**n)

S, n_iter = sum_series_with_tolerance(an_example, 1e-6)
print(f"Сумма ряда ∑1/2^n с точностью 1e-6: S = {S:.8f}, членов: {n_iter}")
S_exact = summation(1/2**n_sym, (n_sym, 1, oo))
print(f"Точное значение: {S_exact}")

# Упражнение 10 (Вариант 18)
print("\n" + "="*60)
print("--- Упражнение 10 (Вариант 18) ---")
print("Ряд: 2 - 3/2 + 4/6 - 5/24 + 6/120 - 7/720 + ...")
print("Общий член: a_n = (-1)^(n-1) * (n+1) / n!")
print("Сумма ряда = 1")

def an_alternating(n):
    """(-1)^(n-1) * (n+1) / n!"""
    return (-1)**(n-1) * (n+1) / math.factorial(n)

# Проверка первых членов
print("\nПервые члены ряда:")
for k in range(1, 8):
    print(f"a{k} = {an_alternating(k):.6f}")

# Частичные суммы для визуализации
n_vals_alt = list(range(1, 11))
S_alt_vals = []
S_approx = 0

for k in n_vals_alt:
    S_approx += an_alternating(k)
    S_alt_vals.append(S_approx)

plt.figure(figsize=(12, 6))
plt.plot(n_vals_alt, S_alt_vals, 'mo-', markersize=8, linewidth=2, label='Частичные суммы S_n')
plt.axhline(y=1, color='k', linestyle='--', linewidth=2, label='Точная сумма = 1')
plt.grid(True, alpha=0.3)
plt.xlabel('n')
plt.ylabel('S_n')
plt.title('Упражнение 10 (вар.18): Знакочередующийся ряд и его частичные суммы')
plt.text(0.02, 0.95, f'Ряд: ∑ (-1)^(n-1)·(n+1)/n!\nСумма = 1', 
         transform=plt.gca().transAxes, fontsize=10, verticalalignment='top',
         bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
plt.legend()
plt.show()

# Вычисление суммы с заданной точностью
def sum_alternating_with_tolerance(an_func, epsilon, max_iter=50):
    """Вычисляет сумму знакочередующегося ряда с заданной точностью"""
    S = 0
    n = 1
    while True:
        a_n = an_func(n)
        S += a_n
        if abs(a_n) < epsilon or n > max_iter:
            break
        n += 1
    return S, n

S_alt, n_alt = sum_alternating_with_tolerance(an_alternating, 0.001, 20)
print(f"\nСумма знакочередующегося ряда с точностью 0.001: S = {S_alt:.8f}, членов: {n_alt}")
print(f"Точное значение: 1")
print(f"Погрешность: {abs(S_alt - 1):.8f}")

# Таблица сходимости
print("\n--- Таблица сходимости ---")
print(f"{'n':<6} {'Частичная сумма S_n':<20} {'Погрешность':<15}")
print("-"*45)
for n_check in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]:
    S_check = 0
    for k in range(1, n_check + 1):
        S_check += an_alternating(k)
    error = abs(S_check - 1)
    print(f"{n_check:<6} {S_check:<20.8f} {error:<15.8f}")

# График погрешности
plt.figure(figsize=(10, 6))
n_range_err = list(range(1, 11))
errors = []
for n_check in n_range_err:
    S_check = 0
    for k in range(1, n_check + 1):
        S_check += an_alternating(k)
    errors.append(abs(S_check - 1))

plt.semilogy(n_range_err, errors, 'rs-', linewidth=2, markersize=8)
plt.grid(True, alpha=0.3)
plt.xlabel('n')
plt.ylabel('Погрешность |S_n - 1| (лог. шкала)')
plt.title('Упражнение 10 (вар.18): Сходимость знакочередующегося ряда')
plt.show()