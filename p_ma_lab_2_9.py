"""
Практикум 2.9. Условный экстремум функций нескольких переменных
Вариант 18
"""

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from matplotlib import cm
from sympy import symbols, diff, solve, Matrix, sqrt, sin, cos, exp, log, pprint, lambdify, Rational

# Настройка русских шрифтов
plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['axes.unicode_minus'] = False

print("="*60)
print("Практикум 2.9 - Условный экстремум функций нескольких переменных")
print("Вариант 18")
print("="*60)

# Вариант 18
print("\n--- Вариант 18 ---")
print("Функция: f(x,y) = x² + y² - 2x + 3y")
print("Уравнение связи: x² + y² - 2xy - 5 = 0")

# Символьные переменные
x, y, lam = symbols('x y λ')
f = x**2 + y**2 - 2*x + 3*y
phi = x**2 + y**2 - 2*x*y - 5

print(f"\nf(x,y) = {f}")
print(f"φ(x,y) = {phi} = 0")

# Упражнение 1 - Геометрическая иллюстрация
print("\n" + "="*60)
print("--- Упражнение 1 ---")
print("Геометрическая иллюстрация условного экстремума")

# Преобразуем уравнение связи: x² + y² - 2xy - 5 = 0
# (x - y)² = 5
# x - y = ±√5
# y = x ∓ √5

# Параметризация кривой связи
t_vals = np.linspace(-5, 5, 200)
# Первая ветвь: x - y = √5 -> y = x - √5
y1 = t_vals - np.sqrt(5)
# Вторая ветвь: x - y = -√5 -> y = x + √5
y2 = t_vals + np.sqrt(5)

# Создаем поверхность f(x,y)
x_surf = np.linspace(-5, 7, 100)
y_surf = np.linspace(-5, 7, 100)
X_surf, Y_surf = np.meshgrid(x_surf, y_surf)
f_func = lambdify([x, y], f, 'numpy')
Z_surf = f_func(X_surf, Y_surf)

# Значения на кривых связи
Z1 = f_func(t_vals, y1)
Z2 = f_func(t_vals, y2)

# 3D визуализация
fig1 = plt.figure(figsize=(16, 12))

# График 1: Поверхность и кривая связи
ax1 = fig1.add_subplot(2, 2, 1, projection='3d')
surf1 = ax1.plot_surface(X_surf, Y_surf, Z_surf, cmap=cm.viridis, alpha=0.6)
ax1.plot(t_vals, y1, Z1, 'r-', linewidth=2, label='x - y = √5')
ax1.plot(t_vals, y2, Z2, 'b-', linewidth=2, label='x - y = -√5')
ax1.set_xlabel('x')
ax1.set_ylabel('y')
ax1.set_zlabel('z')
ax1.set_title('Упражнение 1: Поверхность f(x,y) и кривые связи')
ax1.legend()
fig1.colorbar(surf1, ax=ax1, shrink=0.5, aspect=5)

# График 2: Линии уровня и кривая связи
ax2 = fig1.add_subplot(2, 2, 2)
cs = ax2.contour(X_surf, Y_surf, Z_surf, levels=30, cmap=cm.viridis)
ax2.clabel(cs, cs.levels[::3], inline=True, fontsize=8)
ax2.plot(t_vals, y1, 'r-', linewidth=2, label='x - y = √5')
ax2.plot(t_vals, y2, 'b-', linewidth=2, label='x - y = -√5')
ax2.grid(True, alpha=0.3)
ax2.set_xlabel('x')
ax2.set_ylabel('y')
ax2.set_title('Упражнение 1: Линии уровня f(x,y) и кривые связи')
ax2.legend()
fig1.colorbar(cs, ax=ax2, label='z')

# График 3: Значения функции на кривой связи (первая ветвь)
ax3 = fig1.add_subplot(2, 2, 3)
ax3.plot(t_vals, Z1, 'r-', linewidth=2)
ax3.grid(True, alpha=0.3)
ax3.set_xlabel('x')
ax3.set_ylabel('z')
ax3.set_title('Упражнение 1: f(x,y) на кривой x - y = √5')

