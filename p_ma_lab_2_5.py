"""
Практикум 2.5. Приближенное решение дифференциальных уравнений
Вариант 18
"""

import numpy as np
import matplotlib.pyplot as plt
from sympy import Symbol, Function, dsolve, Eq, diff, sin, cos, exp, lambdify, sqrt, integrate
from scipy.integrate import odeint

# Настройка русских шрифтов
plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['axes.unicode_minus'] = False

print("="*60)
print("Практикум 2.5 - Приближенное решение дифференциальных уравнений")
print("Вариант 18")
print("="*60)

# Упражнение 1
print("\n--- Упражнение 1 ---")
print("Уравнение: y' = xy")
print("Начальное условие: y(0) = 1")
print("Отрезок: [0, 1]")
print("Точность: ε = 0.001")

# Точное решение (аналитически)
x_sym = Symbol('x')
y_sym = Symbol('y')
# y' = xy -> dy/y = x dx -> ln|y| = x²/2 + C -> y = C*e^(x²/2)
# При y(0)=1: C=1
exact_solution_sym = exp(x_sym**2 / 2)
exact_solution_func = lambdify(x_sym, exact_solution_sym, 'numpy')

def exact_solution(x):
    return np.exp(x**2 / 2)

print(f"Точное решение: y = {exact_solution_sym}")

def f_euler(x, y):
    """Правая часть дифференциального уравнения"""
    return x * y

def euler_method(f, x0, y0, x_end, h):
    """
    Метод Эйлера (ломаных)
    
    Параметры:
    f - функция правой части y' = f(x,y)
    x0, y0 - начальные условия
    x_end - конечная точка
    h - шаг
    
    Возвращает:
    x_vals - массив значений x
    y_vals - массив значений y
    """
    n = int(np.ceil((x_end - x0) / h))
    x_vals = np.zeros(n + 1)
    y_vals = np.zeros(n + 1)
    
    x_vals[0] = x0
    y_vals[0] = y0
    
    for i in range(n):
        x_curr = x_vals[i]
        y_curr = y_vals[i]
        x_next = x_curr + h
        y_next = y_curr + h * f(x_curr, y_curr)
        
        x_vals[i + 1] = x_next
        y_vals[i + 1] = y_next
    
    return x_vals, y_vals

def euler_method_adaptive(f, x0, y0, x_end, epsilon, max_h=0.1, min_h=0.0001):
    """
    Метод Эйлера с адаптивным шагом для достижения заданной точности
    
    Параметры:
    f - функция правой части
    x0, y0 - начальные условия
    x_end - конечная точка
    epsilon - требуемая точность
    max_h - максимальный шаг
    min_h - минимальный шаг
    
    Возвращает:
    x_vals, y_vals - решение
    n_final - количество шагов
    h_final - финальный шаг
    """
    # Начинаем с максимального шага
    h = max_h
    x_vals1, y_vals1 = euler_method(f, x0, y0, x_end, h)
    
    # Уменьшаем шаг в 2 раза и сравниваем
    h2 = h / 2
    x_vals2, y_vals2 = euler_method(f, x0, y0, x_end, h2)
    
    # Интерполируем решение с шагом h2, чтобы сравнить в узлах решения с шагом h
    y_vals1_interp = np.interp(x_vals2, x_vals1, y_vals1)
    
    # Оценка погрешности (правило Рунге)
    max_diff = np.max(np.abs(y_vals2 - y_vals1_interp))
    
    # Если точность достигнута, возвращаем решение с меньшим шагом
    if max_diff < epsilon:
        return x_vals2, y_vals2, len(x_vals2) - 1, h2
    elif h2 > min_h:
        return euler_method_adaptive(f, x0, y0, x_end, epsilon, h2, min_h)
    else:
        return x_vals2, y_vals2, len(x_vals2) - 1, h2

print("\n--- Применение метода Эйлера ---")

# Параметры
x0, y0 = 0, 1
x_end = 1
epsilon = 0.001

# Адаптивный метод Эйлера
x_euler, y_euler, n_steps, final_h = euler_method_adaptive(f_euler, x0, y0, x_end, epsilon)

print(f"Адаптивный шаг: h = {final_h:.6f}")
print(f"Количество шагов: {n_steps}")
print(f"Значение в точке x=1: y(1) ≈ {y_euler[-1]:.6f}")

