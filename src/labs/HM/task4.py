import numpy as np
from src.engine.scene.Scene import Scene
from src.engine.model.Cube import Cube
from src.math.Rotations import rotation_matrix_x, rotation_matrix_y, rotation_matrix_z
from src.math.Translation import translation_matrix

def task_4():
    print("Завдання 4")

    # Налаштування вікна та сцени
    scene = Scene(
        image_size=(10, 10),
        coordinate_rect=(-2, -2, -4, 5, 7, 3),
        title="Завдання 4",
        grid_show=True,
        axis_show_from_origin=True
    )

    cube = Cube(alpha=0.4)
    cube.show_local_frame()
    scene["cube_4"] = cube

    # 1. Обертання за системою ZYX (20, 35, 50 градусів)
    # Порядок множення залежить від системи, для ZYX це Rx * Ry * Rz
    rx = rotation_matrix_x(np.radians(20))
    ry = rotation_matrix_y(np.radians(35))
    rz = rotation_matrix_z(np.radians(50))

    # Комбінований поворот 3х3
    rot_3x3 = rx @ ry @ rz

    # Перетворення у матрицю 4х4
    mat_r = np.eye(4)
    mat_r[:3, :3] = rot_3x3

    # 2. Перенесення на вектор (1, 3, -2)
    mat_t = translation_matrix(1, 3, -2)

    # Загальна матриця трансформації (Композиція)
    matrix_m = mat_t @ mat_r

    # Вивід результату для звіту
    print(np.round(matrix_m, 3))

    cube.transformation = matrix_m
    scene.show()

if __name__ == '__main__':
    task_4()