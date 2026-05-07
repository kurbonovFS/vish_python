"""
Практикум 2.4. Метрические пространства. Метод итераций
Вариант 18
"""

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from matplotlib import cm
import math
from sympy import Symbol, sin, cos, tan, exp, log, sqrt, diff, solve, Rational, integrate, oo, Matrix, symbols, lambdify, pprint
from scipy.optimize import fsolve

# Настройка русских шрифтов
plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['axes.unicode_minus'] = False

print("="*60)
print("Практикум 2.4 - Метрические пространства. Метод итераций")
print("Вариант 18")
print("="*60)

# Упражнение 1
print("\n--- Упражнение 1 ---")

def dist_metric(x, y, metric_type='euclidean'):
    """
    Вычисляет расстояние между точками в различных метриках
    metric_type: 'max' - чебышевская, 'manhattan' - манхэттенская, 'euclidean' - евклидова
    """
    x = np.array(x)
    y = np.array(y)
    
    if metric_type == 'max':
        return np.max(np.abs(x - y))
    elif metric_type == 'manhattan':
        return np.sum(np.abs(x - y))
    else:  # euclidean
        return np.sqrt(np.sum((x - y)**2))

print("Функция dist_metric создана")

# Проверка для точек O(0,0), A(3,4), B(4,3)
O = [0, 0]
A = [3, 4]
B = [4, 3]

print("\nПроверка для точек O(0,0), A(3,4), B(4,3):")
print(f"Расстояние OA в max метрике: {dist_metric(O, A, 'max')}")
print(f"Расстояние OA в manhattan метрике: {dist_metric(O, A, 'manhattan')}")
print(f"Расстояние OA в euclidean метрике: {dist_metric(O, A, 'euclidean')}")
print(f"Расстояние OB в max метрике: {dist_metric(O, B, 'max')}")
print(f"Расстояние OB в manhattan метрике: {dist_metric(O, B, 'manhattan')}")
print(f"Расстояние OB в euclidean метрике: {dist_metric(O, B, 'euclidean')}")

# Проверка для 4-мерных точек
A4 = [1, 2, 3, 4]
B4 = [7, 3, 4, 200]
print("\n4-мерные точки A(1,2,3,4) и B(7,3,4,200):")
print(f"Расстояние в max метрике: {dist_metric(A4, B4, 'max')}")
print(f"Расстояние в manhattan метрике: {dist_metric(A4, B4, 'manhattan')}")
print(f"Расстояние в euclidean метрике: {dist_metric(A4, B4, 'euclidean')}")

# Упражнение 2
print("\n--- Упражнение 2 ---")

def plot_ball(metric_type='euclidean', radius=1, center=(0,0)):
    """Строит изображение замкнутого шара в R2 для различных метрик"""
    x = np.linspace(center[0]-radius-0.5, center[0]+radius+0.5, 200)
    y = np.linspace(center[1]-radius-0.5, center[1]+radius+0.5, 200)
    X, Y = np.meshgrid(x, y)
    
    if metric_type == 'max':
        # Шар в max метрике - квадрат
        Z = np.maximum(np.abs(X - center[0]), np.abs(Y - center[1])) <= radius
    elif metric_type == 'manhattan':
        # Шар в manhattan метрике - ромб
        Z = np.abs(X - center[0]) + np.abs(Y - center[1]) <= radius
    else:  # euclidean
        # Шар в euclidean метрике - круг
        Z = (X - center[0])**2 + (Y - center[1])**2 <= radius**2
    
    plt.figure(figsize=(8, 8))
    plt.contourf(X, Y, Z, levels=[0.5, 1], alpha=0.3, colors=['blue'])
    plt.contour(X, Y, Z, levels=[0.5], colors=['blue'], linewidths=2)
    plt.plot(center[0], center[1], 'ro', markersize=8, label='Центр')
    plt.grid(True, alpha=0.3)
    plt.axis('equal')
    plt.xlabel('x')
    plt.ylabel('y')
    title_map = {'max': 'Чебышева (max)', 'manhattan': 'Манхэттенская', 'euclidean': 'Евклидова'}
    plt.title(f'Упражнение 2: Шар в {title_map[metric_type]} метрике, радиус={radius}')
    plt.legend()
    plt.show()

