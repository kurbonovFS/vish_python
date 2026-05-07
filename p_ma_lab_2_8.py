"""
Практикум 2.8. Экстремумы функций нескольких переменных
Вариант 18
"""

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from matplotlib import cm
from sympy import symbols, diff, solve, Matrix, hessian, sqrt, sin, cos, exp, log, pprint, lambdify, simplify

# Настройка русских шрифтов
plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['axes.unicode_minus'] = False

print("="*60)
print("Практикум 2.8 - Экстремумы функций нескольких переменных")
print("Вариант 18")
print("="*60)

# Упражнение 1 (Вариант 18)
print("\n--- Упражнение 1 (Вариант 18) ---")
print("Функция для двух переменных: f(x,y) = 8 - 6x + 4y - x² - y²")

# Символьные переменные
x, y = symbols('x y')
f2 = 8 - 6*x + 4*y - x**2 - y**2

print(f"f(x,y) = {f2}")

# Нахождение стационарных точек
df_dx = diff(f2, x)
df_dy = diff(f2, y)

print(f"\nЧастные производные:")
print(f"∂f/∂x = {df_dx}")
print(f"∂f/∂y = {df_dy}")

# Решение системы
critical_points = solve([df_dx, df_dy], (x, y))
print(f"\nСтационарные точки: {critical_points}")

# Проверка достаточного условия
d2f_dx2 = diff(f2, x, 2)
d2f_dy2 = diff(f2, y, 2)
d2f_dxdy = diff(df_dx, y)

print(f"\nВторые производные:")
print(f"∂²f/∂x² = {d2f_dx2}")
print(f"∂²f/∂y² = {d2f_dy2}")
print(f"∂²f/∂x∂y = {d2f_dxdy}")

# Координаты стационарной точки (для словаря)
if isinstance(critical_points, dict):
    x0 = critical_points[x]
    y0 = critical_points[y]
else:
    # Если список кортежей
    x0, y0 = critical_points[0]

print(f"\nКоординаты стационарной точки: x = {x0}, y = {y0}")

A_val = d2f_dx2
B_val = d2f_dxdy
C_val = d2f_dy2
D_val = A_val * C_val - B_val**2

print(f"\nA = {A_val}, B = {B_val}, C = {C_val}")
print(f"D = {D_val}")

if D_val > 0 and A_val > 0:
    f_val = f2.subs([(x, x0), (y, y0)])
    print(f"Точка является локальным минимумом")
    print(f"Значение функции: f({x0}, {y0}) = {f_val}")
elif D_val > 0 and A_val < 0:
    f_val = f2.subs([(x, x0), (y, y0)])
    print(f"Точка является локальным максимумом")
    print(f"Значение функции: f({x0}, {y0}) = {f_val}")
elif D_val < 0:
    print(f"Точка является седловой")
else:
    print(f"Требуется дополнительное исследование")

# Визуализация функции
print("\n--- Визуализация функции ---")

x_vals = np.linspace(-8, 5, 100)
y_vals = np.linspace(-5, 8, 100)
X, Y = np.meshgrid(x_vals, y_vals)
f2_func = lambdify([x, y], f2, 'numpy')
Z = f2_func(X, Y)

fig = plt.figure(figsize=(16, 10))

# 3D поверхность
ax1 = fig.add_subplot(2, 2, 1, projection='3d')
surf1 = ax1.plot_surface(X, Y, Z, cmap=cm.viridis, alpha=0.8)
ax1.scatter(float(x0), float(y0), float(f2.subs([(x, x0), (y, y0)])), 
            c='r', s=100, marker='o', label='Точка экстремума')
ax1.set_xlabel('x')
ax1.set_ylabel('y')
ax1.set_zlabel('z')
ax1.set_title('Упражнение 1: 3D поверхность f(x,y) = 8 - 6x + 4y - x² - y²')
fig.colorbar(surf1, ax=ax1, shrink=0.5, aspect=5)