# График 4: Значения функции на кривой связи (вторая ветвь)
ax4 = fig1.add_subplot(2, 2, 4)
ax4.plot(t_vals, Z2, 'b-', linewidth=2)
ax4.grid(True, alpha=0.3)
ax4.set_xlabel('x')
ax4.set_ylabel('z')
ax4.set_title('Упражнение 1: f(x,y) на кривой x - y = -√5')

plt.tight_layout()
plt.show()

# Упражнение 2 - Прямой метод
print("\n" + "="*60)
print("--- Упражнение 2 ---")
print("Прямой метод отыскания точек условного экстремума")

# Из уравнения связи: (x - y)² = 5 -> x - y = ±√5
# Выразим y через x: y = x ∓ √5

print("Из уравнения связи: x² + y² - 2xy - 5 = 0")
print("(x - y)² = 5")
print("x - y = ±√5")
print("y = x ∓ √5")

# Подставляем в функцию
print("\nПодстановка в f(x,y):")

# Первая ветвь: y = x - √5
print("\n1) y = x - √5")
f1 = f.subs(y, x - sqrt(5))
print(f"   f₁(x) = {f1}")
f1_simplified = f1.simplify()
print(f"   Упрощенно: f₁(x) = {f1_simplified}")

# Вторая ветвь: y = x + √5
print("\n2) y = x + √5")
f2 = f.subs(y, x + sqrt(5))
print(f"   f₂(x) = {f2}")
f2_simplified = f2.simplify()
print(f"   Упрощенно: f₂(x) = {f2_simplified}")

# Находим производные и экстремумы
print("\nНахождение экстремумов f₁(x):")
df1_dx = diff(f1_simplified, x)
print(f"f₁'(x) = {df1_dx}")
x1_crit = solve(df1_dx, x)
print(f"Критические точки: x = {x1_crit}")

print("\nНахождение экстремумов f₂(x):")
df2_dx = diff(f2_simplified, x)
print(f"f₂'(x) = {df2_dx}")
x2_crit = solve(df2_dx, x)
print(f"Критические точки: x = {x2_crit}")

# Вычисляем значения
print("\nЗначения в критических точках:")
for x_val in x1_crit:
    y_val = x_val - sqrt(5)
    f_val = f.subs([(x, x_val), (y, y_val)])
    print(f"Точка ({x_val}, {y_val}): f = {f_val} = {float(f_val):.8f}")

for x_val in x2_crit:
    y_val = x_val + sqrt(5)
    f_val = f.subs([(x, x_val), (y, y_val)])
    print(f"Точка ({x_val}, {y_val}): f = {f_val} = {float(f_val):.8f}")

# Упражнение 3 - Метод множителей Лагранжа
print("\n" + "="*60)
print("--- Упражнение 3 ---")
print("Метод множителей Лагранжа")

# Функция Лагранжа
L = f + lam * phi
print(f"Функция Лагранжа: L(x,y,λ) = {L}")

# Частные производные
Lx = diff(L, x)
Ly = diff(L, y)
Llam = diff(L, lam)

print(f"\n∂L/∂x = {Lx} = 0")
print(f"∂L/∂y = {Ly} = 0")
print(f"∂L/∂λ = {Llam} = 0")

# Решение системы
system = [Lx, Ly, Llam]
solutions = solve(system, (x, y, lam))
print(f"\nСтационарные точки функции Лагранжа:")
for sol in solutions:
    print(f"x = {sol[0]}, y = {sol[1]}, λ = {sol[2]}")

# Вычисляем значения функции в найденных точках
print(f"\nЗначения функции f(x,y) в стационарных точках:")
for sol in solutions:
    f_val = f.subs([(x, sol[0]), (y, sol[1])])
    print(f"f({sol[0]}, {sol[1]}) = {f_val} = {float(f_val):.8f}")