print("Функция plot_ball создана")

# Построение шаров для разных метрик
plot_ball('max', 1, (0, 0))
plot_ball('manhattan', 1, (0, 0))
plot_ball('euclidean', 1, (0, 0))

# Упражнение 3
print("\n--- Упражнение 3 ---")

def iterative_sequence_tan(x0, n_iter=10):
    """Вычисляет последовательность x_{n+1} = tg(x_n)"""
    x_vals = [x0]
    for i in range(n_iter):
        x_next = np.tan(x_vals[-1])
        x_vals.append(x_next)
    return x_vals

x0_tan = 3
n_iter_tan = 10
seq_tan = iterative_sequence_tan(x0_tan, n_iter_tan)

print(f"Последовательность x_{{n+1}} = tg(x_n), x1 = {x0_tan}:")
for i, val in enumerate(seq_tan):
    print(f"x{i+1} = {val:.6f}")

# Визуализация
plt.figure(figsize=(10, 6))
plt.plot(range(len(seq_tan)), seq_tan, 'ro-', markersize=6, linewidth=2)
plt.grid(True, alpha=0.3)
plt.xlabel('n')
plt.ylabel('x_n')
plt.title('Упражнение 3: Последовательность x_{n+1} = tan(x_n), x1 = 3')
plt.text(0.02, 0.95, 'Примечание: Последовательность расходится\nт.к. производная |tan\'(x)| >= 1', 
         transform=plt.gca().transAxes, fontsize=10, verticalalignment='top',
         bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
plt.show()

print("\nВывод: Последовательность расходится, т.к. |tan'(x)| >= 1")

# Упражнение 4 (Вариант 18)
print("\n--- Упражнение 4 (Вариант 18) ---")
print("Уравнение: x - 0.1*sin x = 2")
print("Представляем в виде: x = 0.1*sin x + 2")

def iteration_method(f, x0, epsilon, max_iter=100):
    """Метод простых итераций"""
    x_prev = x0
    iterations = [x_prev]
    i = 0
    for i in range(max_iter):
        x_next = f(x_prev)
        iterations.append(x_next)
        if abs(x_next - x_prev) < epsilon:
            break
        x_prev = x_next
    return x_next, iterations, i+1

def phi(x):
    """Правая часть уравнения x = phi(x)"""
    return 2 + 0.1 * np.sin(x)

# Начальное приближение
x0 = 2.5
epsilon = 1e-6

x_sol, iter_vals, num_iter = iteration_method(phi, x0, epsilon)

print(f"Начальное приближение: x0 = {x0}")
print(f"Решение: x = {x_sol:.8f}")
print(f"Количество итераций: {num_iter}")

# Проверка
check = x_sol - 0.1 * np.sin(x_sol)
print(f"Проверка: x - 0.1*sin(x) = {check:.8f}")
print(f"Погрешность: {abs(check - 2):.8f}")

# Визуализация сходимости
plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.plot(iter_vals, 'bo-', markersize=6, linewidth=2)
plt.grid(True, alpha=0.3)
plt.xlabel('Номер итерации')
plt.ylabel('x')
plt.title('Упражнение 4: Сходимость метода итераций')

plt.subplot(1, 2, 2)
# Паутинообразная диаграмма
x_plot = np.linspace(2, 3, 100)
y_id = x_plot
y_phi = phi(x_plot)
plt.plot(x_plot, y_id, 'k--', linewidth=2, label='y = x')
plt.plot(x_plot, y_phi, 'r-', linewidth=2, label='y = 0.1·sin x + 2')
# Рисуем лестницу
for i in range(len(iter_vals)-1):
    plt.plot([iter_vals[i], iter_vals[i]], [iter_vals[i], iter_vals[i+1]], 'g-', alpha=0.5)
    plt.plot([iter_vals[i], iter_vals[i+1]], [iter_vals[i+1], iter_vals[i+1]], 'g-', alpha=0.5)
plt.plot(iter_vals[-1], iter_vals[-1], 'ro', markersize=10, label='Решение')
plt.grid(True, alpha=0.3)
plt.xlabel('x')
plt.ylabel('y')
plt.title('Упражнение 4: Паутинообразная диаграмма')
plt.legend()

plt.tight_layout()
plt.show()

# Упражнение 5 (Вариант 18)
print("\n--- Упражнение 5 (Вариант 18) ---")

# Система для варианта 18
print("Система AX = B (вариант 18):")
A = np.array([[0.23, -1.42, 9.54],
              [0.27, 10.2, -1.31],
              [8.83, -1.44, 0.33]], dtype=float)
B = np.array([-7.54, -2.34, 3.52], dtype=float)

print("A =")
print(A)
print("B =", B)

# Преобразование к виду X = CX + D
def transform_to_iterative_form(A, B):
    """Преобразует систему AX = B к виду X = CX + D"""
    n = len(B)
    C = np.zeros((n, n))
    D = np.zeros(n)
    
    for i in range(n):
        if abs(A[i, i]) > 1e-10:
            diag = A[i, i]
            D[i] = B[i] / diag
            for j in range(n):
                if j != i:
                    C[i, j] = -A[i, j] / diag
                else:
                    C[i, j] = 0
        else:
            print(f"Предупреждение: A[{i},{i}] = 0, нужна перестановка строк")
            return None, None
    
    return C, D

C, D = transform_to_iterative_form(A, B)

if C is not None:
    print("\nМатрица C:")
    print(C)
    print("\nВектор D:", D)
    
    # Проверка условия сходимости
    norm_C = np.max(np.sum(np.abs(C), axis=1))
    print(f"\nНорма матрицы C (max row sum): {norm_C:.6f}")
    
    if norm_C < 1:
        print("Условие сходимости выполняется")
    else:
        print("Условие сходимости не выполняется, пытаемся перестроить систему")
        # Попробуем переставить строки
        for i in range(len(A)):
            max_row_idx = np.argmax(np.abs(A[i:, i])) + i
            if max_row_idx != i:
                A[[i, max_row_idx]] = A[[max_row_idx, i]]
                B[[i, max_row_idx]] = B[[max_row_idx, i]]
        
        C, D = transform_to_iterative_form(A, B)
        norm_C = np.max(np.sum(np.abs(C), axis=1))
        print(f"После перестановки строк, норма = {norm_C:.6f}")

def solve_iterative(C, D, epsilon=1e-6, max_iter=100):
    """Метод простых итераций для решения X = CX + D"""
    X = D.copy()
    iterations = [X.copy()]
    n_iter = 0
    
    for k in range(max_iter):
        X_next = C @ X + D
        iterations.append(X_next.copy())
        n_iter = k + 1
        if np.linalg.norm(X_next - X, ord=np.inf) < epsilon:
            break
        X = X_next
    
    return X_next, n_iter, iterations

if C is not None and norm_C < 1:
    X_sol, n_iter, history = solve_iterative(C, D, 1e-6)
    
    print(f"\nРешение методом итераций (после {n_iter} итераций):")
    print(f"x = {X_sol[0]:.8f}")
    print(f"y = {X_sol[1]:.8f}")
    print(f"z = {X_sol[2]:.8f}")
    
    # Проверка подстановкой
    check = A @ X_sol
    print("\nПроверка: A*x =")
    print(check)
    print("Должно быть B =", B)
    error = np.linalg.norm(check - B)
    print(f"Погрешность: {error:.8f}")
    
    # Визуализация сходимости
    plt.figure(figsize=(12, 5))
    
    plt.subplot(1, 2, 1)
    iter_nums = range(len(history))
    history_arr = np.array(history)
    plt.plot(iter_nums, history_arr[:, 0], 'r-', linewidth=2, label='x')
    plt.plot(iter_nums, history_arr[:, 1], 'g-', linewidth=2, label='y')
    plt.plot(iter_nums, history_arr[:, 2], 'b-', linewidth=2, label='z')
    plt.grid(True, alpha=0.3)
    plt.xlabel('Номер итерации')
    plt.ylabel('Значение')
    plt.title('Упражнение 5: Сходимость метода итераций для СЛАУ')
    plt.legend()
    
    plt.subplot(1, 2, 2)
    errors = [np.linalg.norm(history[i+1] - history[i], ord=np.inf) for i in range(len(history)-1)]
    plt.semilogy(range(1, len(errors)+1), errors, 'mo-', linewidth=2)
    plt.grid(True, alpha=0.3)
    plt.xlabel('Номер итерации')
    plt.ylabel('Погрешность (лог. шкала)')
    plt.title('Упражнение 5: Убывание погрешности')
    
    plt.tight_layout()
    plt.show()
    
    # Таблица итераций
    print("\n--- Таблица итераций ---")
    print(f"{'Итерация':<10} {'x':<15} {'y':<15} {'z':<15}")
    print("-"*55)
    for i, val in enumerate(history[:min(10, len(history))]):
        print(f"{i:<10} {val[0]:<15.8f} {val[1]:<15.8f} {val[2]:<15.8f}")
    if len(history) > 10:
        print("...")
        i = len(history)-1
        print(f"{i:<10} {history[-1][0]:<15.8f} {history[-1][1]:<15.8f} {history[-1][2]:<15.8f}")

else:
    print("\nИспользуем прямое решение для проверки:")
    X_direct = np.linalg.solve(A, B)
    print(f"Прямое решение: x = {X_direct[0]:.8f}, y = {X_direct[1]:.8f}, z = {X_direct[2]:.8f}")
    
    # Пробуем метод Зейделя
    print("\nПробуем метод Зейделя:")
    
    def solve_seidel(A, B, epsilon=1e-6, max_iter=100):
        """Метод Зейделя для решения СЛАУ"""
        n = len(B)
        X = np.zeros(n)
        errors = []
        
        for k in range(max_iter):
            X_new = X.copy()
            for i in range(n):
                sum1 = sum(A[i, j] * X_new[j] for j in range(i))
                sum2 = sum(A[i, j] * X[j] for j in range(i+1, n))
                if abs(A[i, i]) > 1e-10:
                    X_new[i] = (B[i] - sum1 - sum2) / A[i, i]
                else:
                    X_new[i] = 0
            
            error = np.linalg.norm(X_new - X, ord=np.inf)
            errors.append(error)
            X = X_new
            if error < epsilon:
                break
        
        return X, k+1, errors
    
    X_seidel, n_iter_seidel, errors_seidel = solve_seidel(A, B, 1e-6)
    print(f"Решение методом Зейделя (после {n_iter_seidel} итераций):")
    print(f"x = {X_seidel[0]:.8f}")
    print(f"y = {X_seidel[1]:.8f}")
    print(f"z = {X_seidel[2]:.8f}")
    
    # Проверка
    check_seidel = A @ X_seidel
    print(f"Погрешность: {np.linalg.norm(check_seidel - B):.8f}")
    
    # Визуализация
    plt.figure(figsize=(10, 6))
    plt.semilogy(range(1, len(errors_seidel)+1), errors_seidel, 'mo-', linewidth=2)
    plt.grid(True, alpha=0.3)
    plt.xlabel('Номер итерации')
    plt.ylabel('Погрешность (лог. шкала)')
    plt.title('Упражнение 5: Метод Зейделя - убывание погрешности')
    plt.show()