# Линии уровня
ax2 = fig.add_subplot(2, 2, 2)
cs = ax2.contour(X, Y, Z, levels=30, cmap=cm.viridis)
ax2.clabel(cs, cs.levels[::3], inline=True, fontsize=8)
ax2.plot(float(x0), float(y0), 'ro', markersize=10, label='Точка экстремума')
ax2.grid(True, alpha=0.3)
ax2.set_xlabel('x')
ax2.set_ylabel('y')
ax2.set_title('Упражнение 1: Линии уровня f(x,y)')
ax2.legend()
fig.colorbar(cs, ax=ax2, label='z')

# 2D сечение при y = y0
ax3 = fig.add_subplot(2, 2, 3)
x_line = np.linspace(float(x0)-5, float(x0)+5, 100)
y_fixed = float(y0)
Z_line = f2_func(x_line, y_fixed)
ax3.plot(x_line, Z_line, 'b-', linewidth=2)
ax3.axvline(x=float(x0), color='r', linestyle='--', label=f'x = {x0}')
ax3.axhline(y=float(f2.subs([(x, x0), (y, y0)])), color='g', linestyle=':', label=f'max = {float(f2.subs([(x, x0), (y, y0)])):.2f}')
ax3.grid(True, alpha=0.3)
ax3.set_xlabel('x')
ax3.set_ylabel('z')
ax3.set_title(f'Упражнение 1: Сечение при y = {y0}')
ax3.legend()

# 2D сечение при x = x0
ax4 = fig.add_subplot(2, 2, 4)
y_line = np.linspace(float(y0)-5, float(y0)+5, 100)
x_fixed = float(x0)
Z_line_y = f2_func(x_fixed, y_line)
ax4.plot(y_line, Z_line_y, 'b-', linewidth=2)
ax4.axvline(x=float(y0), color='r', linestyle='--', label=f'y = {y0}')
ax4.axhline(y=float(f2.subs([(x, x0), (y, y0)])), color='g', linestyle=':', label=f'max = {float(f2.subs([(x, x0), (y, y0)])):.2f}')
ax4.grid(True, alpha=0.3)
ax4.set_xlabel('y')
ax4.set_ylabel('z')
ax4.set_title(f'Упражнение 1: Сечение при x = {x0}')
ax4.legend()

plt.tight_layout()
plt.show()

# Упражнение 2
print("\n--- Упражнение 2 ---")

def analyze_extremum(f, vars, point):
    """
    Анализирует точку на экстремум для функции двух переменных
    """
    x_sym, y_sym = vars
    x0, y0 = point
    
    # Вычисляем частные производные в точке
    fx = diff(f, x_sym).subs([(x_sym, x0), (y_sym, y0)])
    fy = diff(f, y_sym).subs([(x_sym, x0), (y_sym, y0)])
    
    # Вычисляем вторые производные в точке
    fxx = diff(f, x_sym, 2).subs([(x_sym, x0), (y_sym, y0)])
    fyy = diff(f, y_sym, 2).subs([(x_sym, x0), (y_sym, y0)])
    fxy = diff(f, x_sym, y_sym).subs([(x_sym, x0), (y_sym, y0)])
    
    # Матрица Гессе
    H = Matrix([[fxx, fxy], [fxy, fyy]])
    
    # Главные миноры
    det1 = fxx
    det2 = H.det()
    
    print(f"\nВ точке ({x0}, {y0}):")
    print(f"∂f/∂x = {fx}, ∂f/∂y = {fy}")
    print(f"∂²f/∂x² = {fxx}")
    print(f"∂²f/∂y² = {fyy}")
    print(f"∂²f/∂x∂y = {fxy}")
    print(f"Матрица Гессе:")
    pprint(H)
    print(f"Главные миноры: Δ₁ = {det1}, Δ₂ = {det2}")
    
    # Проверка необходимого условия
    if fx == 0 and fy == 0:
        print("Необходимое условие выполнено (градиент = 0)")
        
        # Проверка достаточного условия
        if det2 > 0 and det1 > 0:
            f_val = f.subs([(x_sym, x0), (y_sym, y0)])
            print(f"Точка является ЛОКАЛЬНЫМ МИНИМУМОМ")
            print(f"Значение функции: f = {f_val}")
            return "min", f_val
        elif det2 > 0 and det1 < 0:
            f_val = f.subs([(x_sym, x0), (y_sym, y0)])
            print(f"Точка является ЛОКАЛЬНЫМ МАКСИМУМОМ")
            print(f"Значение функции: f = {f_val}")
            return "max", f_val
        elif det2 < 0:
            print(f"Точка является СЕДЛОВОЙ")
            return "saddle", None
        else:
            print("Требуется дополнительное исследование")
            return "unknown", None
    else:
        print("Необходимое условие не выполнено - точка не является экстремумом")
        return "not_extremum", None

