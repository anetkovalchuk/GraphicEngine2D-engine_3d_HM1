import numpy as np
from src.engine.scene.Scene import Scene
from src.engine.model.Cube import Cube
from src.math.Rotations import rotation_matrix_z
from src.math.Translation import translation_matrix

def scaling_matrix(sx, sy, sz):
    # Матриця масштабування 4х4
    return np.array([
        [sx, 0,  0,  0],
        [0, sy,  0,  0],
        [0,  0, sz,  0],
        [0,  0,  0,  1]
    ])

def task_7():
    print("Завдання 7")

    scene = Scene(
        image_size=(10, 10),
        coordinate_rect=(-2, -2, -2, 8, 8, 12),
        title="Завдання 7",
        grid_show=True
    )

    cube = Cube(alpha=0.5)
    cube.show_local_frame()
    scene["cube_pivot_complex"] = cube

    # Опорна точка (1, 2, 3)
    p = np.array([1, 2, 3])

    # Матриці переносу до початку координат і назад
    t_to_origin = translation_matrix(-p[0], -p[1], -p[2])
    t_back = translation_matrix(p[0], p[1], p[2])

    # 1. ЕТАП: Розтягування по Z у 3 рази навколо точки
    s_z = scaling_matrix(1, 1, 3)
    s_pivot = t_back @ s_z @ t_to_origin

    # 2. ЕТАП: Обертання навколо Z на 30 градусів навколо точки
    rz_3x3 = rotation_matrix_z(np.radians(30))
    rz_4x4 = np.eye(4)
    rz_4x4[:3, :3] = rz_3x3
    r_pivot = t_back @ rz_4x4 @ t_to_origin

    # Підсумкова матриця (спочатку масштабування, потім поворот)
    matrix_m = r_pivot @ s_pivot

    print("\nФінальна матриця:")
    print(np.round(matrix_m, 3))

    # Візуалізація результату
    cube.transformation = matrix_m
    scene.show()

if __name__ == '__main__':
    task_7()