# Точное значение в точке x=1
y_exact_end = exact_solution(x_end)
print(f"Точное значение y(1) = {y_exact_end:.6f}")
print(f"Погрешность в конечной точке: {abs(y_euler[-1] - y_exact_end):.6f}")

# Оценка точности на всем отрезке
x_exact = np.linspace(x0, x_end, 100)
y_exact = exact_solution(x_exact)
y_euler_interp = np.interp(x_exact, x_euler, y_euler)
max_error = np.max(np.abs(y_exact - y_euler_interp))
print(f"Максимальная погрешность на отрезке: {max_error:.6f}")

# Сравнение с разными шагами
print("\n--- Сравнение разных шагов ---")
h_values = [0.1, 0.05, 0.025, 0.01, 0.005]
errors = []

for h in h_values:
    _, y_h = euler_method(f_euler, x0, y0, x_end, h)
    error = abs(y_h[-1] - y_exact_end)
    errors.append(error)
    print(f"h = {h:.4f}, y(1) = {y_h[-1]:.6f}, ошибка = {error:.6f}")

# Визуализация
plt.figure(figsize=(14, 10))

# График 1: Сравнение решений
plt.subplot(2, 2, 1)
plt.plot(x_exact, y_exact, 'k-', linewidth=2, label='Точное решение')
plt.plot(x_euler, y_euler, 'ro-', markersize=4, linewidth=1, 
         label=f'Метод Эйлера (шаг = {final_h:.5f})')
plt.grid(True, alpha=0.3)
plt.xlabel('x')
plt.ylabel('y')
plt.title('Упражнение 1: Сравнение метода Эйлера с точным решением')
plt.legend()

# График 2: Погрешность в зависимости от шага
plt.subplot(2, 2, 2)
plt.loglog(h_values, errors, 'bo-', linewidth=2, markersize=8)
plt.grid(True, alpha=0.3)
plt.xlabel('Шаг h (логарифмическая шкала)')
plt.ylabel('Погрешность в x=1 (логарифмическая шкала)')
plt.title('Упражнение 1: Зависимость погрешности от шага')
# Добавим линию первого порядка (O(h))
h_range = np.array([0.005, 0.1])
plt.loglog(h_range, h_range * errors[0] / h_values[0], 'r--', alpha=0.5, 
           label='O(h) (теоретический порядок)')
plt.legend()

# График 3: Поле направлений и решение
plt.subplot(2, 2, 3)
x_dir = np.linspace(x0, x_end, 15)
y_dir = np.linspace(0.5, 2.5, 15)
X_dir, Y_dir = np.meshgrid(x_dir, y_dir)
dy = X_dir * Y_dir  # y' = x*y
dx = np.ones_like(dy)
# Нормализуем стрелки
norm = np.sqrt(dx**2 + dy**2)
dx_norm = dx / norm
dy_norm = dy / norm
plt.quiver(X_dir, Y_dir, dx_norm, dy_norm, alpha=0.6)
plt.plot(x_euler, y_euler, 'b-', linewidth=2, label='Решение Эйлера')
plt.plot(x_exact, y_exact, 'r--', linewidth=2, label='Точное решение')
plt.grid(True, alpha=0.3)
plt.xlabel('x')
plt.ylabel('y')
plt.title('Упражнение 1: Поле направлений и решения')
plt.legend()

# График 4: Локальная погрешность
plt.subplot(2, 2, 4)
# Вычисляем локальную погрешность
local_errors = np.abs(y_exact - y_euler_interp)
plt.plot(x_exact, local_errors, 'g-', linewidth=2)
plt.fill_between(x_exact, 0, local_errors, alpha=0.3, color='green')
plt.grid(True, alpha=0.3)
plt.xlabel('x')
plt.ylabel('Локальная погрешность')
plt.title(f'Упражнение 1: Распределение погрешности (max = {max_error:.5f})')
plt.axhline(y=epsilon, color='r', linestyle='--', label=f'Требуемая точность ε={epsilon}')
plt.legend()

plt.tight_layout()
plt.show()

# Упражнение 2
print("\n" + "="*60)
print("--- Упражнение 2 ---")
print("Метод последовательных приближений Пикара")
print("Уравнение: y' = xy")
print("Начальное условие: y(0) = 1")