print("Функция analyze_extremum создана")

# Упражнение 3
print("\n--- Упражнение 3 ---")
print("Функция: z = x² + y² - 2ln x - 18ln y")

f3 = x**2 + y**2 - 2*log(x) - 18*log(y)
print(f"f(x,y) = {f3}")

# Область определения: x > 0, y > 0
print("Область определения: x > 0, y > 0")

# Частные производные
df3_dx = diff(f3, x)
df3_dy = diff(f3, y)
print(f"\n∂f/∂x = {df3_dx}")
print(f"∂f/∂y = {df3_dy}")

# Решение системы
critical3 = solve([df3_dx, df3_dy], (x, y))
print(f"\nСтационарные точки: {critical3}")

# Проверка на экстремум (берем только точки с x>0, y>0)
for point in critical3:
    x_val = point[0]  # первый элемент кортежа - x
    y_val = point[1]  # второй элемент кортежа - y
    if x_val > 0 and y_val > 0:
        analyze_extremum(f3, (x, y), (float(x_val), float(y_val)))

# Визуализация функции из упражнения 3
print("\n--- Визуализация f(x,y) = x² + y² - 2ln x - 18ln y ---")

x_vals3 = np.linspace(0.5, 3, 80)
y_vals3 = np.linspace(0.5, 8, 80)
X3, Y3 = np.meshgrid(x_vals3, y_vals3)
f3_func = lambdify([x, y], f3, 'numpy')
Z3 = f3_func(X3, Y3)

# Ограничиваем значения для лучшей визуализации
Z3 = np.clip(Z3, -50, 50)

fig = plt.figure(figsize=(16, 8))

ax1 = fig.add_subplot(1, 2, 1, projection='3d')
surf1 = ax1.plot_surface(X3, Y3, Z3, cmap=cm.plasma, alpha=0.8)
for point in critical3:
    x_val = float(point[0])
    y_val = float(point[1])
    if x_val > 0 and y_val > 0:
        ax1.scatter(x_val, y_val, float(f3.subs([(x, x_val), (y, y_val)])), 
                   c='r', s=100, marker='o')
ax1.set_xlabel('x')
ax1.set_ylabel('y')
ax1.set_zlabel('z')
ax1.set_title('Упражнение 3: f(x,y) = x² + y² - 2ln x - 18ln y')
fig.colorbar(surf1, ax=ax1, shrink=0.5, aspect=5)

ax2 = fig.add_subplot(1, 2, 2)
cs = ax2.contour(X3, Y3, Z3, levels=30, cmap=cm.plasma)
ax2.clabel(cs, cs.levels[::3], inline=True, fontsize=8)
for point in critical3:
    x_val = float(point[0])
    y_val = float(point[1])
    if x_val > 0 and y_val > 0:
        ax2.plot(x_val, y_val, 'ro', markersize=10)
ax2.grid(True, alpha=0.3)
ax2.set_xlabel('x')
ax2.set_ylabel('y')
ax2.set_title('Упражнение 3: Линии уровня')
fig.colorbar(cs, ax=ax2, label='z')

plt.tight_layout()
plt.show()

# Упражнение 5 (Вариант 18) - функция трех переменных
print("\n--- Упражнение 5 (Вариант 18) ---")
print("Функция трех переменных: u(x,y,z) = 8 - 6x + 4y - 2z - x² - y² - z²")

# Символьные переменные
x3, y3, z3 = symbols('x y z')
u_func = 8 - 6*x3 + 4*y3 - 2*z3 - x3**2 - y3**2 - z3**2