# Упражнение 4 - Достаточное условие
print("\n" + "="*60)
print("--- Упражнение 4 ---")
print("Проверка достаточного условия условного экстремума")

for sol in solutions:
    x0_val = sol[0]
    y0_val = sol[1]
    lam0_val = sol[2]
    
    print(f"\nДля точки ({x0_val}, {y0_val}), λ = {lam0_val}:")
    
    # Частные производные φ
    phi_x = diff(phi, x)
    phi_y = diff(phi, y)
    
    # Вторые производные L
    Lxx = diff(L, x, 2)
    Lyy = diff(L, y, 2)
    Lxy = diff(L, x, y)
    
    # Подстановка значений
    phi_x0 = phi_x.subs([(x, x0_val), (y, y0_val)])
    phi_y0 = phi_y.subs([(x, x0_val), (y, y0_val)])
    Lxx0 = Lxx.subs([(x, x0_val), (y, y0_val), (lam, lam0_val)])
    Lyy0 = Lyy.subs([(x, x0_val), (y, y0_val), (lam, lam0_val)])
    Lxy0 = Lxy.subs([(x, x0_val), (y, y0_val), (lam, lam0_val)])
    
    print(f"φ'_x = {phi_x0}, φ'_y = {phi_y0}")
    print(f"L''_xx = {Lxx0}, L''_yy = {Lyy0}, L''_xy = {Lxy0}")
    
    # Определитель Δ
    Delta = -Matrix([[0, phi_x0, phi_y0],
                     [phi_x0, Lxx0, Lxy0],
                     [phi_y0, Lxy0, Lyy0]]).det()
    
    print(f"\nОпределитель Δ = {Delta}")
    
    # Упрощаем выражение
    Delta_simplified = Delta.simplify()
    print(f"Упрощенно: Δ = {Delta_simplified}")
    
    if Delta_simplified < 0:
        print("Δ < 0 → Точка является точкой УСЛОВНОГО МАКСИМУМА")
    elif Delta_simplified > 0:
        print("Δ > 0 → Точка является точкой УСЛОВНОГО МИНИМУМА")
    else:
        print("Δ = 0 → Требуется дополнительное исследование")

# Дополнительная визуализация условного экстремума
print("\n--- Дополнительная визуализация условного экстремума ---")

# Создаем новую фигуру для дополнительной визуализации
fig2 = plt.figure(figsize=(14, 10))

# Линии уровня
ax2_1 = fig2.add_subplot(2, 2, 1)
cs = ax2_1.contour(X_surf, Y_surf, Z_surf, levels=40, cmap=cm.viridis)
ax2_1.clabel(cs, cs.levels[::4], inline=True, fontsize=8)
ax2_1.plot(t_vals, y1, 'r-', linewidth=2, label='x - y = √5')
ax2_1.plot(t_vals, y2, 'b-', linewidth=2, label='x - y = -√5')

# Наносим точки экстремума
for sol in solutions:
    x_pt = float(sol[0])
    y_pt = float(sol[1])
    ax2_1.plot(x_pt, y_pt, 'yo', markersize=10, markeredgecolor='black', 
             label=f'({x_pt:.2f}, {y_pt:.2f})' if len(solutions) <= 4 else "")
ax2_1.grid(True, alpha=0.3)
ax2_1.set_xlabel('x')
ax2_1.set_ylabel('y')
ax2_1.set_title('Упражнение 4: Точки условного экстремума на линиях уровня')
ax2_1.legend()

# График значений на кривых связи с отмеченными экстремумами
ax2_2 = fig2.add_subplot(2, 2, 2)
ax2_2.plot(t_vals, Z1, 'r-', linewidth=2, label='x - y = √5')
ax2_2.plot(t_vals, Z2, 'b-', linewidth=2, label='x - y = -√5')
for sol in solutions:
    x_pt = float(sol[0])
    f_pt = float(f.subs([(x, x_pt), (y, y_pt)]))
    # Определяем, на какой ветви находится точка
    y_pt = float(sol[1])
    if abs(y_pt - (x_pt - np.sqrt(5))) < 0.01:
        ax2_2.plot(x_pt, f_pt, 'ro', markersize=10, markeredgecolor='black')
    else:
        ax2_2.plot(x_pt, f_pt, 'bo', markersize=10, markeredgecolor='black')
