import numpy as np
from src.engine.scene.Scene import Scene
from src.engine.model.Cube import Cube # Використовуємо Cube як надійну базу
from src.math.Translation import translation_matrix
from src.math.Vec3 import Vec3

def rotation_arbitrary_axis(axis, angle_deg):
    # Побудова матриці повороту навколо довільної осі (Родріг)
    axis = np.array(axis, dtype=float)
    if np.linalg.norm(axis) > 1e-6:
        axis = axis / np.linalg.norm(axis)
    theta = np.radians(angle_deg)
    cos_t, sin_t = np.cos(theta), np.sin(theta)
    vx, vy, vz = axis
    K = np.array([[0, -vz, vy], [vz, 0, -vx], [-vy, vx, 0]])
    I = np.eye(3)
    R_3x3 = I + sin_t * K + (1 - cos_t) * (K @ K)
    return R_3x3

def task_8():
    print("Завдання 8")

    scene = Scene(
        image_size=(10, 10),
        coordinate_rect=(-5, -5, -5, 10, 10, 12),
        title="Завдання 8",
        grid_show=True
    )

    # 1. Створюємо Cube, бо він точно не видає помилку "Data corrupted"
    triangle_obj = Cube(alpha=0.6)

    # Підміняємо його геометрію на наші точки (1,2,3), (4,5,6), (7,8,9)
    # Замикаємо лінію, щоб рушій сприйняв це як фігуру
    v_new = [
        Vec3(1, 2, 3), Vec3(4, 5, 6), Vec3(7, 8, 9), Vec3(1, 2, 3),
        Vec3(1, 2, 3), Vec3(4, 5, 6), Vec3(7, 8, 9), Vec3(1, 2, 3)
    ]

    # Форсуємо заміну внутрішніх точок
    if hasattr(triangle_obj, '_geometry'):
        triangle_obj._geometry = v_new

    triangle_obj.show_local_frame()
    scene["triangle"] = triangle_obj

    # Точка, через яку проходить вісь
    p_axis = np.array([2, 3, 4])

    # 2. ЕТАП: Обертання навколо зміщеної осі
    t_move = translation_matrix(-p_axis[0], -p_axis[1], -p_axis[2])

    r_3x3 = rotation_arbitrary_axis([1, 1, 1], 90)
    r_4x4 = np.eye(4)
    r_4x4[:3, :3] = r_3x3

    t_back = translation_matrix(p_axis[0], p_axis[1], p_axis[2])

    # Об'єднуємо в одну матрицю повороту навколо точки
    rotation_around_p = t_back @ r_4x4 @ t_move

    # 3. ЕТАП: Фінальне переміщення на (0, -3, 2)
    t_final = translation_matrix(0, -3, 2)

    # Підсумкова матриця композиції
    matrix_m = t_final @ rotation_around_p

    print("\nФінальна матриця трансформації:")
    print(np.round(matrix_m, 3))

    # Застосовуємо трансформацію
    triangle_obj.transformation = matrix_m
    scene.show()

if __name__ == '__main__':
    task_8()