print(f"u(x,y,z) = {u_func}")

# Частные производные
du_dx = diff(u_func, x3)
du_dy = diff(u_func, y3)
du_dz = diff(u_func, z3)

print(f"\nЧастные производные:")
print(f"∂u/∂x = {du_dx}")
print(f"∂u/∂y = {du_dy}")
print(f"∂u/∂z = {du_dz}")

# Нахождение стационарной точки
critical_3d = solve([du_dx, du_dy, du_dz], (x3, y3, z3))
print(f"\nСтационарная точка: {critical_3d}")

x0_3d = critical_3d[x3]
y0_3d = critical_3d[y3]
z0_3d = critical_3d[z3]
print(f"Координаты: x = {x0_3d}, y = {y0_3d}, z = {z0_3d}")

# Матрица Гессе
hessian_matrix = Matrix([[diff(du_dx, x3), diff(du_dx, y3), diff(du_dx, z3)],
                         [diff(du_dy, x3), diff(du_dy, y3), diff(du_dy, z3)],
                         [diff(du_dz, x3), diff(du_dz, y3), diff(du_dz, z3)]])

print("\nМатрица Гессе:")
pprint(hessian_matrix)

# Главные миноры
det1 = hessian_matrix[0, 0]
det2 = hessian_matrix[0, 0] * hessian_matrix[1, 1] - hessian_matrix[0, 1] * hessian_matrix[1, 0]
det3 = hessian_matrix.det()

print(f"\nГлавные миноры:")
print(f"Δ₁ = {det1}")
print(f"Δ₂ = {det2}")
print(f"Δ₃ = {det3}")

# Анализ
print(f"\nАнализ стационарной точки ({x0_3d}, {y0_3d}, {z0_3d}):")

if det1 < 0 and det2 > 0 and det3 < 0:
    u_max = u_func.subs([(x3, x0_3d), (y3, y0_3d), (z3, z0_3d)])
    print(f"Δ₁ < 0, Δ₂ > 0, Δ₃ < 0 - Точка является ЛОКАЛЬНЫМ МАКСИМУМОМ")
    print(f"Значение функции: u_max = {u_max} = {float(u_max):.8f}")
elif det1 > 0 and det2 > 0 and det3 > 0:
    u_min = u_func.subs([(x3, x0_3d), (y3, y0_3d), (z3, z0_3d)])
    print(f"Δ₁ > 0, Δ₂ > 0, Δ₃ > 0 - Точка является ЛОКАЛЬНЫМ МИНИМУМОМ")
    print(f"Значение функции: u_min = {u_min} = {float(u_min):.8f}")
else:
    print("Требуется дополнительное исследование")

# Визуализация функции трех переменных (2D сечения)
print("\n--- Визуализация функции трех переменных (2D сечения) ---")

# Сечение при z = z0
z0_val = float(z0_3d)
x_vals_3d = np.linspace(float(x0_3d)-3, float(x0_3d)+3, 100)
y_vals_3d = np.linspace(float(y0_3d)-3, float(y0_3d)+3, 100)
X_3d, Y_3d = np.meshgrid(x_vals_3d, y_vals_3d)

# Функция при фиксированном z
u_func_fixed_z = lambdify([x3, y3], u_func.subs(z3, z0_val), 'numpy')
Z_3d = u_func_fixed_z(X_3d, Y_3d)

fig = plt.figure(figsize=(16, 10))

# 3D поверхность для фиксированного z
ax1 = fig.add_subplot(2, 2, 1, projection='3d')
surf1 = ax1.plot_surface(X_3d, Y_3d, Z_3d, cmap=cm.viridis, alpha=0.8)
ax1.scatter(float(x0_3d), float(y0_3d), float(u_func.subs([(x3, x0_3d), (y3, y0_3d), (z3, z0_3d)])), 
            c='r', s=100, marker='o')
ax1.set_xlabel('x')
ax1.set_ylabel('y')
ax1.set_zlabel('u')
ax1.set_title(f'Упражнение 5: Сечение при z = {z0_val:.2f}')
fig.colorbar(surf1, ax=ax1, shrink=0.5, aspect=5)

