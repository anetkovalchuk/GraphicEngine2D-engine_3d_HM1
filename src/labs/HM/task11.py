import numpy as np
from src.engine.scene.Scene import Scene
from src.engine.model.Cube import Cube
from src.math.Rotations import rotation_matrix_x, rotation_matrix_y, rotation_matrix_z

def get_4x4(m3x3):
    res = np.eye(4)
    res[:3, :3] = m3x3
    return res

def task_11():
    print("Завдання 11: Порівняння обертань")

    # Кути в радіанах
    a1, a2, a3 = np.radians(30), np.radians(45), np.radians(60)

    # Базові матриці 3x3
    rx = rotation_matrix_x(a1)
    ry = rotation_matrix_y(a2)
    rz = rotation_matrix_z(a3)

    # 1. Трансформація А: Зовнішня (множення зліва)
    # Порядок X -> Y -> Z
    mat_a = rz @ ry @ rx

    # 2. Трансформація Б: Внутрішня (множення справа)
    # Порядок Z -> Y -> X
    mat_b = rz @ ry @ rx

    print("\nМатриця А (Зовнішні):")
    print(np.round(mat_a, 4))
    print("\nМатриця Б (Внутрішні):")
    print(np.round(mat_b, 4))

    # Перевірка на ідентичність
    print(f"\nМатриці однакові: {np.allclose(mat_a, mat_b)}")

    # Візуалізація результату
    scene = Scene(
        image_size=(10, 10),
        coordinate_rect=(-2, -2, -2, 3, 3, 3),
        title="Завдання 11: Порівняння A та B",
        grid_show=True
    )

    cube = Cube(alpha=0.5)
    cube.transformation = get_4x4(mat_a)
    scene["cube"] = cube

    # Вивід координат однієї з вершин для звіту
    v_original = np.array([1, 1, 1])
    v_final = mat_a @ v_original
    print(f"\nКоординати вершини (1,1,1) після трансформації: {np.round(v_final, 3)}")

    scene.show()

if __name__ == '__main__':
    task_11()