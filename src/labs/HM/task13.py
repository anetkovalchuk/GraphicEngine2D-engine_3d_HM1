import numpy as np
from src.engine.scene.Scene import Scene
from src.engine.model.Cube import Cube
from src.math.Rotations import rotation_matrix_x, rotation_matrix_y, rotation_matrix_z
from src.math.Translation import translation_matrix
from src.math.Vec3 import Vec3

def task_13():
    scene = Scene(
        image_size=(10, 10),
        coordinate_rect=(-2, -2, -2, 5, 5, 5),
        title="Завдання 13",
        grid_show=True
    )

    # 1. Створюємо базу та задаємо вершини тетраедра
    tetra = Cube(alpha=0.6)
    v_tetra = [
        Vec3(0, 0, 0), Vec3(1, 0, 0), Vec3(0, 1, 0), Vec3(0, 0, 1),
        Vec3(0, 0, 0), Vec3(0, 1, 0), Vec3(0, 0, 1), Vec3(1, 0, 0)
    ]
    if hasattr(tetra, '_geometry'):
        tetra._geometry = v_tetra

    tetra.show_local_frame()
    scene["local_tetra"] = tetra

    # 2. Побудова матриць (МНОЖЕННЯ СПРАВА)

    # Крок 1: Поворот навколо локальної осі X (45°)
    r1_3x3 = rotation_matrix_x(np.radians(45))
    m1 = np.eye(4)
    m1[:3, :3] = r1_3x3

    # Крок 2: Переміщення вздовж оновленої локальної осі Z на 2
    # Оскільки це локальна трансформація, множимо СПРАВА
    m2 = translation_matrix(0, 0, 2)

    # Крок 3: Поворот навколо нової локальної осі Y (30°)
    r3_3x3 = rotation_matrix_y(np.radians(30))
    m3 = np.eye(4)
    m3[:3, :3] = r3_3x3

    # Підсумкова матриця: M = M1 * M2 * M3
    matrix_m = m1 @ m2 @ m3

    print("Вектор перенесення (T):")
    print(np.round(matrix_m[:3, 3], 3))

    print("\nФінальна матриця трансформації:")
    print(np.round(matrix_m, 3))

    # Розрахунок фінальних координат однієї вершини (наприклад, (1,0,0))
    v_start = np.array([1, 0, 0, 1])
    v_end = matrix_m @ v_start
    print("\nКоординати вершини (1,0,0) у світовій системі:")
    print(np.round(v_end[:3], 3))

    # Візуалізація
    tetra.transformation = matrix_m
    scene.show()

if __name__ == '__main__':
    task_13()