def picard_iterations(f_sym, x_var, y_var, x0, y0, n_iter=5):
    """
    Метод последовательных приближений Пикара
    
    Параметры:
    f_sym - правая часть уравнения y' = f(x,y) (sympy выражение)
    x_var, y_var - символьные переменные
    x0, y0 - начальные условия
    n_iter - количество итераций
    
    Возвращает:
    approximations - список приближений (sympy выражения)
    """
    from sympy import integrate, simplify
    
    approximations = []
    
    # Нулевое приближение
    phi = y0
    approximations.append(phi)
    
    for i in range(n_iter):
        # f(t, phi(t))
        f_sub = f_sym.subs(y_var, phi)
        # Интеграл ∫ f(t, phi(t)) dt
        integral = integrate(f_sub, (x_var, x0, x_var))
        # Следующее приближение
        phi = y0 + integral
        phi = simplify(phi)
        approximations.append(phi)
    
    return approximations

# Символьные переменные
x_pic = Symbol('x')
y_pic = Symbol('y')
f_pic = x_pic * y_pic

print(f"Уравнение: y' = {f_pic}")
print(f"Начальное условие: y({x0}) = {y0}")

# Вычисляем приближения Пикара
n_iter = 5
approximations = picard_iterations(f_pic, x_pic, y_pic, x0, y0, n_iter)

print("\nПоследовательные приближения:")
for i, phi in enumerate(approximations):
    print(f"φ{i}(x) = {phi}")

# Проверка: разложение точного решения в ряд Тейлора
exact_series = exact_solution_sym.series(x_pic, 0, 2*n_iter)
print(f"\nРазложение точного решения в ряд: {exact_series}")

# Численная оценка точности приближений
x_vals_pic = np.linspace(x0, x_end, 100)
y_exact_pic = exact_solution(x_vals_pic)

plt.figure(figsize=(14, 10))

# График: все приближения
plt.subplot(2, 2, 1)
colors = ['b', 'g', 'r', 'c', 'm', 'y', 'orange', 'purple']
for i, phi in enumerate(approximations[:5]):
    phi_func = lambdify(x_pic, phi, 'numpy')
    y_phi = phi_func(x_vals_pic)
    # Если y_phi скаляр (для константного приближения), преобразуем в массив
    if np.isscalar(y_phi):
        y_phi = np.full_like(x_vals_pic, y_phi)
    plt.plot(x_vals_pic, y_phi, '--', color=colors[i], linewidth=2, label=f'φ{i}(x)')

plt.plot(x_vals_pic, y_exact_pic, 'k-', linewidth=2, label='Точное решение')
plt.grid(True, alpha=0.3)
plt.xlabel('x')
plt.ylabel('y')
plt.title('Упражнение 2: Последовательные приближения Пикара')
plt.legend()

# График: погрешности приближений
plt.subplot(2, 2, 2)
for i, phi in enumerate(approximations[:5]):
    phi_func = lambdify(x_pic, phi, 'numpy')
    y_phi = phi_func(x_vals_pic)
    if np.isscalar(y_phi):
        y_phi = np.full_like(x_vals_pic, y_phi)
    error = np.abs(y_exact_pic - y_phi)
    plt.semilogy(x_vals_pic, error, color=colors[i], linewidth=2, label=f'Ошибка φ{i}(x)')

plt.grid(True, alpha=0.3)
plt.xlabel('x')
plt.ylabel('Ошибка (логарифмическая шкала)')
plt.title('Упражнение 2: Ошибки приближений Пикара')
plt.legend()

# График: максимальная погрешность в зависимости от номера итерации
plt.subplot(2, 2, 3)
max_errors = []
for i, phi in enumerate(approximations):
    phi_func = lambdify(x_pic, phi, 'numpy')
    y_phi = phi_func(x_vals_pic)
    if np.isscalar(y_phi):
        y_phi = np.full_like(x_vals_pic, y_phi)
    max_error_val = np.max(np.abs(y_exact_pic - y_phi))
    max_errors.append(max_error_val)

