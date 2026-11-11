'''Практическая работа №4. Вариант 12.'''

import numpy as np


def input_size():
    "Ввод размера массива"
    try:
        r = int(input("Введите количество строк: "))
        c = int(input("Введите количество столбцов: "))
        if r <= 0 or c <= 0:
            print("Размеры должны быть положительными.")
            return 0, 0
        print(f"Введенный размер массива: {r}x{c}")
        return r, c
    except ValueError:
        print("Ошибка: введите целые числа.")
        return 0, 0


def manual_input(rows, cols):
    "Ввод вручную"
    if rows == 0 or cols == 0:
        print("Сначала задайте размер массива.")
        return None
    temp = np.zeros((rows, cols), dtype=int)
    print("Введите элементы массива:")
    for i in range(rows):
        for j in range(cols):
            while True:
                try:
                    temp[i, j] = int(input(f"Элемент [{i}][{j}]: "))
                    break
                except ValueError:
                    print("Ошибка: введите целое число.")
    print("Массив создан вручную.")
    return temp


def auto_input(rows, cols):
    "Автоматическое заполнение массива"
    if rows == 0 or cols == 0:
        print("Сначала задайте размер массива.")
        return None
    arr = np.random.randint(0, 101, size=(rows, cols))
    print("Массив создан автоматически.")
    return arr


def view_array(arr):
    "Просмотр массива"
    if arr is None:
        print("Массив ещё не создан.")
        return
    print("Текущий массив:")
    print(arr)


def create_menu(arr, rows, cols):
    "Отображение меню создания массива"  
    while True:
        print("\n--- Создание массива ---")
        print("1. Вручную")
        print("2. Автоматически")
        print("3. Назад")
        choice = input("Выберите пункт: ").strip()
        if choice == "1":
            new_arr = manual_input(rows, cols)
            if new_arr is not None:
                arr = new_arr
        elif choice == "2":
            new_arr = auto_input(rows, cols)
            if new_arr is not None:
                arr = new_arr
        elif choice == "3":
            break
    return arr


def func5(arr):
    "Функция 5"
    if arr is None:
        print("Массив не создан.")
        return
    found = False
    r, c = arr.shape
    for i in range(r):
        for j in range(c):
            if arr[i, j] % 5 == 0:
                print(f"Элемент {arr[i, j]} на позиции [{i}][{j}]")
                found = True
    if not found:
        print("Элементов, кратных 5, нет.")


def func17(arr):
    "Функция 17"
    if arr is None:
        print("Массив не создан.")
        return None
    arr = np.sort(arr, axis=0)
    print("Столбцы отсортированы по возрастанию:")
    print(arr)
    return arr


def func24(arr):
    "Функция 24"
    if arr is None:
        print("Массив не создан.")
        return
    max_val = np.max(arr)
    idx = np.unravel_index(np.argmax(arr), arr.shape)
    print(f"Максимальный элемент: {max_val}")
    print(f"Строка: {idx[0]}, столбец: {idx[1]}")


def func28(arr):
    "Функция 28"
    if arr is None:
        print("Массив не создан.")
        return
    flat = arr.flatten()
    values, counts = np.unique(flat, return_counts=True)
    unique = values[counts == 1]
    if len(unique) == 0:
        print("Неповторяющихся элементов нет.")
    else:
        print("Неповторяющиеся элементы:", unique.tolist())


def func32(arr):
    "Функция 32"
    if arr is None:
        print("Массив не создан.")
        return None
    min_val = np.min(arr)
    min_pos = np.unravel_index(np.argmin(arr), arr.shape)
    i_min = int(min_pos[0])
    j_min = int(min_pos[1])
    print(f"Минимальный элемент: {min_val} на позиции [{i_min}][{j_min}]")
    arr = np.delete(arr, i_min, axis=0)
    arr = np.delete(arr, j_min, axis=1)
    print("Массив после удаления строки и столбца:")
    print(arr)
    return arr


def functions_menu(arr):
    "Меню функций"
    while True:
        print("\n--- Выполнение функций ---")
        print("а) Функция 5: элементы, кратные 5, и их индексы")
        print("б) Функция 17: сортировка каждого столбца по возрастанию")
        print("в) Функция 24: номер строки и столбца максимального элемента")
        print("г) Функция 28: неповторяющиеся элементы")
        print("д) Функция 32: удалить строку и столбец с минимальным элементом")
        print("е) Назад")
        choice = input("Выберите пункт: ").strip().lower()
        if choice in ("а", "a", "5"):
            func5(arr)
        elif choice in ("б", "b", "17"):
            arr = func17(arr)
        elif choice in ("в", "v", "24"):
            func24(arr)
        elif choice in ("г", "g", "28"):
            func28(arr)
        elif choice in ("д", "d", "32"):
            arr = func32(arr)
        elif choice in ("е", "e", "назад"):
            break
        else:
            print("Неверный выбор.")
    return arr


def main():
    "Главная функция программы"
    rows = 0
    cols = 0
    arr = None
    while True:
        print("\n=== Главное меню ===")
        print("1. Ввод размера массива")
        print("2. Создание массива")
        print("3. Просмотр созданного массива")
        print("4. Выполнение функций")
        print("5. Выход")
        choice = input("Выберите пункт: ").strip()
        if choice == "1":
            rows, cols = input_size()
        elif choice == "2":
            arr = create_menu(arr, rows, cols)
        elif choice == "3":
            view_array(arr)
        elif choice == "4":
            arr = functions_menu(arr)
        elif choice == "5":
            print("Программа завершена.")
            break


if __name__ == "__main__":
    main()
