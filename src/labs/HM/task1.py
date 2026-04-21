import numpy as np
from src.engine.scene.Scene import Scene
from src.engine.model.Cube import Cube
from src.math.Translation import translation_matrix

def rotation_arbitrary_axis(axis, angle_deg):
    """
    Функція для створення матриці повороту навколо довільної осі
    (за формулою Родріга). Це потрібно для осі (1, 1, 0).
    """
    axis = np.array(axis, dtype=float)
    axis = axis / np.linalg.norm(axis)
    theta = np.radians(angle_deg)

    cos_t = np.cos(theta)
    sin_t = np.sin(theta)
    vx, vy, vz = axis

    K = np.array([
        [  0, -vz,  vy],
        [ vz,   0, -vx],
        [-vy,  vx,   0]
    ])

    I = np.eye(3)

    # Формула Родріга
    R_3x3 = I + sin_t * K + (1 - cos_t) * (K @ K)
    return R_3x3

def task_1():
    print("Завдання 1")

    # 1. Налаштовуємо сцену
    scene = Scene(
        image_size=(8, 8),
        coordinate_rect=(-2, -3, -2, 6, 6, 6),
        title="Завдання 1",
        grid_show=True,
        axis_show_from_origin=True
    )

    # 2. Створюємо куб
    cube = Cube(alpha=0.5)
    cube.show_local_frame()
    scene["my_cube"] = cube

    # 3. ЕТАП 1: ПОВОРОТ (R) на 45° навколо (1, 1, 0)
    matrix_rot_3x3 = rotation_arbitrary_axis([1, 1, 0], 45)

    # Розширюємо 3x3 до 4x4
    matrix_r_4x4 = np.eye(4)
    matrix_r_4x4[:3, :3] = matrix_rot_3x3

    # 4. ЕТАП 2: ПЕРЕНЕСЕННЯ (T) на вектор (2, -1, 3)
    matrix_t_4x4 = translation_matrix(2, -1, 3)

    # 5. КОМПОЗИЦІЯ (M = T * R)
    matrix_m = matrix_t_4x4 @ matrix_r_4x4

    print("\nФінальна матриця трансформації (4x4):")
    print(np.round(matrix_m, 3))

    cube.transformation = matrix_m

    scene.show()

if __name__ == '__main__':
    task_1()