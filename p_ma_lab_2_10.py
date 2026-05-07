"""
Практикум 2.10. Вычисление кратных интегралов
Вариант 18
"""

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from matplotlib import cm
from sympy import symbols, integrate, sqrt, sin, cos, exp, log, pprint, Rational, simplify, oo, pi, E
from scipy.integrate import dblquad, tplquad

# Настройка русских шрифтов
plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['axes.unicode_minus'] = False

print("="*60)
print("Практикум 2.10 - Вычисление кратных интегралов")
print("Вариант 18")
print("="*60)

# Упражнение 1
print("\n--- Упражнение 1 ---")
print("Вычислить двойной интеграл ∫∫_G (x + y^2) dxdy")
print("Область G ограничена кривыми y = 2x и y = x^2")

# Символьные переменные
x, y = symbols('x y')
f1 = x + y**2

print(f"Подынтегральная функция: f(x,y) = {f1}")
print("Границы области: y = 2x (прямая) и y = x^2 (парабола)")

# Находим точки пересечения
from sympy import solve
intersections = solve(2*x - x**2, x)
print(f"Точки пересечения: x = {intersections[0]} и x = {intersections[1]}")

# Область: x от 0 до 2, y от x^2 до 2x
print("На интервале x∈[0,2]: x^2 ≤ 2x, поэтому y меняется от x^2 до 2x")

# Вычисляем внутренний интеграл по y
inner1 = integrate(f1, (y, x**2, 2*x))
print(f"\nВнутренний интеграл ∫_{{x^2}}^{{2x}} (x + y^2) dy = {inner1}")

# Вычисляем внешний интеграл по x
result1 = integrate(inner1, (x, 0, 2))
print(f"\nДвойной интеграл = {result1}")
print(f"Численное значение: {float(result1)}")

# Проверка численным методом
def f_dblquad(x, y):
    return x + y**2

result_numeric, error = dblquad(f_dblquad, 0, 2, lambda x: x**2, lambda x: 2*x)
print(f"\nПроверка (scipy): {result_numeric}, погрешность: {error}")

# Визуализация области интегрирования
print("\n--- Визуализация области интегрирования ---")

x_vals = np.linspace(-0.5, 2.5, 200)
y1_vals = x_vals**2
y2_vals = 2*x_vals

plt.figure(figsize=(14, 10))

# График 1: Область интегрирования
plt.subplot(2, 2, 1)
plt.fill_between(x_vals, y1_vals, y2_vals, where=(y2_vals >= y1_vals), 
                 alpha=0.3, color='green', label='Область G')
plt.plot(x_vals, y1_vals, 'r-', linewidth=2, label='y = x^2')
plt.plot(x_vals, y2_vals, 'b-', linewidth=2, label='y = 2x')
plt.fill_between(x_vals, 0, y1_vals, where=(y1_vals >= 0), alpha=0.1, color='gray')
plt.grid(True, alpha=0.3)
plt.xlabel('x')
plt.ylabel('y')
plt.title('Упражнение 1: Область интегрирования G')
plt.legend()
plt.axhline(y=0, color='k', linestyle='-', alpha=0.3)

# График 2: 3D поверхность подынтегральной функции
ax2 = plt.subplot(2, 2, 2, projection='3d')
x_3d = np.linspace(0, 2, 50)
y_3d = np.linspace(0, 4, 50)
X, Y = np.meshgrid(x_3d, y_3d)
Z_val = X + Y**2
surf = ax2.plot_surface(X, Y, Z_val, cmap=cm.viridis, alpha=0.8)
# Создаем маску для области
mask = (Y >= X**2) & (Y <= 2*X)
Z_masked = np.where(mask, Z_val, np.nan)
ax2.plot_surface(X, Y, Z_masked, cmap=cm.plasma, alpha=0.9)
ax2.set_xlabel('x')
ax2.set_ylabel('y')
ax2.set_zlabel('z')
ax2.set_title('Упражнение 1: Поверхность f(x,y)=x+y^2')
plt.colorbar(surf, ax=ax2, shrink=0.5, aspect=5)

