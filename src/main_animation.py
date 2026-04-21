from src.engine.scene.Scene import Scene
from src.engine.model.Cube import Cube
from src.math.Vec3 import Vec3
from src.math.Rotations import Rotations
from src.math.Translation import Translation

def task_1():
    print("--- Запуск Завдання 1: Композиція трансформацій ---")

    # 1. Налаштовуємо сцену
    # Я трохи збільшив coordinate_rect, бо ми переносимо куб аж на координату 3, 
    # щоб він не "вилетів" за межі екрану.
    scene = Scene(
        image_size=(8, 8),
        coordinate_rect=(-2, -3, -2, 6, 6, 6),
        title="Завдання 1: Композиція (Поворот + Перенесення)",
        grid_show=True,
        axis_show_from_origin=True
    )

    # 2. Створюємо наш об'єкт - Куб
    cube = Cube(alpha=0.5)  # alpha - це прозорість, щоб було гарно видно осі
    cube.show_local_frame() # Показуємо власні осі куба, щоб бачити, як він повернувся

    # Додаємо куб на сцену (як у твоєму прикладі з CUBE_KEY)
    scene["my_cube"] = cube

    # 3. Математика: Поворот (R) на 45 градусів навколо (1, 1, 0)
    axis = Vec3(1, 1, 0)
    matrix_r = Rotations.rotate_around_axis(axis, 45)

    # 4. Математика: Перенесення (T) на вектор (2, -1, 3)
    matrix_t = Translation.to_matrix(2, -1, 3)

    # 5. Композиція (M = T * R)
    matrix_m = matrix_t * matrix_r

    print("\nФінальна матриця трансформації:")
    print(matrix_m)

    # 6. Застосовуємо матрицю до нашого куба
    cube.transformation = matrix_m

    # Запускаємо малювання
    scene.show()

if __name__ == '__main__':
    task_1()