import numpy as np
from src.engine.scene.Scene import Scene
from src.engine.model.Cube import Cube
from src.math.Rotations import rotation_matrix_z
from src.math.Translation import translation_matrix

def rotation_arbitrary_axis(axis, angle_deg):
    # Побудова матриці повороту навколо будь-якої осі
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
    R_3x3 = I + sin_t * K + (1 - cos_t) * (K @ K)
    return R_3x3

def task_3():
    print("Завдання 3")

    scene = Scene(
        image_size=(10, 10),
        coordinate_rect=(-2, -4, -1, 7, 5, 6),
        title="Завдання 3",
        grid_show=True,
        axis_show_from_origin=True
    )

    cube = Cube(alpha=0.4)
    cube.show_local_frame()
    scene["cube_3"] = cube

    # 1. Обертання навколо осі Z на 60 градусів
    rz_3x3 = rotation_matrix_z(np.radians(60))
    rz_4x4 = np.eye(4)
    rz_4x4[:3, :3] = rz_3x3

    # 2. Обертання навколо осі (1, 1, 1) на 45 градусів
    r_axis_3x3 = rotation_arbitrary_axis([1, 1, 1], 45)
    r_axis_4x4 = np.eye(4)
    r_axis_4x4[:3, :3] = r_axis_3x3

    # 3. Переміщення на вектор
    mat_t = translation_matrix(4, -2, 1)

    # Обчислення загальної матриці трансформації
    matrix_m = mat_t @ r_axis_4x4 @ rz_4x4

    # Вивід матриці в консоль
    print(np.round(matrix_m, 3))

    cube.transformation = matrix_m
    scene.show()

if __name__ == '__main__':
    task_3()