# График 3: Расстановка пределов вторым способом (по y)
plt.subplot(2, 2, 3)
y_vals_rev = np.linspace(0, 4, 200)
x_left = np.sqrt(y_vals_rev)
x_right = y_vals_rev/2
mask2 = x_right <= x_left
plt.fill_between(y_vals_rev[mask2], x_right[mask2], x_left[mask2], 
                 alpha=0.3, color='green')
plt.plot(y_vals_rev, x_left, 'r-', linewidth=2, label='x = sqrt(y)')
plt.plot(y_vals_rev, x_right, 'b-', linewidth=2, label='x = y/2')
plt.grid(True, alpha=0.3)
plt.xlabel('y')
plt.ylabel('x')
plt.title('Упражнение 1: Область (порядок dx dy)')
plt.legend()

# График 4: Значения интеграла
plt.subplot(2, 2, 4)
x_vals_int = np.linspace(0, 2, 100)
I_vals = []
for x0 in x_vals_int:
    inner_val = integrate(f1, (y, x**2, 2*x))
    I_vals.append(float(integrate(inner_val, (x, 0, x0)).evalf()))
plt.plot(x_vals_int, I_vals, 'b-', linewidth=2)
plt.fill_between(x_vals_int, 0, I_vals, alpha=0.3, color='blue')
plt.axhline(y=float(result1), color='r', linestyle='--', label=f'Интеграл = {float(result1):.4f}')
plt.grid(True, alpha=0.3)
plt.xlabel('x (верхний предел)')
plt.ylabel('I(x)')
plt.title('Упражнение 1: Значение интеграла\nв зависимости от верхнего предела')
plt.legend()

plt.tight_layout()
plt.show()

# Упражнение 2
print("\n" + "="*60)
print("--- Упражнение 2 ---")
print("Вычислить тройной интеграл ∫∫∫_V z dxdydz")
print("Область V ограничена координатными плоскостями x=0, y=0, z=0 и плоскостью x+y+z=1")

z_sym = symbols('z')
f2 = z_sym
print(f"Подынтегральная функция: f(x,y,z) = {f2}")
print("Область: x ≥ 0, y ≥ 0, z ≥ 0, x + y + z ≤ 1")

inner_z = integrate(f2, (z_sym, 0, 1 - x - y))
print(f"\nИнтеграл по z: ∫₀^(1-x-y) z dz = {inner_z}")

inner_y = integrate(inner_z, (y, 0, 1 - x))
print(f"Интеграл по y: {inner_y}")

result2 = integrate(inner_y, (x, 0, 1))
print(f"\nТройной интеграл = {result2}")
print(f"Численное значение: {float(result2)}")

# Проверка численным методом
def f_tplquad(x, y, z):
    return z

result_numeric2, error2 = tplquad(f_tplquad, 0, 1, lambda x: 0, lambda x: 1-x, 
                                   lambda x, y: 0, lambda x, y: 1-x-y)
print(f"\nПроверка (scipy): {result_numeric2}, погрешность: {error2}")

# Визуализация области
print("\n--- Визуализация области интегрирования ---")

fig = plt.figure(figsize=(16, 10))

ax1 = fig.add_subplot(2, 2, 1, projection='3d')
x_tetra = np.linspace(0, 1, 50)
y_tetra = np.linspace(0, 1, 50)
X_tetra, Y_tetra = np.meshgrid(x_tetra, y_tetra)
Z_tetra = 1 - X_tetra - Y_tetra
Z_tetra = np.where(Z_tetra >= 0, Z_tetra, np.nan)

surf = ax1.plot_surface(X_tetra, Y_tetra, Z_tetra, cmap=cm.viridis, alpha=0.7)
ax1.set_xlabel('x')
ax1.set_ylabel('y')
ax1.set_zlabel('z')
ax1.set_title('Упражнение 2: Область интегрирования (тетраэдр)')
ax1.plot([0, 1], [0, 0], [0, 0], 'k-', linewidth=1)
ax1.plot([0, 0], [0, 1], [0, 0], 'k-', linewidth=1)
ax1.plot([0, 0], [0, 0], [0, 1], 'k-', linewidth=1)
plt.colorbar(surf, ax=ax1, shrink=0.5, aspect=5)

