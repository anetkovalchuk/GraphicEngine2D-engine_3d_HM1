import numpy as np
from src.math.Rotations import rotation_matrix_z
from src.math.Translation import translation_matrix

def scaling_matrix(s):
    return np.array([
        [s, 0, 0, 0],
        [0, s, 0, 0],
        [0, 0, s, 0],
        [0, 0, 0, 1]
    ])

def decompose_and_print(M):
    # Виділяємо масштаб (S)
    R_prime = M[:3, :3]
    s = np.linalg.norm(R_prime[:, 0])

    # Виділяємо чисту матрицю обертання (R)
    R = R_prime / s

    # Кут повороту (theta)
    trace = np.trace(R)
    cos_theta = np.clip((trace - 1) / 2.0, -1.0, 1.0)
    angle = np.degrees(np.arccos(cos_theta))

    # Одиниця осі (u)
    axis = np.array([R[2, 1] - R[1, 2], R[0, 2] - R[2, 0], R[1, 0] - R[0, 1]])
    if np.linalg.norm(axis) > 1e-6:
        axis = axis / np.linalg.norm(axis)

    print("\n--- РЕЗУЛЬТАТИ ДЕКОМПОЗИЦІЇ ---")
    print(f"Масштаб (S): {s:.1f}")
    print(f"Кут повороту: {angle:.1f} градусів")
    print("Вісь повороту (u):")
    print(np.round(axis, 3))

def task_14():
    # 1. МАСШТАБУВАННЯ НАВКОЛО ОПОРНОЇ ТОЧКИ (1,1,1)
    p = np.array([1, 1, 1])
    t_to_orig = translation_matrix(-p[0], -p[1], -p[2])
    t_back = translation_matrix(p[0], p[1], p[2])
    s_mat = scaling_matrix(2)
    m_pivot = t_back @ s_mat @ t_to_orig

    # 2. ВНУТРІШНЄ ОБЕРТАННЯ НАВКОЛО Z НА 90 (МНОЖИМО СПРАВА)
    rz_3x3 = rotation_matrix_z(np.radians(90))
    m_local = np.eye(4)
    m_local[:3, :3] = rz_3x3

    m_combined = m_pivot @ m_local

    # 3. ЗОВНІШНЄ ПЕРЕМІЩЕННЯ НА (-3, 4, 2) (МНОЖИМО ЗЛІВА)
    m_world = translation_matrix(-3, 4, 2)

    # ФІНАЛЬНА МАТРИЦЯ
    m_final = m_world @ m_combined

    print("Вектор перенесення (T):")
    print(np.round(m_final[:3, 3], 3))

    # Координати вершин (приклад для однієї вершини (1,1,1))
    v_start = np.array([1, 1, 1, 1])
    v_end = m_final @ v_start
    print("\nФінальні координати вершини (1,1,1):")
    print(np.round(v_end[:3], 3))

    # ВИКЛИК ФУНКЦІЇ ДЕКОМПОЗИЦІЇ
    decompose_and_print(m_final)

if __name__ == '__main__':
    task_14()