# Линии уровня для фиксированного z
ax2 = fig.add_subplot(2, 2, 2)
cs = ax2.contour(X_3d, Y_3d, Z_3d, levels=30, cmap=cm.viridis)
ax2.clabel(cs, cs.levels[::3], inline=True, fontsize=8)
ax2.plot(float(x0_3d), float(y0_3d), 'ro', markersize=10)
ax2.grid(True, alpha=0.3)
ax2.set_xlabel('x')
ax2.set_ylabel('y')
ax2.set_title(f'Упражнение 5: Линии уровня при z = {z0_val:.2f}')
fig.colorbar(cs, ax=ax2, label='u')

# Сечение при y = y0
y0_val = float(y0_3d)
x_vals_3d_y = np.linspace(float(x0_3d)-3, float(x0_3d)+3, 100)
z_vals_3d = np.linspace(float(z0_3d)-3, float(z0_3d)+3, 100)
X_3d_y, Z_3d_y = np.meshgrid(x_vals_3d_y, z_vals_3d)

u_func_fixed_y = lambdify([x3, z3], u_func.subs(y3, y0_val), 'numpy')
U_3d_y = u_func_fixed_y(X_3d_y, Z_3d_y)

ax3 = fig.add_subplot(2, 2, 3, projection='3d')
surf3 = ax3.plot_surface(X_3d_y, Z_3d_y, U_3d_y, cmap=cm.plasma, alpha=0.8)
ax3.scatter(float(x0_3d), float(z0_3d), float(u_func.subs([(x3, x0_3d), (y3, y0_3d), (z3, z0_3d)])), 
            c='r', s=100, marker='o')
ax3.set_xlabel('x')
ax3.set_ylabel('z')
ax3.set_zlabel('u')
ax3.set_title(f'Упражнение 5: Сечение при y = {y0_val:.2f}')
fig.colorbar(surf3, ax=ax3, shrink=0.5, aspect=5)

# Сечение при x = x0
x0_val = float(x0_3d)
y_vals_3d_x = np.linspace(float(y0_3d)-3, float(y0_3d)+3, 100)
z_vals_3d_x = np.linspace(float(z0_3d)-3, float(z0_3d)+3, 100)
Y_3d_x, Z_3d_x = np.meshgrid(y_vals_3d_x, z_vals_3d_x)

u_func_fixed_x = lambdify([y3, z3], u_func.subs(x3, x0_val), 'numpy')
U_3d_x = u_func_fixed_x(Y_3d_x, Z_3d_x)

ax4 = fig.add_subplot(2, 2, 4, projection='3d')
surf4 = ax4.plot_surface(Y_3d_x, Z_3d_x, U_3d_x, cmap=cm.coolwarm, alpha=0.8)
ax4.scatter(float(y0_3d), float(z0_3d), float(u_func.subs([(x3, x0_3d), (y3, y0_3d), (z3, z0_3d)])), 
            c='r', s=100, marker='o')
ax4.set_xlabel('y')
ax4.set_ylabel('z')
ax4.set_zlabel('u')
ax4.set_title(f'Упражнение 5: Сечение при x = {x0_val:.2f}')
fig.colorbar(surf4, ax=ax4, shrink=0.5, aspect=5)

plt.tight_layout()
plt.show()

# Дополнительная визуализация - линии уровня для функции двух переменных
print("\n--- Дополнительная визуализация ---")

plt.figure(figsize=(10, 8))
levels = np.linspace(np.min(Z), np.max(Z), 20)
cs = plt.contour(X, Y, Z, levels=levels, cmap=cm.viridis)
plt.clabel(cs, cs.levels[::2], inline=True, fontsize=10)
plt.plot(float(x0), float(y0), 'ro', markersize=12, label=f'Максимум: ({float(x0):.2f}, {float(y0):.2f})')
plt.grid(True, alpha=0.3)
plt.xlabel('x')
plt.ylabel('y')
plt.title('Упражнение 5 (вар.18): Линии уровня f(x,y) = 8 - 6x + 4y - x² - y²')
plt.colorbar(cs, label='z')
plt.legend()
plt.show()