ax2 = fig.add_subplot(2, 2, 2)
for z_val in [0, 0.2, 0.4, 0.6, 0.8]:
    x_seg = np.linspace(0, 1 - z_val, 100)
    y_seg = (1 - z_val) - x_seg
    ax2.plot(x_seg, y_seg, label=f'z = {z_val}')
ax2.fill_between([0, 1], [0, 0], [1, 0], alpha=0.1)
ax2.grid(True, alpha=0.3)
ax2.set_xlabel('x')
ax2.set_ylabel('y')
ax2.set_title('Упражнение 2: Сечения области при разных z')
ax2.legend()
ax2.set_aspect('equal')

ax3 = fig.add_subplot(2, 2, 3)
x_proj = np.linspace(0, 1, 100)
y_proj = 1 - x_proj
ax3.fill_between(x_proj, 0, y_proj, alpha=0.3, color='green')
ax3.plot(x_proj, y_proj, 'r-', linewidth=2)
ax3.grid(True, alpha=0.3)
ax3.set_xlabel('x')
ax3.set_ylabel('y')
ax3.set_title('Упражнение 2: Проекция области на плоскость xy')

ax4 = fig.add_subplot(2, 2, 4)
print(f"Объем тетраэдра: V = 1/6 = {1/6:.6f}")
print(f"Среднее значение z: <z> = 1/4 = {0.25}")

ax4.bar(['Объем V', '∫∫∫ z dV'], [1/6, float(result2)], color=['blue', 'green'], alpha=0.7)
ax4.set_ylabel('Значение')
ax4.set_title('Упражнение 2: Объем и интеграл')
for i, val in enumerate([1/6, float(result2)]):
    ax4.text(i, val + 0.002, f'{val:.4f}', ha='center', fontsize=10)

plt.tight_layout()
plt.show()

# Индивидуальное задание (Вариант 18)
print("\n" + "="*60)
print("Индивидуальное задание (Вариант 18)")
print("="*60)
print("∫∫_S (√(4-3y)/x) dxdy")
print("S = { 1 ≤ x ≤ e, ln x ≤ y ≤ 1 }")

x_ind, y_ind = symbols('x y')
f_ind = sqrt(4 - 3*y_ind) / x_ind

print(f"\nПодынтегральная функция: f(x,y) = {f_ind}")
print("Область интегрирования: x ∈ [1, e], y ∈ [ln x, 1]")

inner_ind = integrate(f_ind, (y_ind, log(x_ind), 1))
print(f"\nВнутренний интеграл: ∫_{{ln x}}^{1} √(4-3y)/x dy = {inner_ind}")

result_ind = integrate(inner_ind, (x_ind, 1, E))
print(f"\nДвойной интеграл = {result_ind}")
print(f"Численное значение: {float(result_ind)}")

# Проверка численным методом (с защитой от sqrt отрицательных)
def f_dblquad_ind(x, y):
    val = 4 - 3*y
    if val >= 0:
        return np.sqrt(val) / x
    else:
        return 0

result_numeric_ind, error_ind = dblquad(f_dblquad_ind, 1, np.e, lambda x: np.log(x), lambda x: 1)
print(f"\nПроверка (scipy): {result_numeric_ind}, погрешность: {error_ind}")

# Визуализация индивидуального задания
print("\n--- Визуализация индивидуального задания ---")

x_vals_ind = np.linspace(1, np.e, 200)
y_lower = np.log(x_vals_ind)
y_upper = np.ones_like(x_vals_ind)

fig = plt.figure(figsize=(16, 10))

ax1 = fig.add_subplot(2, 2, 1)
ax1.fill_between(x_vals_ind, y_lower, y_upper, alpha=0.3, color='green', label='Область S')
ax1.plot(x_vals_ind, y_lower, 'r-', linewidth=2, label='y = ln x')
ax1.plot(x_vals_ind, y_upper, 'b-', linewidth=2, label='y = 1')
ax1.axvline(x=1, color='gray', linestyle='--', label='x = 1')
ax1.axvline(x=np.e, color='gray', linestyle='--', label='x = e')
ax1.grid(True, alpha=0.3)
ax1.set_xlabel('x')
ax1.set_ylabel('y')
ax1.set_title('Индивидуальное задание (вар.18): Область интегрирования S')
ax1.legend()

