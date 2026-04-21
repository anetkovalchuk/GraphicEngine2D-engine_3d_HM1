import numpy as np

def decompose_matrix(M):
    # 1. Вектор перенесення (останній стовпець)
    translation = M[:3, 3]

    # 2. Масштабні коефіцієнти (норми стовпців 3x3)
    R_prime = M[:3, :3]
    sx = np.linalg.norm(R_prime[:, 0])
    sy = np.linalg.norm(R_prime[:, 1])
    sz = np.linalg.norm(R_prime[:, 2])
    scales = np.array([sx, sy, sz])

    # 3. Чиста матриця обертання (без масштабу)
    R = np.zeros((3, 3))
    R[:, 0] = R_prime[:, 0] / sx
    R[:, 1] = R_prime[:, 1] / sy
    R[:, 2] = R_prime[:, 2] / sz

    # Перевірка ортогональності
    ortho_check = R @ R.T

    # 4. Кут повороту через слід матриці
    trace = np.trace(R)
    cos_theta = np.clip((trace - 1) / 2.0, -1.0, 1.0)
    angle = np.degrees(np.arccos(cos_theta))

    # 5. Одиниця осі повороту
    axis = np.array([
        R[2, 1] - R[1, 2],
        R[0, 2] - R[2, 0],
        R[1, 0] - R[0, 1]
    ])
    if np.linalg.norm(axis) > 1e-6:
        axis = axis / np.linalg.norm(axis)

    # Вивід результатів (Т на новому рядку)
    print("Вектор перенесення (T):")
    print(np.round(translation, 3))

    print("\nМасштаби (S):")
    print(np.round(scales, 3))

    print("\nМатриця обертання (R):")
    print(np.round(R, 3))

    print("\nПеревірка ортогональності (R * R.T):")
    print(np.round(ortho_check, 1))

    print(f"\nКут повороту: {angle:.2f} градусів")
    print("\nВісь повороту (u):")
    print(np.round(axis, 3))

# Сюди вставляй свою матрицю 4х4
M_input = np.array([
    [ 1.414, -1.414,  0.   , -3.   ],
    [ 0.707,  0.707,  0.   ,  4.   ],
    [ 0.   ,  0.   ,  1.   ,  2.   ],
    [ 0.   ,  0.   ,  0.   ,  1.   ]
])

if __name__ == '__main__':
    decompose_matrix(M_input)