"""
Практикум 2.6. Функции двух переменных. Графики и линии уровня
Вариант 18
"""

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from matplotlib import cm
from sympy import Symbol, sqrt, log, ln, sin, cos, exp, lambdify, symbols

# Настройка русских шрифтов
plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['axes.unicode_minus'] = False

print("="*60)
print("Практикум 2.6 - Функции двух переменных")
print("Вариант 18")
print("="*60)

# Упражнение 1
print("\n--- Упражнение 1 ---")
print("Построение области определения функции f(x,y) = √(y+1-x²) · √(1+x²-y)")

def domain_func(x, y):
    """Функция, определяющая область определения"""
    val1 = y + 1 - x**2
    val2 = 1 + x**2 - y
    if val1 >= 0 and val2 >= 0:
        return 1
    return 0

# Создаем сетку для области определения
x_vals = np.linspace(-2.5, 2.5, 250)
y_vals = np.linspace(-1.5, 2.5, 250)
X, Y = np.meshgrid(x_vals, y_vals)

# Вычисляем область определения
Z_domain = np.zeros_like(X)
for i in range(len(x_vals)):
    for j in range(len(y_vals)):
        Z_domain[j, i] = domain_func(x_vals[i], y_vals[j])

plt.figure(figsize=(10, 8))
# Используем imshow для отображения бинарной области
plt.imshow(Z_domain, extent=[x_vals.min(), x_vals.max(), y_vals.min(), y_vals.max()], 
           origin='lower', alpha=0.5, cmap='Blues')