# 3D поверхность подынтегральной функции
ax2 = fig.add_subplot(2, 2, 2, projection='3d')
x_3d_ind = np.linspace(1, np.e, 50)
y_3d_ind = np.linspace(0, 1.5, 50)
X_ind, Y_ind = np.meshgrid(x_3d_ind, y_3d_ind)
Z_ind_val = np.sqrt(np.maximum(4 - 3*Y_ind, 0)) / X_ind
Z_ind_val = np.where(Z_ind_val < 10, Z_ind_val, np.nan)
surf = ax2.plot_surface(X_ind, Y_ind, Z_ind_val, cmap=cm.viridis, alpha=0.8)
ax2.set_xlabel('x')
ax2.set_ylabel('y')
ax2.set_zlabel('z')
ax2.set_title('Индивидуальное задание (вар.18): Поверхность f(x,y)=√(4-3y)/x')
plt.colorbar(surf, ax=ax2, shrink=0.5, aspect=5)

# Линии уровня с областью
ax3 = fig.add_subplot(2, 2, 3)
cs = ax3.contour(X_ind, Y_ind, Z_ind_val, levels=20, cmap=cm.viridis)
ax3.clabel(cs, cs.levels[::2], inline=True, fontsize=8)
ax3.fill_between(x_vals_ind, y_lower, y_upper, alpha=0.3, color='green')
ax3.plot(x_vals_ind, y_lower, 'r-', linewidth=2)
ax3.plot(x_vals_ind, y_upper, 'b-', linewidth=2)
ax3.set_xlim(1, np.e)
ax3.set_ylim(0, 1.2)
ax3.grid(True, alpha=0.3)
ax3.set_xlabel('x')
ax3.set_ylabel('y')
ax3.set_title('Индивидуальное задание (вар.18): Линии уровня и область')
plt.colorbar(cs, ax=ax3, label='z')

# Значение интеграла в зависимости от верхнего предела
ax4 = fig.add_subplot(2, 2, 4)
x_vals_int_ind = np.linspace(1, np.e, 30)
I_vals_ind = []
for x0 in x_vals_int_ind:
    try:
        inner_val = integrate(f_ind, (y_ind, log(x_ind), 1))
        I_vals_ind.append(float(integrate(inner_val, (x_ind, 1, x0)).evalf()))
    except:
        I_vals_ind.append(0)

ax4.plot(x_vals_int_ind, I_vals_ind, 'b-', linewidth=2)
ax4.fill_between(x_vals_int_ind, 0, I_vals_ind, alpha=0.3, color='blue')
ax4.axhline(y=float(result_ind), color='r', linestyle='--', label=f'Интеграл = {float(result_ind):.5f}')
ax4.grid(True, alpha=0.3)
ax4.set_xlabel('x (верхний предел)')
ax4.set_ylabel('I(x)')
ax4.set_title('Индивидуальное задание (вар.18): Значение интеграла\nв зависимости от x_max')
ax4.legend()

plt.tight_layout()
plt.show()

# Дополнительная визуализация
print("\n--- Дополнительная визуализация ---")

fig = plt.figure(figsize=(12, 10))

# Тепловая карта
ax1 = fig.add_subplot(2, 2, 1)
X_heat = np.linspace(1, np.e, 100)
Y_heat = np.linspace(0, 1.2, 100)
Xh, Yh = np.meshgrid(X_heat, Y_heat)
Zh = np.sqrt(np.maximum(4 - 3*Yh, 0)) / Xh
Zh = np.where(Zh < 15, Zh, np.nan)

im = ax1.imshow(Zh, extent=[1, np.e, 0, 1.2], origin='lower', aspect='auto', cmap='hot')
ax1.fill_between(x_vals_ind, y_lower, 1.2, color='blue', alpha=0.3)
ax1.plot(x_vals_ind, y_lower, 'b-', linewidth=2)
ax1.set_xlabel('x')
ax1.set_ylabel('y')
ax1.set_title('Индивидуальное задание: Тепловая карта f(x,y)')
plt.colorbar(im, ax=ax1, label='f(x,y)')

