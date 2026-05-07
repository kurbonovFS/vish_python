"""
Практикум 2.2. Приложения определенного интеграла
Вариант 18
"""

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from matplotlib import cm
import math
from sympy import Symbol, integrate, cos, sin, sqrt, pi, exp, Rational, atan, log, E, pprint, simplify, diff, lambdify

# Настройка русских шрифтов
plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['axes.unicode_minus'] = False

print("="*60)
print("Практикум 2.2 - Приложения определенного интеграла")
print("Вариант 18")
print("="*60)

# Упражнение 1
print("\n--- Упражнение 1 ---")
print("y = x·cos x на [0, π/2]")

x_vals = np.linspace(0, np.pi/2, 100)
y_vals = x_vals * np.cos(x_vals)

plt.figure(figsize=(10, 6))
plt.plot(x_vals, y_vals, 'b-', linewidth=2, label='y = x·cos x')
plt.fill_between(x_vals, 0, y_vals, alpha=0.3, color='blue')
plt.axhline(y=0, color='black', linestyle='-')
plt.grid(True, alpha=0.3)
plt.xlabel('x')
plt.ylabel('y')
plt.title('Упражнение 1: График функции y = x·cos x и площадь под кривой')
plt.legend()
plt.show()

# Вычисление площади
x_sym = Symbol('x')
f1 = x_sym * cos(x_sym)
area1 = integrate(f1, (x_sym, 0, np.pi/2))
print(f"Площадь фигуры: ∫₀^(π/2) x·cos x dx = {area1}")
print(f"Численно: {float(area1):.8f}")

# Упражнение 2
print("\n--- Упражнение 2 ---")

def f2a(x):
    return x**2 + 2*x

def f2b(x):
    return 7 - 4*x - x**2

# Находим точки пересечения
from sympy import solve
x_sym2 = Symbol('x')
eq = x_sym2**2 + 2*x_sym2 - (7 - 4*x_sym2 - x_sym2**2)
solutions = solve(eq, x_sym2)
x1, x2 = float(solutions[0]), float(solutions[1])
print(f"Точки пересечения: x = {x1:.4f}, x = {x2:.4f}")

x_vals2 = np.linspace(x1-0.5, x2+0.5, 200)
y1_vals = f2a(x_vals2)
y2_vals = f2b(x_vals2)

plt.figure(figsize=(10, 6))
plt.plot(x_vals2, y1_vals, 'r-', linewidth=2, label='y = x²+2x')
plt.plot(x_vals2, y2_vals, 'b-', linewidth=2, label='y = 7-4x-x²')
plt.fill_between(x_vals2, y1_vals, y2_vals, where=(y2_vals > y1_vals), 
                 alpha=0.3, color='green', label='Площадь между кривыми')
plt.grid(True, alpha=0.3)
plt.xlabel('x')
plt.ylabel('y')
plt.title('Упражнение 2: Фигура между двумя параболами')
plt.legend()
plt.show()

# Площадь
area2 = integrate(f2b(x_sym2) - f2a(x_sym2), (x_sym2, x1, x2))
print(f"Площадь фигуры: {area2}")
print(f"Численно: {float(area2):.8f}")

# Упражнение 3
print("\n--- Упражнение 3 ---")

t = np.linspace(0, 2*np.pi, 200)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

# а) Окружность
x_circ = np.cos(t)
y_circ = np.sin(t)
ax1.plot(x_circ, y_circ, 'b-', linewidth=2)
ax1.fill(x_circ, y_circ, alpha=0.3, color='blue')
ax1.set_aspect('equal')
ax1.grid(True, alpha=0.3)
ax1.set_title('Упражнение 3а: Окружность x=cos t, y=sin t')
ax1.set_xlabel('x')
ax1.set_ylabel('y')

# Площадь окружности
area_circ_analytic = np.pi
print(f"Окружность: площадь = {area_circ_analytic:.8f}")

# б) Эллипс
x_ell = 2*np.cos(t)
y_ell = 3*np.sin(t)
ax2.plot(x_ell, y_ell, 'r-', linewidth=2)
ax2.fill(x_ell, y_ell, alpha=0.3, color='red')
ax2.set_aspect('equal')
ax2.grid(True, alpha=0.3)
ax2.set_title('Упражнение 3б: Эллипс x=2cos t, y=3sin t')
ax2.set_xlabel('x')
ax2.set_ylabel('y')
plt.tight_layout()
plt.show()