plt.contour(X, Y, Z_domain, levels=[0.5], colors=['blue'], linewidths=2)
plt.grid(True, alpha=0.3)
plt.xlabel('x')
plt.ylabel('y')
plt.title('Упражнение 1: Область определения f(x,y) = √(y+1-x²) · √(1+x²-y)')
plt.text(0.02, 0.98, '(y+1-x²) ≥ 0 и (1+x²-y) ≥ 0', transform=plt.gca().transAxes, 
         fontsize=10, verticalalignment='top', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
plt.show()

# Упражнение 2 (из самостоятельной работы)
print("\n--- Упражнение 2С ---")
print("a) f(x,y) = ln(1-x²-y²)·ln y")

def domain_ln1(x, y):
    """Область определения для ln(1-x²-y²)·ln y"""
    if y > 0 and 1 - x**2 - y**2 > 0:
        return 1
    return 0

x_vals1 = np.linspace(-1.5, 1.5, 250)
y_vals1 = np.linspace(0.01, 1.5, 250)
X1, Y1 = np.meshgrid(x_vals1, y_vals1)

Z1 = np.zeros_like(X1)
for i in range(len(x_vals1)):
    for j in range(len(y_vals1)):
        Z1[j, i] = domain_ln1(x_vals1[i], y_vals1[j])

plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.imshow(Z1, extent=[x_vals1.min(), x_vals1.max(), y_vals1.min(), y_vals1.max()], 
           origin='lower', alpha=0.5, cmap='Blues')
plt.contour(X1, Y1, Z1, levels=[0.5], colors=['blue'], linewidths=2)
plt.grid(True, alpha=0.3)
plt.xlabel('x')
plt.ylabel('y')
plt.title('Упражнение 2С(а): Область определения\nf(x,y) = ln(1-x²-y²)·ln y')
plt.text(0.02, 0.98, 'Условия: y > 0, 1-x²-y² > 0', transform=plt.gca().transAxes, 
         fontsize=9, verticalalignment='top', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

print("b) f(x,y) = √((4-x²-y²)/(x²+y²-1))")

def domain_sqrt2(x, y):
    """Область определения для √((4-x²-y²)/(x²+y²-1))"""
    r2 = x**2 + y**2
    val = (4 - r2) / (r2 - 1)
    if r2 > 1 and r2 < 4 and val >= 0:
        return 1
    return 0

x_vals2 = np.linspace(-2.2, 2.2, 250)
y_vals2 = np.linspace(-2.2, 2.2, 250)
X2, Y2 = np.meshgrid(x_vals2, y_vals2)

Z2 = np.zeros_like(X2)
for i in range(len(x_vals2)):
    for j in range(len(y_vals2)):
        Z2[j, i] = domain_sqrt2(x_vals2[i], y_vals2[j])

plt.subplot(1, 2, 2)
plt.imshow(Z2, extent=[x_vals2.min(), x_vals2.max(), y_vals2.min(), y_vals2.max()], 
           origin='lower', alpha=0.5, cmap='Blues')
plt.contour(X2, Y2, Z2, levels=[0.5], colors=['blue'], linewidths=2)
plt.grid(True, alpha=0.3)
plt.xlabel('x')
plt.ylabel('y')
plt.title('Упражнение 2С(б): Область определения\nf(x,y) = √((4-x²-y²)/(x²+y²-1))')
plt.text(0.02, 0.98, 'Условия: x²+y² > 1, x²+y² < 4', transform=plt.gca().transAxes, 
         fontsize=9, verticalalignment='top', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

plt.tight_layout()
plt.show()

# Упражнение 3
print("\n--- Упражнение 3 ---")
print("Построение поверхности z = 1/x + 1/y, x,y ∈ [0.1, 2]")

def f_surface(x, y):
    """Функция z = 1/x + 1/y"""
    return 1/x + 1/y

x_vals3 = np.linspace(0.1, 2, 100)
y_vals3 = np.linspace(0.1, 2, 100)
X3, Y3 = np.meshgrid(x_vals3, y_vals3)
Z3 = f_surface(X3, Y3)

fig = plt.figure(figsize=(16, 12))

# График 1: Каркасная поверхность
ax1 = fig.add_subplot(2, 2, 1, projection='3d')
surf1 = ax1.plot_wireframe(X3, Y3, Z3, rstride=2, cstride=2, color='blue', alpha=0.6)
ax1.set_xlabel('x')
ax1.set_ylabel('y')
ax1.set_zlabel('z')
ax1.set_title('Упражнение 3: Каркасная поверхность z = 1/x + 1/y')

# График 2: Залитая цветом поверхность
ax2 = fig.add_subplot(2, 2, 2, projection='3d')
surf2 = ax2.plot_surface(X3, Y3, Z3, cmap=cm.plasma, alpha=0.9)
ax2.set_xlabel('x')
ax2.set_ylabel('y')
ax2.set_zlabel('z')
ax2.set_title('Упражнение 3: Залитая поверхность z = 1/x + 1/y')
fig.colorbar(surf2, ax=ax2, shrink=0.5, aspect=5, label='z')

# График 3: Линии уровня в 3D
ax3 = fig.add_subplot(2, 2, 3, projection='3d')
ax3.contour(X3, Y3, Z3, cmap=cm.coolwarm, levels=20)
ax3.set_xlabel('x')
ax3.set_ylabel('y')
ax3.set_zlabel('z')
ax3.set_title('Упражнение 3: Линии уровня (3D)')

# График 4: Плоские линии уровня
ax4 = fig.add_subplot(2, 2, 4)
cs = ax4.contour(X3, Y3, Z3, levels=np.linspace(Z3.min(), Z3.max(), 20), cmap=cm.viridis)
ax4.clabel(cs, cs.levels, inline=True, fontsize=8, fmt='%.1f')
ax4.grid(True, alpha=0.3)
ax4.set_xlabel('x')
ax4.set_ylabel('y')
ax4.set_title('Упражнение 3: Линии уровня z = 1/x + 1/y')
fig.colorbar(cs, ax=ax4, label='z')

plt.tight_layout()
plt.show()

# Упражнение 4
print("\n--- Упражнение 4 ---")
print("Построение линий уровня с заливкой")

plt.figure(figsize=(14, 6))

# Линии уровня с заливкой
plt.subplot(1, 2, 1)
csf = plt.contourf(X3, Y3, Z3, levels=np.linspace(Z3.min(), Z3.max(), 20), cmap=cm.plasma)
plt.colorbar(csf, label='z')
plt.grid(True, alpha=0.3)
plt.xlabel('x')
plt.ylabel('y')
plt.title('Упражнение 4: Линии уровня с заливкой\nz = 1/x + 1/y')

# Линии уровня без заливки
plt.subplot(1, 2, 2)
cs = plt.contour(X3, Y3, Z3, levels=np.linspace(Z3.min(), Z3.max(), 15), cmap=cm.viridis)
plt.clabel(cs, cs.levels, inline=True, fontsize=8, fmt='%.1f')
plt.colorbar(cs, label='z')
plt.grid(True, alpha=0.3)
plt.xlabel('x')
plt.ylabel('y')
plt.title('Упражнение 4: Линии уровня без заливки\nz = 1/x + 1/y')

plt.tight_layout()
plt.show()

# Упражнение 5
print("\n--- Упражнение 5 ---")
print("Построение плоских линий уровня с нанесением значений")

plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
levels = np.arange(2, 12, 0.5)
cs_lev = plt.contour(X3, Y3, Z3, levels=levels, cmap=cm.viridis)
plt.clabel(cs_lev, cs_lev.levels, inline=True, fontsize=8, fmt='%.1f')
plt.grid(True, alpha=0.3)
plt.xlabel('x')
plt.ylabel('y')
plt.title('Упражнение 5: Линии уровня с шагом 0.5\nz = 1/x + 1/y')
plt.colorbar(cs_lev, label='z')

plt.subplot(1, 2, 2)
levels_small = np.arange(2, 12, 0.2)
cs_small = plt.contour(X3, Y3, Z3, levels=levels_small, cmap=cm.plasma, linewidths=0.8)
plt.clabel(cs_small, cs_small.levels[::2], inline=True, fontsize=6, fmt='%.1f')
plt.grid(True, alpha=0.3)
plt.xlabel('x')
plt.ylabel('y')
plt.title('Упражнение 5: Линии уровня с шагом 0.2 (детально)')
plt.colorbar(cs_small, label='z')

plt.tight_layout()
plt.show()

# Упражнение 6
print("\n--- Упражнение 6 ---")
print("Построение поверхности с линиями уровня в разных проекциях")

fig = plt.figure(figsize=(18, 12))

# Верхний ряд: поверхность с проекциями линий уровня
ax1 = fig.add_subplot(2, 3, 1, projection='3d')
surf = ax1.plot_surface(X3, Y3, Z3, cmap=cm.viridis, alpha=0.6)
ax1.contour(X3, Y3, Z3, zdir='z', offset=Z3.min()-1, cmap='coolwarm', levels=15)
ax1.set_xlabel('x')
ax1.set_ylabel('y')
ax1.set_zlabel('z')
ax1.set_title('Упражнение 6: Проекция на z=min-1')

ax2 = fig.add_subplot(2, 3, 2, projection='3d')
surf = ax2.plot_surface(X3, Y3, Z3, cmap=cm.plasma, alpha=0.6)
ax2.contour(X3, Y3, Z3, zdir='x', offset=0.1, cmap='coolwarm', levels=15)
ax2.set_xlabel('x')
ax2.set_ylabel('y')
ax2.set_zlabel('z')
ax2.set_title('Упражнение 6: Проекция на x=0.1')

ax3 = fig.add_subplot(2, 3, 3, projection='3d')
surf = ax3.plot_surface(X3, Y3, Z3, cmap=cm.inferno, alpha=0.6)
ax3.contour(X3, Y3, Z3, zdir='y', offset=0.1, cmap='coolwarm', levels=15)
ax3.set_xlabel('x')
ax3.set_ylabel('y')
ax3.set_zlabel('z')
ax3.set_title('Упражнение 6: Проекция на y=0.1')

# Нижний ряд: только линии уровня в разных проекциях
ax4 = fig.add_subplot(2, 3, 4, projection='3d')
ax4.contour(X3, Y3, Z3, zdir='z', offset=Z3.min()-1, cmap='coolwarm', levels=15)
ax4.set_xlabel('x')
ax4.set_ylabel('y')
ax4.set_zlabel('z')
ax4.set_title('Упражнение 6: Только проекция на z')

ax5 = fig.add_subplot(2, 3, 5, projection='3d')
ax5.contour(X3, Y3, Z3, zdir='x', offset=0.1, cmap='coolwarm', levels=15)
ax5.set_xlabel('x')
ax5.set_ylabel('y')
ax5.set_zlabel('z')
ax5.set_title('Упражнение 6: Только проекция на x')

ax6 = fig.add_subplot(2, 3, 6, projection='3d')
ax6.contour(X3, Y3, Z3, zdir='y', offset=0.1, cmap='coolwarm', levels=15)
ax6.set_xlabel('x')
ax6.set_ylabel('y')
ax6.set_zlabel('z')
ax6.set_title('Упражнение 6: Только проекция на y')

plt.tight_layout()
plt.show()

# Упражнение 7 - построение параметрически заданной кривой (Вариант 18)
print("\n--- Упражнение 7 (Вариант 18) ---")
print("Параметрическая кривая:")
print("x = t², y = cos t, z = 2e^(-|t|), t ∈ [-4π, 4π]")

t_vals = np.linspace(-4*np.pi, 4*np.pi, 500)
x_curve = t_vals**2
y_curve = np.cos(t_vals)
z_curve = 2 * np.exp(-np.abs(t_vals))

plt.figure(figsize=(12, 8))

# 3D график кривой
ax1 = plt.subplot(2, 2, 1, projection='3d')
ax1.plot(x_curve, y_curve, z_curve, 'r-', linewidth=2)
ax1.scatter(x_curve[0], y_curve[0], z_curve[0], c='g', s=50, label='Начало (t=-4π)')
ax1.scatter(x_curve[-1], y_curve[-1], z_curve[-1], c='b', s=50, label='Конец (t=4π)')
ax1.set_xlabel('x')
ax1.set_ylabel('y')
ax1.set_zlabel('z')
ax1.set_title('Упражнение 7 (вар.18): Пространственная кривая')
ax1.legend()

# Проекции
ax2 = plt.subplot(2, 2, 2)
ax2.plot(t_vals, x_curve, 'b-', linewidth=1.5)
ax2.grid(True, alpha=0.3)
ax2.set_xlabel('t')
ax2.set_ylabel('x')
ax2.set_title('Упражнение 7: x(t) = t²')

ax3 = plt.subplot(2, 2, 3)
ax3.plot(t_vals, y_curve, 'g-', linewidth=1.5)
ax3.grid(True, alpha=0.3)
ax3.set_xlabel('t')
ax3.set_ylabel('y')
ax3.set_title('Упражнение 7: y(t) = cos t')

ax4 = plt.subplot(2, 2, 4)
ax4.plot(t_vals, z_curve, 'r-', linewidth=1.5)
ax4.grid(True, alpha=0.3)
ax4.set_xlabel('t')
ax4.set_ylabel('z')
ax4.set_title('Упражнение 7: z(t) = 2e^(-|t|)')

plt.tight_layout()
plt.show()

# Упражнение 8 - параметрическая поверхность (Вариант 18)
print("\n--- Упражнение 8 (Вариант 18) ---")
print("Параметрическая поверхность:")
print("x = sin u · cos v, y = sin u · sin v, z = cos u, u∈[0,π], v∈[0,2π]")
print("(Это сфера единичного радиуса)")

u = np.linspace(0, np.pi, 60)
v = np.linspace(0, 2*np.pi, 60)
U, V = np.meshgrid(u, v)

X_sphere = np.sin(U) * np.cos(V)
Y_sphere = np.sin(U) * np.sin(V)
Z_sphere = np.cos(U)

fig = plt.figure(figsize=(16, 8))

# Прозрачная каркасная поверхность
ax1 = fig.add_subplot(1, 2, 1, projection='3d')
ax1.plot_wireframe(X_sphere, Y_sphere, Z_sphere, rstride=2, cstride=2, color='blue', alpha=0.5)
ax1.set_xlabel('x')
ax1.set_ylabel('y')
ax1.set_zlabel('z')
ax1.set_title('Упражнение 8 (вар.18): Сфера (каркас)\nx = sin u·cos v, y = sin u·sin v, z = cos u')
ax1.set_box_aspect([1,1,1])

# Залитая поверхность
ax2 = fig.add_subplot(1, 2, 2, projection='3d')
surf = ax2.plot_surface(X_sphere, Y_sphere, Z_sphere, cmap=cm.viridis, alpha=0.8)
ax2.set_xlabel('x')
ax2.set_ylabel('y')
ax2.set_zlabel('z')
ax2.set_title('Упражнение 8 (вар.18): Сфера (залитая)')
fig.colorbar(surf, ax=ax2, shrink=0.5, aspect=5, label='z')

plt.tight_layout()
plt.show()

# Самостоятельная работа: Упражнение 2С и 3С
print("\n" + "="*60)
print("Самостоятельная работа")
print("="*60)

print("\n--- Упражнение 2С(а) ---")
print("z = cos(xy), x,y ∈ [-2π, 2π]")

x_vals_cos = np.linspace(-2*np.pi, 2*np.pi, 100)
y_vals_cos = np.linspace(-2*np.pi, 2*np.pi, 100)
X_cos, Y_cos = np.meshgrid(x_vals_cos, y_vals_cos)
Z_cos = np.cos(X_cos * Y_cos)

fig = plt.figure(figsize=(16, 8))

ax1 = fig.add_subplot(1, 2, 1, projection='3d')
surf1 = ax1.plot_surface(X_cos, Y_cos, Z_cos, cmap=cm.coolwarm, alpha=0.8)
ax1.set_xlabel('x')
ax1.set_ylabel('y')
ax1.set_zlabel('z')
ax1.set_title('Самостоятельная работа: z = cos(xy)')
fig.colorbar(surf1, ax=ax1, shrink=0.5, aspect=5)

ax2 = fig.add_subplot(1, 2, 2)
cs2 = ax2.contourf(X_cos, Y_cos, Z_cos, levels=50, cmap=cm.coolwarm)
plt.colorbar(cs2, label='z')
ax2.grid(True, alpha=0.3)
ax2.set_xlabel('x')
ax2.set_ylabel('y')
ax2.set_title('Самостоятельная работа: Линии уровня z = cos(xy)')

plt.tight_layout()
plt.show()

print("\n--- Упражнение 2С(б) ---")
print("z = 1/(sin x · sin y), x,y ∈ [-2π, 2π] (с учетом области определения)")

def f_sincos(x, y):
    """Функция 1/(sin x · sin y)"""
    if abs(np.sin(x)) > 1e-6 and abs(np.sin(y)) > 1e-6:
        return 1/(np.sin(x) * np.sin(y))
    return np.nan

X_sincos = np.linspace(-2*np.pi, 2*np.pi, 150)
Y_sincos = np.linspace(-2*np.pi, 2*np.pi, 150)
X_sc, Y_sc = np.meshgrid(X_sincos, Y_sincos)
Z_sc = np.zeros_like(X_sc)
for i in range(len(X_sincos)):
    for j in range(len(Y_sincos)):
        Z_sc[j, i] = f_sincos(X_sincos[i], Y_sincos[j])

# Ограничиваем значения для лучшей визуализации
Z_sc_plot = np.clip(Z_sc, -5, 5)

fig = plt.figure(figsize=(16, 8))

ax1 = fig.add_subplot(1, 2, 1, projection='3d')
surf1 = ax1.plot_surface(X_sc, Y_sc, Z_sc_plot, cmap=cm.viridis, alpha=0.8)
ax1.set_xlabel('x')
ax1.set_ylabel('y')
ax1.set_zlabel('z')
ax1.set_title('Самостоятельная работа: z = 1/(sin x · sin y)')
fig.colorbar(surf1, ax=ax1, shrink=0.5, aspect=5)

ax2 = fig.add_subplot(1, 2, 2)
cs2 = ax2.contourf(X_sc, Y_sc, Z_sc_plot, levels=50, cmap=cm.viridis)
plt.colorbar(cs2, label='z')
ax2.grid(True, alpha=0.3)
ax2.set_xlabel('x')
ax2.set_ylabel('y')
ax2.set_title('Самостоятельная работа: Линии уровня z = 1/(sin x · sin y)')

plt.tight_layout()
plt.show()