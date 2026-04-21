import numpy as np
from src.engine.scene.Scene import Scene
from src.engine.model.Cube import Cube
from src.math.Rotations import rotation_matrix_x, rotation_matrix_y
from src.math.Translation import translation_matrix
from src.math.Vec3 import Vec3

def task_9():
    print("Завдання 9")

    scene = Scene(
        image_size=(10, 10),
        coordinate_rect=(-2, -2, -5, 8, 8, 5),
        title="Завдання 9",
        grid_show=True
    )

    # 1. Створюємо об'єкт (використовуємо Cube як стабільну базу)
    rect_obj = Cube(alpha=0.5)

    # Вершини прямокутника з умови: (1,2,0), (4,2,0), (4,5,0), (1,5,0)
    # Замикаємо контур для візуалізації
    v_rect = [
        Vec3(1, 2, 0), Vec3(4, 2, 0), Vec3(4, 5, 0), Vec3(1, 5, 0),
        Vec3(1, 2, 0) # Повернення в початок
    ]

    # Підміна геометрії
    if hasattr(rect_obj, '_geometry'):
        rect_obj._geometry = v_rect

    rect_obj.show_local_frame()
    scene["rectangle"] = rect_obj

    # Опорна точка (3, 3, 0)
    px, py, pz = 3, 3, 0
    t_to_origin = translation_matrix(-px, -py, -pz)
    t_back = translation_matrix(px, py, pz)

    # 2. ЕТАП: Поворот навколо Y на 60 градусів
    ry_3x3 = rotation_matrix_y(np.radians(60))
    ry_4x4 = np.eye(4)
    ry_4x4[:3, :3] = ry_3x3
    m_rot_y = t_back @ ry_4x4 @ t_to_origin

    # 3. ЕТАП: Поворот навколо X на 30 градусів
    rx_3x3 = rotation_matrix_x(np.radians(30))
    rx_4x4 = np.eye(4)
    rx_4x4[:3, :3] = rx_3x3
    m_rot_x = t_back @ rx_4x4 @ t_to_origin

    # Підсумкова матриця (спочатку Y, потім X)
    matrix_m = m_rot_x @ m_rot_y

    print("\nФінальна матриця:")
    print(np.round(matrix_m, 3))

    # Застосовуємо трансформацію
    rect_obj.transformation = matrix_m
    scene.show()

if __name__ == '__main__':
    task_9()