# Профили функции
ax2 = fig.add_subplot(2, 2, 2)
for y_prof in [0.2, 0.4, 0.6, 0.8, 1.0]:
    if y_prof <= 1:
        Z_prof = np.sqrt(4 - 3*y_prof) / x_vals_ind
        ax2.plot(x_vals_ind, Z_prof, linewidth=2, label=f'y = {y_prof}')
ax2.grid(True, alpha=0.3)
ax2.set_xlabel('x')
ax2.set_ylabel('f(x,y)')
ax2.set_title('Индивидуальное задание: Профили функции\nпри фиксированных y')
ax2.legend()

# 3D поверхность с ограничением
ax3 = fig.add_subplot(2, 2, 3, projection='3d')
x_3d_ind2 = np.linspace(1, np.e, 60)
y_3d_ind2 = np.linspace(0, 1.2, 60)
X3, Y3 = np.meshgrid(x_3d_ind2, y_3d_ind2)
Z3_val = np.sqrt(np.maximum(4 - 3*Y3, 0)) / X3
Z3_val = np.where(Z3_val < 15, Z3_val, np.nan)
mask = Y3 >= np.log(X3)
Z_masked3 = np.where(mask, Z3_val, np.nan)
surf = ax3.plot_surface(X3, Y3, Z_masked3, cmap=cm.plasma, alpha=0.8)
ax3.set_xlabel('x')
ax3.set_ylabel('y')
ax3.set_zlabel('z')
ax3.set_title('Индивидуальное задание: Поверхность\nтолько над областью S')
plt.colorbar(surf, ax=ax3, shrink=0.5, aspect=5)

# Вклад каждого x в интеграл
ax4 = fig.add_subplot(2, 2, 4)
anim_vals = []
x_anim = np.linspace(1, np.e, 20)
for xi in x_anim:
    y_low = np.log(xi)
    y_vals_local = np.linspace(y_low, 1, 10)
    f_vals_local = np.sqrt(np.maximum(4 - 3*y_vals_local, 0)) / xi
    anim_vals.append(np.trapezoid(f_vals_local, y_vals_local))  # используем np.trapezoid

ax4.bar(range(len(x_anim)), anim_vals, alpha=0.7, color='green')
ax4.set_xlabel('Индекс x (множество точек)')
ax4.set_ylabel('Вклад в интеграл')
ax4.set_title(f'Индивидуальное задание: Вклад каждого x\nСумма = {float(result_ind):.5f}')
if len(anim_vals) > 0:
    ax4.axhline(y=np.mean(anim_vals), color='r', linestyle='--', label='Средний вклад')
    ax4.legend()

plt.tight_layout()
plt.show()

# Сравнение с объемом параллелепипеда
print("\n--- Сравнение результатов ---")
print(f"Значение интеграла: {float(result_ind):.6f}")
area_S = np.e - 1 - (np.e * np.log(np.e) - np.e - (1 * np.log(1) - 1))
print(f"Площадь области S: e - 2 = {np.e - 2:.6f}")
print(f"Примерное среднее значение функции: {float(result_ind)/(np.e - 2):.4f}")

# Задания для самостоятельной работы
print("\n" + "="*60)
print("Задания для самостоятельной работы")
print("="*60)

print("\n--- Упражнение 1С ---")
print("Вычислить интеграл ∫∫_G sin(xy) dxdy")
print("Область G ограничена кривыми y = 1-2x^2 и y + x = 0")

from sympy import solveset, S
x_sym = symbols('x')
eq1 = 1 - 2*x_sym**2 + x_sym
intersections_c1 = solve(eq1, x_sym)
print(f"Точки пересечения: {intersections_c1}")

print("\n--- Упражнение 2С ---")
print("Вычислить тройной интеграл ∫∫∫_V xyz dxdydz")
print("Область V: x = y^2, y = x^2, z = xy, z = 0")

print("\n--- Упражнение 3С ---")
print("Вычислить ∫∫∫_V √(x^2+y^2+z^2) dxdydz")
print("Область V: x^2+y^2+z^2 ≤ z")