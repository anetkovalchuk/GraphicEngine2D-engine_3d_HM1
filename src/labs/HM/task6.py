import numpy as np
from src.engine.scene.Scene import Scene
from src.engine.model.Cube import Cube
from src.math.Rotations import rotation_matrix_y
from src.math.Translation import translation_matrix

def task_6():
    print("Завдання 6")

    # Налаштування сцени (трохи більше поле зору)
    scene = Scene(
        image_size=(10, 10),
        coordinate_rect=(-4, -2, -2, 8, 8, 10),
        title="Завдання 6",
        grid_show=True
    )

    cube = Cube(alpha=0.5)
    cube.show_local_frame()
    scene["cube_pivot"] = cube

    # Опорна точка (2, 0, 3)
    p_x, p_y, p_z = 2, 0, 3

    # 1. ЕТАП: Обертання навколо опорної точки
    # Т1: перенос опорної точки в початок координат
    t1 = translation_matrix(-p_x, -p_y, -p_z)

    # R: сам поворот навколо Y на 45 градусів
    ry_3x3 = rotation_matrix_y(np.radians(45))
    ry_4x4 = np.eye(4)
    ry_4x4[:3, :3] = ry_3x3

    # Т2: перенос назад
    t2 = translation_matrix(p_x, p_y, p_z)

    # Матриця обертання навколо точки (Композиція t2 * ry * t1)
    r_pivot = t2 @ ry_4x4 @ t1

    # 2. ЕТАП: Фінальне переміщення на (-1, 2, 4)
    t_final = translation_matrix(-1, 2, 4)

    # Загальна матриця трансформації
    matrix_m = t_final @ r_pivot

    print("\nФінальна матриця:")
    print(np.round(matrix_m, 3))

    # Застосовуємо трансформацію
    cube.transformation = matrix_m
    scene.show()

if __name__ == '__main__':
    task_6()