# Площадь эллипса
area_ell_analytic = 6 * np.pi
print(f"Эллипс: площадь = {area_ell_analytic:.8f}")

# Упражнение 4
print("\n--- Упражнение 4 ---")
print("Логарифмическая спираль r = e^φ, φ∈[0,2π]")

phi = np.linspace(0, 2*np.pi, 500)
r = np.exp(phi)
x_spiral = r * np.cos(phi)
y_spiral = r * np.sin(phi)

plt.figure(figsize=(10, 10))
plt.plot(x_spiral, y_spiral, 'g-', linewidth=2)
plt.fill(x_spiral, y_spiral, alpha=0.3, color='green')
plt.grid(True, alpha=0.3)
plt.axis('equal')
plt.title('Упражнение 4: Логарифмическая спираль r = e^φ, φ∈[0,2π]')
plt.xlabel('x')
plt.ylabel('y')
plt.show()

# Площадь в полярных координатах
phi_sym = Symbol('phi')
r_sym = exp(phi_sym)
area4 = Rational(1,2) * integrate(r_sym**2, (phi_sym, 0, 2*np.pi))
print(f"Площадь фигуры: S = 1/2 ∫₀^(2π) e^(2φ) dφ = {area4}")
print(f"Численно: {float(area4):.8f}")

# Упражнение 5
print("\n--- Упражнение 5 ---")

x_sym5 = Symbol('x')
y5 = x_sym5**2
y5_prime = diff(y5, x_sym5)
arc_length5 = integrate(sqrt(1 + y5_prime**2), (x_sym5, 1, 2))
print(f"Длина дуги параболы y=x² от x=1 до x=2:")
print(f"L = ∫₁² √(1+(2x)²) dx = {arc_length5}")
print(f"Численно: {float(arc_length5):.8f}")

# Упражнение 6
print("\n--- Упражнение 6 ---")

t_sym = Symbol('t')
x6 = 2*cos(t_sym)
y6 = 3*sin(t_sym)
dx_dt = diff(x6, t_sym)
dy_dt = diff(y6, t_sym)
arc_length6 = integrate(sqrt(dx_dt**2 + dy_dt**2), (t_sym, 0, 2*np.pi))
print(f"Длина эллипса x=2cos t, y=3sin t:")
print(f"L = ∫₀^(2π) √(4sin²t + 9cos²t) dt = {arc_length6}")
print(f"Численно: {float(arc_length6):.8f}")

# Упражнение 7
print("\n--- Упражнение 7 ---")

phi_sym7 = Symbol('phi')
r7 = 4*(1 + cos(phi_sym7))
dr_dphi = diff(r7, phi_sym7)
arc_length7 = integrate(sqrt(r7**2 + dr_dphi**2), (phi_sym7, 0, 2*np.pi))
print(f"Длина кардиоиды r = 4(1+cos φ):")
print(f"L = ∫₀^(2π) √(r² + (r\')²) dφ = {arc_length7}")
print(f"Численно: {float(arc_length7):.8f}")

# Построение кардиоиды
phi_card = np.linspace(0, 2*np.pi, 500)
r_card = 4*(1 + np.cos(phi_card))
x_card = r_card * np.cos(phi_card)
y_card = r_card * np.sin(phi_card)

plt.figure(figsize=(10, 8))
plt.plot(x_card, y_card, 'm-', linewidth=2)
plt.fill(x_card, y_card, alpha=0.3, color='magenta')
plt.grid(True, alpha=0.3)
plt.axis('equal')
plt.title('Упражнение 7: Кардиоида r = 4(1+cos φ)')
plt.xlabel('x')
plt.ylabel('y')
plt.show()

# Упражнение 8
print("\n--- Упражнение 8 ---")

x_sym8 = Symbol('x')
y8 = sin(x_sym8)

# Относительно оси Ox
Vx = pi * integrate(y8**2, (x_sym8, 0, np.pi))
print(f"Объем при вращении вокруг Ox: V = π∫₀^π sin²x dx = {Vx}")
print(f"Численно: {float(Vx):.8f}")

# Относительно оси Oy
Vy = 2*pi * integrate(x_sym8 * y8, (x_sym8, 0, np.pi))
print(f"Объем при вращении вокруг Oy: V = 2π∫₀^π x·sin x dx = {Vy}")
print(f"Численно: {float(Vy):.8f}")

# Визуализация вращения
fig = plt.figure(figsize=(15, 10))

