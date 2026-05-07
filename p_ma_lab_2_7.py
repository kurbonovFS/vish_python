"""
Практикум 2.7. Дифференцирование функций многих переменных. Формула Тейлора
Вариант 18
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib import cm
from sympy import Symbol, symbols, diff, cos, sin, exp, log, sqrt, Matrix, pprint, simplify, Rational, lambdify

# Настройка русских шрифтов
plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['axes.unicode_minus'] = False

print("="*60)
print("Практикум 2.7 - Дифференцирование функций многих переменных")
print("Вариант 18")
print("="*60)

# Упражнение 1
print("\n--- Упражнение 1 ---")

# Символьные переменные
x, y, z = symbols('x y z')

# a) Частные производные функции z = cos(3x + 2y)
print("а) Частные производные функции z = cos(3x + 2y)")

z_func = cos(3*x + 2*y)

print(f"\nИсходная функция: z = {z_func}")

# Частные производные первого порядка
dz_dx = diff(z_func, x)
dz_dy = diff(z_func, y)
print(f"\nЧастные производные первого порядка:")
print(f"∂z/∂x = {dz_dx}")
print(f"∂z/∂y = {dz_dy}")

# Частные производные второго порядка
d2z_dx2 = diff(z_func, x, 2)
d2z_dy2 = diff(z_func, y, 2)
d2z_dxdy = diff(diff(z_func, x), y)
print(f"\nЧастные производные второго порядка:")
print(f"∂²z/∂x² = {d2z_dx2}")
print(f"∂²z/∂y² = {d2z_dy2}")
print(f"∂²z/∂x∂y = {d2z_dxdy}")

# б) Градиент функции f(x,y,z) = x³ + 2y - xz в точке (1,2,-3)
print("\nб) Градиент функции f(x,y,z) = x³ + 2y - xz в точке (1,2,-3)")

f_grad = x**3 + 2*y - x*z
print(f"f(x,y,z) = {f_grad}")

# Вычисляем частные производные
df_dx = diff(f_grad, x)
df_dy = diff(f_grad, y)
df_dz = diff(f_grad, z)
print(f"\nЧастные производные:")
print(f"∂f/∂x = {df_dx}")
print(f"∂f/∂y = {df_dy}")
print(f"∂f/∂z = {df_dz}")

# Значения в точке (1,2,-3)
x0, y0, z0 = 1, 2, -3
grad_f_at_point = [df_dx.subs([(x, x0), (y, y0), (z, z0)]),
                   df_dy.subs([(x, x0), (y, y0), (z, z0)]),
                   df_dz.subs([(x, x0), (y, y0), (z, z0)])]

print(f"\nГрадиент в точке ({x0},{y0},{z0}):")
print(f"∇f = ({grad_f_at_point[0]}, {grad_f_at_point[1]}, {grad_f_at_point[2]})")

# Упражнение 2
print("\n--- Упражнение 2 ---")
print("Якобиан перехода от декартовой системы координат к цилиндрической")

r, phi, z_cyl = symbols('r φ z')
x_cyl = r * cos(phi)
y_cyl = r * sin(phi)
z_cyl_coord = z_cyl

print(f"Формулы перехода:")
print(f"x = {x_cyl}")
print(f"y = {y_cyl}")
print(f"z = {z_cyl_coord}")

# Матрица Якоби
transform = Matrix([x_cyl, y_cyl, z_cyl_coord])
J = Matrix([[diff(transform[0], r), diff(transform[0], phi), diff(transform[0], z_cyl)],
            [diff(transform[1], r), diff(transform[1], phi), diff(transform[1], z_cyl)],
            [diff(transform[2], r), diff(transform[2], phi), diff(transform[2], z_cyl)]])

print(f"\nМатрица Якоби:")
pprint(J)

det_J = J.det()
print(f"\nОпределитель матрицы Якоби (якобиан):")
print(f"det(J) = {det_J}")
print(f"Упрощенно: {simplify(det_J)}")

# Упражнение 3
print("\n--- Упражнение 3 ---")

def first_differential(f, vars, point, dx_vals, dy_vals):
    """
    Вычисляет первый дифференциал функции f(x,y) в точке (x0,y0)
    """
    x0, y0 = point
    x_sym, y_sym = vars
    
    df_dx = diff(f, x_sym)
    df_dy = diff(f, y_sym)
    
    df_dx0 = df_dx.subs([(x_sym, x0), (y_sym, y0)])
    df_dy0 = df_dy.subs([(x_sym, x0), (y_sym, y0)])
    
    dz_sym = df_dx0 * dx_vals[0] + df_dy0 * dx_vals[1]
    dz_num = float(dz_sym.subs([(dx_vals[0], dy_vals[0]), (dx_vals[1], dy_vals[1])]))
    
    return dz_sym, dz_num

print("Функция для вычисления первого дифференциала создана")

# Проверка для z = xy² + 2y - x² в точке (2,-1), dx=0.1, dy=-0.2
print("\nПроверка для z = xy² + 2y - x² в точке (2,-1), dx=0.1, dy=-0.2")

x_sym, y_sym = symbols('x y')
z_test = x_sym * y_sym**2 + 2*y_sym - x_sym**2
dz_sym, dz_num = first_differential(z_test, [x_sym, y_sym], (2, -1), 
                                     [Symbol('dx'), Symbol('dy')], (0.1, -0.2))

print(f"z = {z_test}")
print(f"Первый дифференциал: dz = {dz_sym}")
print(f"Числовое значение: dz = {dz_num}")

# Упражнение 4
print("\n--- Упражнение 4 ---")

def second_differential(f, vars, point, dx_vals, dy_vals):
    """
    Вычисляет второй дифференциал функции f(x,y) в точке (x0,y0)
    """
    x0, y0 = point
    x_sym, y_sym = vars
    
    d2f_dx2 = diff(f, x_sym, 2)
    d2f_dy2 = diff(f, y_sym, 2)
    d2f_dxdy = diff(diff(f, x_sym), y_sym)
    
    d2f_dx20 = d2f_dx2.subs([(x_sym, x0), (y_sym, y0)])
    d2f_dy20 = d2f_dy2.subs([(x_sym, x0), (y_sym, y0)])
    d2f_dxdy0 = d2f_dxdy.subs([(x_sym, x0), (y_sym, y0)])
    
    d2z_sym = (d2f_dx20 * dx_vals[0]**2 + 
               2 * d2f_dxdy0 * dx_vals[0] * dx_vals[1] + 
               d2f_dy20 * dx_vals[1]**2)
    d2z_num = float(d2z_sym.subs([(dx_vals[0], dy_vals[0]), (dx_vals[1], dy_vals[1])]))
    
    return d2z_sym, d2z_num

print("Функция для вычисления второго дифференциала создана")

# Проверка для z = xy² + 2y - x² в точке (2,-1), dx=0.1, dy=-0.2
print("\nПроверка для z = xy² + 2y - x² в точке (2,-1), dx=0.1, dy=-0.2")
d2z_sym, d2z_num = second_differential(z_test, [x_sym, y_sym], (2, -1),
                                        [Symbol('dx'), Symbol('dy')], (0.1, -0.2))

print(f"Второй дифференциал: d²z = {d2z_sym}")
print(f"Числовое значение: d²z = {d2z_num}")

# Упражнение 5 (Вариант 18)
print("\n--- Упражнение 5 (Вариант 18) ---")

# Функция для варианта 18: f(x,y) = e^(x-2y)*(x²+2y²)
print("Функция: f(x,y) = e^(x-2y)·(x²+2y²)")

x_sym18, y_sym18 = symbols('x y')
f18 = exp(x_sym18 - 2*y_sym18) * (x_sym18**2 + 2*y_sym18**2)
print(f"f(x,y) = {f18}")

def taylor_first_order(f, vars, point, dx, dy):
    """Разложение Тейлора до 1-го порядка (касательная плоскость)"""
    x0, y0 = point
    x_sym, y_sym = vars
    
    f0 = f.subs([(x_sym, x0), (y_sym, y0)])
    fx = diff(f, x_sym)
    fy = diff(f, y_sym)
    fx0 = fx.subs([(x_sym, x0), (y_sym, y0)])
    fy0 = fy.subs([(x_sym, x0), (y_sym, y0)])
    
    p1 = f0 + fx0*(x_sym - x0) + fy0*(y_sym - y0)
    p1_val = p1.subs([(x_sym, x0+dx), (y_sym, y0+dy)])
    
    return p1, p1_val

# Параметры для варианта 18
x0_18, y0_18 = -2.8, -2.8
dx_18, dy_18 = 0.2, 0.4

print(f"\nТочка разложения: ({x0_18}, {y0_18})")
print(f"Приращения: Δx = {dx_18}, Δy = {dy_18}")

p1_18, p1_val_18 = taylor_first_order(f18, (x_sym18, y_sym18), (x0_18, y0_18), dx_18, dy_18)

print(f"\nКасательная плоскость (разложение до 1-го порядка):")
print(f"p₁(x,y) = {p1_18}")

# Точное значение
exact_val_18 = f18.subs([(x_sym18, x0_18+dx_18), (y_sym18, y0_18+dy_18)])
print(f"\nПриближенное значение f({x0_18+dx_18},{y0_18+dy_18}): {float(p1_val_18):.8f}")
print(f"Точное значение: {float(exact_val_18):.8f}")
print(f"Абсолютная погрешность: {abs(float(p1_val_18) - float(exact_val_18)):.8f}")

# Упражнение 6
print("\n--- Упражнение 6 ---")

def taylor_second_order(f, vars, point, dx, dy):
    """Разложение Тейлора до 2-го порядка"""
    x0, y0 = point
    x_sym, y_sym = vars
    
    f0 = f.subs([(x_sym, x0), (y_sym, y0)])
    fx = diff(f, x_sym)
    fy = diff(f, y_sym)
    fxx = diff(f, x_sym, 2)
    fyy = diff(f, y_sym, 2)
    fxy = diff(f, x_sym, y_sym)
    
    fx0 = fx.subs([(x_sym, x0), (y_sym, y0)])
    fy0 = fy.subs([(x_sym, x0), (y_sym, y0)])
    fxx0 = fxx.subs([(x_sym, x0), (y_sym, y0)])
    fyy0 = fyy.subs([(x_sym, x0), (y_sym, y0)])
    fxy0 = fxy.subs([(x_sym, x0), (y_sym, y0)])
    
    Δx = x_sym - x0
    Δy = y_sym - y0
    
    p2 = (f0 + fx0*Δx + fy0*Δy + 
          Rational(1,2)*(fxx0*Δx**2 + 2*fxy0*Δx*Δy + fyy0*Δy**2))
    
    p2_val = p2.subs([(x_sym, x0+dx), (y_sym, y0+dy)])
    
    return p2, p2_val

p2_18, p2_val_18 = taylor_second_order(f18, (x_sym18, y_sym18), (x0_18, y0_18), dx_18, dy_18)

print(f"\nРазложение до 2-го порядка:")
print(f"p₂(x,y) = {p2_18}")
print(f"\nПриближенное значение (2-й порядок): {float(p2_val_18):.8f}")
print(f"Погрешность: {abs(float(p2_val_18) - float(exact_val_18)):.8f}")

# Визуализация разложений Тейлора (упрощенная, 2D графики)
print("\n--- Визуализация разложений Тейлора (2D сечения) ---")

# Создаем сетку для визуализации
x_line = np.linspace(x0_18-2, x0_18+2, 100)
y_fixed = y0_18

# Преобразуем функции в числовые
f18_func = lambdify([x_sym18, y_sym18], f18, 'numpy')
p1_func = lambdify([x_sym18, y_sym18], p1_18, 'numpy')
p2_func = lambdify([x_sym18, y_sym18], p2_18, 'numpy')

# Вычисляем значения вдоль линии x
Z_f_line = f18_func(x_line, y_fixed)
Z_p1_line = p1_func(x_line, y_fixed)
Z_p2_line = p2_func(x_line, y_fixed)

plt.figure(figsize=(12, 8))

# График 1: Сравнение при y = y0
plt.subplot(2, 2, 1)
plt.plot(x_line, Z_f_line, 'k-', linewidth=2, label='Исходная функция f(x,y)')
plt.plot(x_line, Z_p1_line, 'r--', linewidth=2, label='Касательная плоскость (1-й порядок)')
plt.plot(x_line, Z_p2_line, 'b--', linewidth=2, label='Квадратичное приближение (2-й порядок)')
plt.axvline(x=x0_18, color='g', linestyle=':', linewidth=1.5, label=f'x = {x0_18}')
plt.grid(True, alpha=0.3)
plt.xlabel('x')
plt.ylabel('z')
plt.title(f'Упражнение 6: Сравнение разложений при y = {y0_18}')
plt.legend()
plt.text(0.02, 0.98, f'Точка разложения: ({x0_18}, {y0_18})', 
         transform=plt.gca().transAxes, fontsize=9, verticalalignment='top',
         bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

# График 2: Относительные погрешности
plt.subplot(2, 2, 2)
error_p1 = np.abs(Z_f_line - Z_p1_line)
error_p2 = np.abs(Z_f_line - Z_p2_line)
plt.semilogy(x_line, error_p1, 'r-', linewidth=2, label='Ошибка 1-го порядка')
plt.semilogy(x_line, error_p2, 'b-', linewidth=2, label='Ошибка 2-го порядка')
plt.grid(True, alpha=0.3)
plt.xlabel('x')
plt.ylabel('Погрешность (лог. шкала)')
plt.title(f'Упражнение 6: Погрешности приближений при y = {y0_18}')
plt.legend()

# График 3: Сечение при x = x0
x_fixed = x0_18
y_line = np.linspace(y0_18-2, y0_18+2, 100)

Z_f_line_y = f18_func(x_fixed, y_line)
Z_p1_line_y = p1_func(x_fixed, y_line)
Z_p2_line_y = p2_func(x_fixed, y_line)

plt.subplot(2, 2, 3)
plt.plot(y_line, Z_f_line_y, 'k-', linewidth=2, label='Исходная функция f(x,y)')
plt.plot(y_line, Z_p1_line_y, 'r--', linewidth=2, label='Касательная плоскость (1-й порядок)')
plt.plot(y_line, Z_p2_line_y, 'b--', linewidth=2, label='Квадратичное приближение (2-й порядок)')
plt.axvline(x=y0_18, color='g', linestyle=':', linewidth=1.5, label=f'y = {y0_18}')
plt.grid(True, alpha=0.3)
plt.xlabel('y')
plt.ylabel('z')
plt.title(f'Упражнение 6: Сравнение разложений при x = {x0_18}')
plt.legend()

# График 4: 2D контурный график исходной функции
plt.subplot(2, 2, 4)
x_cont = np.linspace(x0_18-3, x0_18+3, 50)
y_cont = np.linspace(y0_18-3, y0_18+3, 50)
X_cont, Y_cont = np.meshgrid(x_cont, y_cont)
Z_cont = f18_func(X_cont, Y_cont)
cs = plt.contour(X_cont, Y_cont, Z_cont, levels=20, cmap=cm.viridis)
plt.clabel(cs, cs.levels[::2], inline=True, fontsize=8)
plt.plot(x0_18, y0_18, 'ro', markersize=8, label='Точка разложения')
plt.plot(x0_18+dx_18, y0_18+dy_18, 'bs', markersize=8, label='Точка приближения')
plt.grid(True, alpha=0.3)
plt.xlabel('x')
plt.ylabel('y')
plt.title('Упражнение 6: Линии уровня f(x,y)')
plt.legend()
plt.colorbar(cs, label='z')

plt.tight_layout()
plt.show()

# Индивидуальное задание (Вариант 18)
print("\n" + "="*60)
print("Индивидуальное задание (Вариант 18)")
print("="*60)
print("Функция: f(x,y) = e^(x-y)·(x²-y²)")
print("Точка разложения: (1.6, 1.4)")

f_ind = exp(x_sym18 - y_sym18) * (x_sym18**2 - y_sym18**2)
x0_ind, y0_ind = 1.6, 1.4
dx_ind, dy_ind = 0.2, 0.2

print(f"\nf(x,y) = {f_ind}")
print(f"Точка разложения: ({x0_ind}, {y0_ind})")
print(f"Приращения: Δx = {dx_ind}, Δy = {dy_ind}")

# Вычисляем разложения
p1_ind, p1_val_ind = taylor_first_order(f_ind, (x_sym18, y_sym18), (x0_ind, y0_ind), dx_ind, dy_ind)
p2_ind, p2_val_ind = taylor_second_order(f_ind, (x_sym18, y_sym18), (x0_ind, y0_ind), dx_ind, dy_ind)
exact_val_ind = f_ind.subs([(x_sym18, x0_ind+dx_ind), (y_sym18, y0_ind+dy_ind)])

print(f"\nРазложение до 1-го порядка:")
print(f"p₁(x,y) = {p1_ind}")
print(f"Приближенное значение: {float(p1_val_ind):.8f}")
print(f"Погрешность: {abs(float(p1_val_ind) - float(exact_val_ind)):.8f}")

print(f"\nРазложение до 2-го порядка:")
print(f"p₂(x,y) = {p2_ind}")
print(f"Приближенное значение: {float(p2_val_ind):.8f}")
print(f"Погрешность: {abs(float(p2_val_ind) - float(exact_val_ind)):.8f}")

print(f"\nТочное значение: {float(exact_val_ind):.8f}")

# Визуализация индивидуального задания (2D)
print("\n--- Визуализация индивидуального задания ---")

x_line_ind = np.linspace(x0_ind-2, x0_ind+2, 100)
y_fixed_ind = y0_ind

f_ind_func = lambdify([x_sym18, y_sym18], f_ind, 'numpy')
p1_ind_func = lambdify([x_sym18, y_sym18], p1_ind, 'numpy')
p2_ind_func = lambdify([x_sym18, y_sym18], p2_ind, 'numpy')

Z_f_ind_line = f_ind_func(x_line_ind, y_fixed_ind)
Z_p1_ind_line = p1_ind_func(x_line_ind, y_fixed_ind)
Z_p2_ind_line = p2_ind_func(x_line_ind, y_fixed_ind)

plt.figure(figsize=(14, 6))

plt.subplot(1, 2, 1)
plt.plot(x_line_ind, Z_f_ind_line, 'k-', linewidth=2, label='Исходная функция')
plt.plot(x_line_ind, Z_p1_ind_line, 'r--', linewidth=2, label='1-й порядок (касательная)')
plt.plot(x_line_ind, Z_p2_ind_line, 'b--', linewidth=2, label='2-й порядок (квадратичное)')
plt.axvline(x=x0_ind, color='g', linestyle=':', label=f'x = {x0_ind}')
plt.axvline(x=x0_ind+dx_ind, color='m', linestyle=':', label=f'x = {x0_ind+dx_ind}')
plt.grid(True, alpha=0.3)
plt.xlabel('x')
plt.ylabel('z')
plt.title(f'Индивидуальное задание (вар.18): Сравнение при y = {y0_ind}')
plt.legend()

plt.subplot(1, 2, 2)
error_p1_ind = np.abs(Z_f_ind_line - Z_p1_ind_line)
error_p2_ind = np.abs(Z_f_ind_line - Z_p2_ind_line)
plt.semilogy(x_line_ind, error_p1_ind, 'r-', linewidth=2, label='Ошибка 1-го порядка')
plt.semilogy(x_line_ind, error_p2_ind, 'b-', linewidth=2, label='Ошибка 2-го порядка')
plt.grid(True, alpha=0.3)
plt.xlabel('x')
plt.ylabel('Погрешность (лог. шкала)')
plt.title(f'Индивидуальное задание (вар.18): Погрешности приближений')
plt.legend()

plt.tight_layout()
plt.show()

# Контурный график для индивидуального задания
plt.figure(figsize=(10, 8))
x_cont_ind = np.linspace(0, 3, 100)
y_cont_ind = np.linspace(0, 3, 100)
X_cont_ind, Y_cont_ind = np.meshgrid(x_cont_ind, y_cont_ind)
Z_cont_ind = f_ind_func(X_cont_ind, Y_cont_ind)

cs = plt.contour(X_cont_ind, Y_cont_ind, Z_cont_ind, levels=30, cmap=cm.viridis)
plt.clabel(cs, cs.levels[::3], inline=True, fontsize=8)
plt.plot(x0_ind, y0_ind, 'ro', markersize=10, label='Точка разложения')
plt.plot(x0_ind+dx_ind, y0_ind+dy_ind, 'bs', markersize=10, label='Точка приближения')
plt.grid(True, alpha=0.3)
plt.xlabel('x')
plt.ylabel('y')
plt.title('Индивидуальное задание (вар.18): Линии уровня f(x,y) = e^(x-y)·(x²-y²)')
plt.colorbar(cs, label='z')
plt.legend()
plt.show()

# Задания для самостоятельной работы
print("\n" + "="*60)
print("Задания для самостоятельной работы")
print("="*60)

print("\n--- Упражнение 1С ---")
print("Якобиан перехода от декартовой системы координат к сферической")

r_sph, theta, phi = symbols('r θ φ')
x_sph = r_sph * cos(phi) * cos(theta)
y_sph = r_sph * sin(phi) * cos(theta)
z_sph = r_sph * sin(theta)

print(f"Формулы перехода:")
print(f"x = {x_sph}")
print(f"y = {y_sph}")
print(f"z = {z_sph}")

transform_sph = Matrix([x_sph, y_sph, z_sph])
J_sph = Matrix([[diff(transform_sph[0], r_sph), diff(transform_sph[0], theta), diff(transform_sph[0], phi)],
                [diff(transform_sph[1], r_sph), diff(transform_sph[1], theta), diff(transform_sph[1], phi)],
                [diff(transform_sph[2], r_sph), diff(transform_sph[2], theta), diff(transform_sph[2], phi)]])

det_J_sph = J_sph.det()
print(f"\nОпределитель матрицы Якоби (якобиан):")
det_simplified = simplify(det_J_sph)
print(f"det(J) = {det_simplified}")
print(f"Абсолютное значение: {abs(det_simplified)}")
