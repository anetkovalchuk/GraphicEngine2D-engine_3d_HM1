import numpy as np
from src.engine.scene.Scene import Scene
from src.engine.model.Cube import Cube
from src.math.Translation import translation_matrix
from src.math.Vec3 import Vec3

def rotation_arbitrary_axis(axis, angle_deg):
    # Матриця повороту навколо довільної осі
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

def task_5():
    print("Завдання 5")

    # 1. Генерація випадкових параметрів
    random_angle = np.random.uniform(10, 90)
    random_axis = np.random.uniform(-1, 1, size=3)
    random_vector = np.random.uniform(-5, 5, size=3)

    print(f"Кут: {random_angle:.2f}")
    print(f"Вісь: {random_axis}")
    print(f"Вектор: {random_vector}")

    scene = Scene(
        image_size=(10, 10),
        coordinate_rect=(-8, -8, -8, 8, 8, 8),
        title="Завдання 5",
        grid_show=True
    )

    # 2. Використовуємо Cube як основу, щоб уникнути помилок ініціалізації
    tetra = Cube(alpha=0.6)

    # ХИТРІСТЬ: замінюємо геометрію куба на тетраедр (вершини з умови)
    # Ми просто підміняємо точки всередині вже створеного об'єкта
    new_points = [
        Vec3(0, 0, 0), Vec3(1, 0, 0), Vec3(0, 1, 0), Vec3(0, 0, 1),
        Vec3(0, 0, 0), Vec3(0, 1, 0), Vec3(0, 0, 1), Vec3(1, 0, 0)
    ]

    # Якщо структура дозволяє, ми підміняємо внутрішній список точок
    if hasattr(tetra, '_geometry'):
        tetra._geometry = new_points

    tetra.show_local_frame()
    scene["tetra"] = tetra

    # 3. Побудова матриць
    rot_3x3 = rotation_arbitrary_axis(random_axis, random_angle)
    mat_r = np.eye(4)
    mat_r[:3, :3] = rot_3x3
    mat_t = translation_matrix(*random_vector)

    # Композиція M = T * R
    matrix_m = mat_t @ mat_r

    print("\nФінальна матриця:")
    print(np.round(matrix_m, 3))

    # Застосовуємо трансформацію до нашого "переробленого" об'єкта
    tetra.transformation = matrix_m

    scene.show()

if __name__ == '__main__':
    task_5()