# График функции sin x
plt.subplot(2, 2, 1)
x_sin = np.linspace(0, np.pi, 200)
y_sin = np.sin(x_sin)
plt.plot(x_sin, y_sin, 'b-', linewidth=2)
plt.fill_between(x_sin, 0, y_sin, alpha=0.3, color='blue')
plt.grid(True, alpha=0.3)
plt.xlabel('x')
plt.ylabel('y')
plt.title('Упражнение 8: Функция y = sin x на [0, π]')

# Тело вращения вокруг Ox (2D сечение)
plt.subplot(2, 2, 2)
x_rot = np.linspace(0, np.pi, 200)
y_rot_up = np.sin(x_rot)
y_rot_down = -np.sin(x_rot)
plt.fill_between(x_rot, y_rot_down, y_rot_up, alpha=0.3, color='red')
plt.plot(x_rot, y_rot_up, 'r-', linewidth=2)
plt.plot(x_rot, y_rot_down, 'r-', linewidth=2)
plt.grid(True, alpha=0.3)
plt.xlabel('x')
plt.ylabel('y')
plt.title('Упражнение 8: Тело вращения вокруг Ox (сечение)')
plt.axis('equal')

# Тело вращения вокруг Oy (2D сечение)
plt.subplot(2, 2, 3)
# Для вращения вокруг Oy, x становится радиусом
y_rot_oy = np.linspace(0, np.pi, 200)
# Обратная функция: x = arcsin(y) для y∈[0,1], но для y>1 нужно другое
# Упрощенно: показываем область
x_rot_oy_right = np.arcsin(np.clip(y_rot_oy, 0, 1))
x_rot_oy_right[y_rot_oy > 1] = np.pi/2
x_rot_oy_left = -x_rot_oy_right
plt.fill_betweenx(y_rot_oy, x_rot_oy_left, x_rot_oy_right, alpha=0.3, color='green')
plt.plot(x_rot_oy_right, y_rot_oy, 'g-', linewidth=2)
plt.plot(x_rot_oy_left, y_rot_oy, 'g-', linewidth=2)
plt.grid(True, alpha=0.3)
plt.xlabel('x')
plt.ylabel('y')
plt.title('Упражнение 8: Тело вращения вокруг Oy (сечение)')
plt.axis('equal')

# Сравнение объемов
plt.subplot(2, 2, 4)
volumes = [float(Vx), float(Vy)]
labels = ['Вращение вокруг Ox', 'Вращение вокруг Oy']
colors_bar = ['red', 'green']
bars = plt.bar(labels, volumes, color=colors_bar, alpha=0.7)
plt.ylabel('Объем')
plt.title('Упражнение 8: Сравнение объемов тел вращения')
for bar, val in zip(bars, volumes):
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.05, 
             f'{val:.4f}', ha='center', va='bottom', fontsize=10)
plt.grid(True, alpha=0.3, axis='y')

plt.tight_layout()
plt.show()

# Индивидуальное задание (Вариант 18) - Длина дуги
print("\n" + "="*60)
print("Индивидуальное задание 1 (Вариант 18)")
print("="*60)
print("Вычислить длину дуги кривой y = 1/cos(2x) между точками")
print("с абсциссами x1 = π/6 и x2 = π/3")

# Символьное вычисление
x_ind = Symbol('x')
y_ind = 1 / cos(2*x_ind)
y_ind_prime = diff(y_ind, x_ind)
print(f"Функция: y = {y_ind}")
print(f"Производная: y' = {y_ind_prime}")

# Длина дуги: L = ∫√(1 + (y')²) dx
arc_length_ind = integrate(sqrt(1 + y_ind_prime**2), (x_ind, np.pi/6, np.pi/3))
print(f"Длина дуги: L = ∫_{np.pi/6}^{np.pi/3} √(1 + (y\')²) dx = {arc_length_ind}")
print(f"Численно: {float(arc_length_ind):.8f}")

# Визуализация
x_ind_plot = np.linspace(np.pi/6, np.pi/3, 200)
y_ind_plot = 1 / np.cos(2*x_ind_plot)

plt.figure(figsize=(15, 10))