ax2_2.grid(True, alpha=0.3)
ax2_2.set_xlabel('x')
ax2_2.set_ylabel('z')
ax2_2.set_title('Упражнение 4: Экстремумы на кривых связи')
ax2_2.legend()

# 3D визуализация с точками экстремума (отдельная фигура)
fig3 = plt.figure(figsize=(10, 8))
ax3_1 = fig3.add_subplot(111, projection='3d')
surf3 = ax3_1.plot_surface(X_surf, Y_surf, Z_surf, cmap=cm.viridis, alpha=0.6)
ax3_1.plot(t_vals, y1, Z1, 'r-', linewidth=2, label='x - y = √5')
ax3_1.plot(t_vals, y2, Z2, 'b-', linewidth=2, label='x - y = -√5')
for sol in solutions:
    x_pt = float(sol[0])
    y_pt = float(sol[1])
    f_pt = float(f.subs([(x, x_pt), (y, y_pt)]))
    ax3_1.scatter(x_pt, y_pt, f_pt, c='yellow', s=100, marker='o', edgecolors='black')
ax3_1.set_xlabel('x')
ax3_1.set_ylabel('y')
ax3_1.set_zlabel('z')
ax3_1.set_title('Упражнение 4: Точки условного экстремума на поверхности')
ax3_1.legend()
fig3.colorbar(surf3, ax=ax3_1, shrink=0.5, aspect=5)

# Сравнение прямой и косвенной подстановки
ax2_4 = fig2.add_subplot(2, 2, 4)
ax2_4.axis('off')
ax2_4.text(0.1, 0.9, "Сравнение методов:", fontsize=12, weight='bold')
ax2_4.text(0.1, 0.75, "Прямой метод (подстановка):", fontsize=10)
y1_text = f"y = x - √5 → f₁(x) = {f1_simplified}"
y2_text = f"y = x + √5 → f₂(x) = {f2_simplified}"
ax2_4.text(0.1, 0.65, y1_text[:60] + ("..." if len(y1_text) > 60 else ""), fontsize=8)
ax2_4.text(0.1, 0.55, y2_text[:60] + ("..." if len(y2_text) > 60 else ""), fontsize=8)

ax2_4.text(0.1, 0.4, "Метод множителей Лагранжа:", fontsize=10)
ax2_4.text(0.1, 0.3, "L(x,y,λ) = f(x,y) + λ·φ(x,y)", fontsize=9)

ax2_4.text(0.1, 0.15, "Результаты совпадают:", fontsize=10, weight='bold')
points_str = ", ".join([f"({float(sol[0]):.2f}, {float(sol[1]):.2f})" for sol in solutions])
ax2_4.text(0.1, 0.05, f"Точки экстремума: {points_str}", fontsize=8)

ax2_4.set_title("Упражнение 4: Сравнение методов")

plt.tight_layout()
plt.show()

# Самостоятельная работа
print("\n" + "="*60)
print("Самостоятельная работа")
print("="*60)

print("\n--- Упражнение 1С ---")
print("Функция: z = x² + 12xy + 2y²")
print("Уравнение связи: 4x² + y² = 25")

f_self = x**2 + 12*x*y + 2*y**2
phi_self = 4*x**2 + y**2 - 25

print(f"f(x,y) = {f_self}")
print(f"φ(x,y) = {phi_self} = 0")

# Метод множителей Лагранжа
L_self = f_self + lam * phi_self
print(f"\nФункция Лагранжа: L = {L_self}")

Lx_self = diff(L_self, x)
Ly_self = diff(L_self, y)
Llam_self = diff(L_self, lam)

print(f"∂L/∂x = {Lx_self} = 0")
print(f"∂L/∂y = {Ly_self} = 0")
print(f"∂L/∂λ = {Llam_self} = 0")

