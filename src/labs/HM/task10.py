import numpy as np
from src.engine.scene.Scene import Scene
from src.engine.model.Cube import Cube
from src.math.Rotations import rotation_matrix_y
from src.math.Translation import translation_matrix

def scaling_matrix(sx, sy, sz):
    # Матриця масштабування 4х4
    return np.array([
        [sx, 0,  0,  0],
        [0, sy,  0,  0],
        [0,  0, sz,  0],
        [0,  0,  0,  1]
    ])

def task_10():
    print("Завдання 10")

    scene = Scene(
        image_size=(10, 10),
        coordinate_rect=(-5, -2, -2, 5, 8, 8),
        title="Завдання 10",
        grid_show=True
    )

    cube = Cube(alpha=0.5)
    cube.show_local_frame()
    scene["complex_cube"] = cube

    # Опорна точка (1, 1, 1)
    p = np.array([1, 1, 1])
    t_to_origin = translation_matrix(-p[0], -p[1], -p[2])
    t_back = translation_matrix(p[0], p[1], p[2])

    # 1. ЕТАП: Розтягування по X у 2 рази навколо точки
    s_x = scaling_matrix(2, 1, 1)
    s_pivot = t_back @ s_x @ t_to_origin

    # 2. ЕТАП: Обертання навколо Y на 45 градусів навколо точки
    ry_3x3 = rotation_matrix_y(np.radians(45))
    ry_4x4 = np.eye(4)
    ry_4x4[:3, :3] = ry_3x3
    r_pivot = t_back @ ry_4x4 @ t_to_origin

    # 3. ЕТАП: Фінальне переміщення на (-3, 4, 2)
    t_final = translation_matrix(-3, 4, 2)

    # Загальна композиція (спочатку S, потім R, потім T)
    matrix_m = t_final @ r_pivot @ s_pivot

    print("\nФінальна матриця трансформації:")
    print(np.round(matrix_m, 3))

    # Застосовуємо трансформацію
    cube.transformation = matrix_m
    scene.show()

if __name__ == '__main__':
    task_10()