plt.semilogy(range(len(approximations)), max_errors, 'bo-', linewidth=2, markersize=8)
plt.grid(True, alpha=0.3)
plt.xlabel('Номер итерации')
plt.ylabel('Максимальная ошибка (лог. шкала)')
plt.title('Упражнение 2: Сходимость метода Пикара')
plt.text(0.5, 0.9, f'Ошибка после {len(approximations)-1} итераций: {max_errors[-1]:.2e}', 
         transform=plt.gca().transAxes, fontsize=10, ha='center',
         bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

# График: сравнение в точке x=1
plt.subplot(2, 2, 4)
x_test = 1.0
y_exact_point = exact_solution(x_test)
y_approx_points = []
iterations = range(len(approximations))

for phi in approximations:
    phi_func = lambdify(x_pic, phi, 'numpy')
    y_val = phi_func(x_test)
    if np.isscalar(y_val):
        y_val = float(y_val)
    y_approx_points.append(y_val)

plt.plot(iterations, y_approx_points, 'bo-', linewidth=2, markersize=8, label='Приближения')
plt.axhline(y=y_exact_point, color='r', linestyle='--', linewidth=2, label=f'Точное значение = {y_exact_point:.6f}')
plt.grid(True, alpha=0.3)
plt.xlabel('Номер итерации')
plt.ylabel(f'y({x_test})')
plt.title(f'Упражнение 2: Сходимость в точке x={x_test}')
plt.legend()

plt.tight_layout()
plt.show()

# Вывод результатов
print("\n--- Результаты ---")
print(f"Точное решение: y = e^(x²/2)")
print(f"Значение в точке x=1: y(1) = {exact_solution(1):.8f}")

print(f"\nПриближения Пикара в точке x=1:")
for i, phi in enumerate(approximations):
    phi_func = lambdify(x_pic, phi, 'numpy')
    y_val = phi_func(1)
    error = abs(y_val - exact_solution(1))
    print(f"φ{i}(1) = {y_val:.8f}, ошибка = {error:.2e}")

# Индивидуальное задание (Вариант 18)
print("\n" + "="*60)
print("Индивидуальное задание (Вариант 18)")
print("="*60)
print("Уравнение: y' = x³ + y²")
print("Начальное условие: y(0) = 1")
print("Отрезок: [0, 0.5]")
print("Точность: ε = 0.001")

def f_individual(x, y):
    """Правая часть для индивидуального задания"""
    return x**3 + y**2

# Точное решение (аналитически не находится, используем численное)
def solve_ivp_numerical(f, x0, y0, x_end, epsilon=1e-6):
    """Численное решение задачи Коши (эталонное)"""
    from scipy.integrate import solve_ivp
    sol = solve_ivp(f, [x0, x_end], [y0], method='RK45', rtol=epsilon, atol=epsilon)
    return sol.t, sol.y[0]

print("\n--- Решение методом Эйлера ---")

# Применяем адаптивный метод Эйлера
x_euler_ind, y_euler_ind, n_steps_ind, final_h_ind = euler_method_adaptive(
    f_individual, x0, y0, 0.5, epsilon, max_h=0.05, min_h=0.001)

print(f"Адаптивный шаг: h = {final_h_ind:.6f}")
print(f"Количество шагов: {n_steps_ind}")
print(f"Значение в точке x=0.5: y(0.5) ≈ {y_euler_ind[-1]:.6f}")

# Получаем эталонное решение
x_ref, y_ref = solve_ivp_numerical(f_individual, x0, y0, 0.5)
print(f"Эталонное значение y(0.5) = {y_ref[-1]:.6f}")
print(f"Погрешность: {abs(y_euler_ind[-1] - y_ref[-1]):.6f}")

# Визуализация индивидуального задания
plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.plot(x_euler_ind, y_euler_ind, 'b-', linewidth=2, label='Метод Эйлера')
plt.plot(x_ref, y_ref, 'r--', linewidth=2, label='Эталонное решение (RK45)')
plt.grid(True, alpha=0.3)
plt.xlabel('x')
plt.ylabel('y')
plt.title('Индивидуальное задание (вар.18): y\' = x³ + y², y(0)=1')
plt.legend()

plt.subplot(1, 2, 2)
# Погрешность
y_euler_interp_ind = np.interp(x_ref, x_euler_ind, y_euler_ind)
error_ind = np.abs(y_ref - y_euler_interp_ind)
plt.plot(x_ref, error_ind, 'g-', linewidth=2)
plt.fill_between(x_ref, 0, error_ind, alpha=0.3, color='green')
plt.grid(True, alpha=0.3)
plt.xlabel('x')
plt.ylabel('Ошибка')
plt.title(f'Индивидуальное задание (вар.18): Распределение ошибки\nmax = {np.max(error_ind):.6f}')
plt.axhline(y=epsilon, color='r', linestyle='--', label=f'ε={epsilon}')
plt.legend()

plt.tight_layout()
plt.show()
