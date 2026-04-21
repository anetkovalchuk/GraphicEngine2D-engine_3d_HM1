import numpy as np
from src.engine.scene.Scene import Scene
from src.engine.model.Cube import Cube
from src.math.Rotations import rotation_matrix_x, rotation_matrix_y, rotation_matrix_z
from src.math.Translation import translation_matrix

def scaling_matrix(sx, sy, sz):
    # Матриця масштабування (додаємо самі)
    return np.array([
        [sx, 0,  0,  0],
        [0, sy,  0,  0],
        [0,  0, sz,  0],
        [0,  0,  0,  1]
    ])

def task_2():
    print("Завдання 2")

    scene = Scene(
        image_size=(10, 10),
        coordinate_rect=(-6, -2, -2, 4, 6, 8),
        title="Завдання 2",
        grid_show=True,
        axis_show_from_origin=True
    )

    cube = Cube(alpha=0.4)
    cube.show_local_frame()
    scene["my_transformed_cube"] = cube

    # 1. Розтяг за умовою варіанту
    mat_s = scaling_matrix(2, 0.5, 1)

    # 2. Обертання (XYZ: 30, 45, 60 градусів)
    rx = rotation_matrix_x(np.radians(30))
    ry = rotation_matrix_y(np.radians(45))
    rz = rotation_matrix_z(np.radians(60))

    # Множимо матриці для кутів Ейлера
    mat_r_3x3 = rz @ ry @ rx

    # Перетворюємо у формат 4х4
    mat_r = np.eye(4)
    mat_r[:3, :3] = mat_r_3x3

    # 3. Переміщення на вектор
    mat_t = translation_matrix(-3, 2, 5)

    # Фінальна композиція трансформацій
    matrix_m = mat_t @ mat_r @ mat_s

    # Вивід результату в консоль
    print(np.round(matrix_m, 3))

    cube.transformation = matrix_m
    scene.show()

if __name__ == '__main__':
    task_2()