# График функции
plt.subplot(2, 2, 1)
plt.plot(x_ind_plot, y_ind_plot, 'b-', linewidth=2)
plt.fill_between(x_ind_plot, 0, y_ind_plot, alpha=0.3, color='blue')
plt.grid(True, alpha=0.3)
plt.xlabel('x')
plt.ylabel('y')
plt.title('Индивидуальное задание 1 (вар.18): y = 1/cos(2x)\nДлина дуги от π/6 до π/3')
plt.axvline(x=np.pi/6, color='r', linestyle='--', label='x = π/6')
plt.axvline(x=np.pi/3, color='g', linestyle='--', label='x = π/3')
plt.legend()

# Длина дуги (интеграл)
plt.subplot(2, 2, 2)
# Вычисляем подынтегральную функцию
x_sub = np.linspace(np.pi/6, np.pi/3, 200)
dy_dx = (2 * np.sin(2*x_sub)) / (np.cos(2*x_sub)**2)
integrand = np.sqrt(1 + dy_dx**2)
plt.plot(x_sub, integrand, 'r-', linewidth=2)
plt.fill_between(x_sub, 0, integrand, alpha=0.3, color='red')
plt.grid(True, alpha=0.3)
plt.xlabel('x')
plt.ylabel('√(1 + (y\')²)')
plt.title('Индивидуальное задание 1 (вар.18): Подынтегральная функция')

# Сечение функции
plt.subplot(2, 2, 3)
# Показываем более широкий диапазон
x_wide = np.linspace(np.pi/6-0.2, np.pi/3+0.2, 300)
y_wide = 1 / np.cos(2*x_wide)
plt.plot(x_wide, y_wide, 'b-', linewidth=2)
plt.fill_between(x_ind_plot, 0, y_ind_plot, alpha=0.3, color='blue')
plt.grid(True, alpha=0.3)
plt.xlabel('x')
plt.ylabel('y')
plt.title('Индивидуальное задание 1 (вар.18): Функция на расширенном интервале')
plt.axvline(x=np.pi/6, color='r', linestyle='--')
plt.axvline(x=np.pi/3, color='g', linestyle='--')

# Текст с результатом
plt.subplot(2, 2, 4)
plt.axis('off')
plt.text(0.1, 0.9, "Результат вычисления:", fontsize=14, weight='bold')
plt.text(0.1, 0.7, f"Функция: y = 1 / cos(2x)", fontsize=12)
plt.text(0.1, 0.55, f"Отрезок: x ∈ [π/6, π/3] = [{np.pi/6:.4f}, {np.pi/3:.4f}]", fontsize=12)
plt.text(0.1, 0.4, f"Длина дуги:", fontsize=12)
plt.text(0.1, 0.28, f"L = {arc_length_ind}", fontsize=12)
plt.text(0.1, 0.16, f"Численно: {float(arc_length_ind):.8f}", fontsize=12, weight='bold', color='blue')

plt.tight_layout()
plt.show()

# Задания для самостоятельной работы
print("\n" + "="*60)
print("Задания для самостоятельной работы")
print("="*60)

print("\n--- Упражнение 1С ---")
print("Построить графики функций y = x² + 1, y = 3 - x, y = 1")
print("Вычислить площадь фигуры, ограниченной графиками всех трех функций")

# Находим точки пересечения
x_sym_c = Symbol('x')
# Пересечение y = x²+1 и y = 3-x
eq_c1 = x_sym_c**2 + 1 - (3 - x_sym_c)
roots_c1 = solve(eq_c1, x_sym_c)
print(f"Пересечение x²+1 и 3-x: x = {roots_c1}")

# Пересечение y = x²+1 и y = 1
eq_c2 = x_sym_c**2 + 1 - 1
roots_c2 = solve(eq_c2, x_sym_c)
print(f"Пересечение x²+1 и 1: x = {roots_c2}")

# Пересечение y = 3-x и y = 1
roots_c3 = solve(3 - x_sym_c - 1, x_sym_c)
print(f"Пересечение 3-x и 1: x = {roots_c3}")

# Площадь фигуры
x_c_plot = np.linspace(-1, 3, 200)
y1_c = x_c_plot**2 + 1
y2_c = 3 - x_c_plot
y3_c = np.ones_like(x_c_plot)

plt.figure(figsize=(12, 8))
plt.plot(x_c_plot, y1_c, 'r-', linewidth=2, label='y = x² + 1')
plt.plot(x_c_plot, y2_c, 'b-', linewidth=2, label='y = 3 - x')
plt.plot(x_c_plot, y3_c, 'g-', linewidth=2, label='y = 1')
# Закрашиваем область между кривыми
x_fill = np.linspace(0, 1, 100)
y_top = 3 - x_fill
y_bottom = x_fill**2 + 1
plt.fill_between(x_fill, y_bottom, y_top, alpha=0.3, color='yellow')
plt.grid(True, alpha=0.3)
plt.xlabel('x')
plt.ylabel('y')
plt.title('Упражнение 1С: Фигура, ограниченная тремя кривыми')
plt.legend()
plt.show()