system_self = [Lx_self, Ly_self, Llam_self]
solutions_self = solve(system_self, (x, y, lam))

print(f"\nСтационарные точки:")
for sol in solutions_self:
    f_val = f_self.subs([(x, sol[0]), (y, sol[1])])
    print(f"x = {sol[0]}, y = {sol[1]}, λ = {sol[2]}, f = {f_val} = {float(f_val):.8f}")

# Визуализация самостоятельной работы
print("\n--- Визуализация самостоятельной работы ---")

# Параметризация эллипса: 4x² + y² = 25
t_self = np.linspace(0, 2*np.pi, 200)
x_ellipse = (5/2) * np.cos(t_self)
y_ellipse = 5 * np.sin(t_self)

x_surf_self = np.linspace(-4, 4, 100)
y_surf_self = np.linspace(-6, 6, 100)
X_self, Y_self = np.meshgrid(x_surf_self, y_surf_self)
f_self_func = lambdify([x, y], f_self, 'numpy')
Z_self = f_self_func(X_self, Y_self)
Z_ellipse = f_self_func(x_ellipse, y_ellipse)

fig4 = plt.figure(figsize=(15, 10))

ax4_1 = fig4.add_subplot(2, 2, 1, projection='3d')
surf4 = ax4_1.plot_surface(X_self, Y_self, Z_self, cmap=cm.viridis, alpha=0.6)
ax4_1.plot(x_ellipse, y_ellipse, Z_ellipse, 'r-', linewidth=2, label='4x² + y² = 25')
for sol in solutions_self:
    x_pt = float(sol[0])
    y_pt = float(sol[1])
    f_pt = float(f_self.subs([(x, x_pt), (y, y_pt)]))
    ax4_1.scatter(x_pt, y_pt, f_pt, c='yellow', s=100, marker='o', edgecolors='black')
ax4_1.set_xlabel('x')
ax4_1.set_ylabel('y')
ax4_1.set_zlabel('z')
ax4_1.set_title('Упражнение 1С: Поверхность и кривая связи')
ax4_1.legend()
fig4.colorbar(surf4, ax=ax4_1, shrink=0.5, aspect=5)

ax4_2 = fig4.add_subplot(2, 2, 2)
cs = ax4_2.contour(X_self, Y_self, Z_self, levels=40, cmap=cm.viridis)
ax4_2.clabel(cs, cs.levels[::4], inline=True, fontsize=8)
ax4_2.plot(x_ellipse, y_ellipse, 'r-', linewidth=2, label='4x² + y² = 25')
for sol in solutions_self:
    ax4_2.plot(float(sol[0]), float(sol[1]), 'yo', markersize=10, markeredgecolor='black')
ax4_2.grid(True, alpha=0.3)
ax4_2.set_xlabel('x')
ax4_2.set_ylabel('y')
ax4_2.set_title('Упражнение 1С: Линии уровня и кривая связи')
ax4_2.legend()
fig4.colorbar(cs, ax=ax4_2, label='z')

ax4_3 = fig4.add_subplot(2, 2, 3)
ax4_3.plot(t_self, Z_ellipse, 'r-', linewidth=2)
for sol in solutions_self:
    x_pt = float(sol[0])
    y_pt = float(sol[1])
    f_pt = float(f_self.subs([(x, x_pt), (y, y_pt)]))
    # Находим параметр t для точки
    if x_pt != 0:
        t_pt = np.arctan2(y_pt, 2*x_pt)
    else:
        t_pt = np.pi/2 if y_pt > 0 else -np.pi/2
    if t_pt < 0:
        t_pt += 2*np.pi
    ax4_3.plot(t_pt, f_pt, 'ro', markersize=10, markeredgecolor='black')
ax4_3.grid(True, alpha=0.3)
ax4_3.set_xlabel('t (параметр)')
ax4_3.set_ylabel('z')
ax4_3.set_title('Упражнение 1С: f(x,y) на кривой связи')

plt.tight_layout()
plt.show()