print("\n--- Упражнение 2С ---")
print("Построить график астроиды x = cos³t, y = sin³t, t∈[0,2π]")
print("Вычислить площадь фигуры, ограниченной графиком")

t_ast = np.linspace(0, 2*np.pi, 500)
x_ast = np.cos(t_ast)**3
y_ast = np.sin(t_ast)**3

# Площадь астроиды: S = 3π/8
area_ast = 3 * np.pi / 8

plt.figure(figsize=(10, 10))
plt.plot(x_ast, y_ast, 'b-', linewidth=2)
plt.fill(x_ast, y_ast, alpha=0.3, color='blue')
plt.grid(True, alpha=0.3)
plt.axis('equal')
plt.xlabel('x')
plt.ylabel('y')
plt.title(f'Упражнение 2С: Астроида x = cos³t, y = sin³t\nПлощадь = 3π/8 = {area_ast:.8f}')
plt.show()
print(f"Площадь астроиды: S = 3π/8 = {area_ast:.8f}")

print("\n--- Упражнение 3С ---")
print("Построить фигуру, ограниченную кривыми r = 1, r = 2 и лучами φ = π/4, φ = 3π/4")
print("Найти ее площадь")

# Площадь в полярных координатах: S = 1/2 ∫ (r₂² - r₁²) dφ
phi_3c = Symbol('phi')
area_3c = Rational(1,2) * integrate(2**2 - 1**2, (phi_3c, np.pi/4, 3*np.pi/4))
print(f"Площадь: S = 1/2 ∫_{{π/4}}^{{3π/4}} (4 - 1) dφ = {area_3c}")
print(f"Численно: {float(area_3c):.8f}")

# Визуализация
phi_3c_plot = np.linspace(np.pi/4, 3*np.pi/4, 100)
r1 = np.ones_like(phi_3c_plot)
r2 = 2 * np.ones_like(phi_3c_plot)
x1 = r1 * np.cos(phi_3c_plot)
y1 = r1 * np.sin(phi_3c_plot)
x2 = r2 * np.cos(phi_3c_plot)
y2 = r2 * np.sin(phi_3c_plot)

plt.figure(figsize=(10, 10))
# Полные окружности
phi_full = np.linspace(0, 2*np.pi, 200)
plt.plot(np.cos(phi_full), np.sin(phi_full), 'b--', alpha=0.5, label='r = 1')
plt.plot(2*np.cos(phi_full), 2*np.sin(phi_full), 'r--', alpha=0.5, label='r = 2')
# Область между лучами
plt.fill_betweenx(np.sin(phi_3c_plot), x1, x2, alpha=0.3, color='green')
# Лучи
plt.plot([0, np.cos(np.pi/4)*2.5], [0, np.sin(np.pi/4)*2.5], 'k--', linewidth=1)
plt.plot([0, np.cos(3*np.pi/4)*2.5], [0, np.sin(3*np.pi/4)*2.5], 'k--', linewidth=1)
plt.grid(True, alpha=0.3)
plt.axis('equal')
plt.xlabel('x')
plt.ylabel('y')
plt.title(f'Упражнение 3С: Область между r=1 и r=2\nφ∈[π/4, 3π/4]\nПлощадь = {float(area_3c):.8f}')
plt.legend()
plt.show()

print("\n--- Упражнение 4С ---")
print("Найти длину замкнутой кривой, заданной параметрически")
print("y = sin³t, x = cos³t, t∈[0,2π] (астроида)")

t_sym4 = Symbol('t')
x4 = cos(t_sym4)**3
y4 = sin(t_sym4)**3
dx_dt4 = diff(x4, t_sym4)
dy_dt4 = diff(y4, t_sym4)
arc_length4 = integrate(sqrt(dx_dt4**2 + dy_dt4**2), (t_sym4, 0, 2*np.pi))
print(f"Длина астроиды: L = ∫₀^(2π) √((dx/dt)² + (dy/dt)²) dt = {arc_length4}")
print(f"Численно: {float(arc_length4):.8f}")
print(f"Формула длины астроиды: L = 6a, здесь a=1 → L = 6")