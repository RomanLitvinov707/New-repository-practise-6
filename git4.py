'''Практическая работа №4. Вариант 12.'''

import numpy as np


arr = None
rows = 0
cols = 0

def input_size():
    "Ввод размера массива"
    global rows, cols
    try:
        r = int(input("Введите количество строк: "))
        c = int(input("Введите количество столбцов: "))
        if r <= 0 or c <= 0:
            print("Размеры должны быть положительными.")
            return
        rows, cols = r, c
        print(f"Введенный размер массива: {rows}x{cols}")
    except ValueError:
        print("Ошибка: введите целые числа.")


def manual_input():
    "Ввод вручную"
    global arr, rows, cols
    if rows == 0 or cols == 0:
        print("Сначала задайте размер массива.")
        return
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
    arr = temp
    print("Массив создан вручную.")


def auto_input():
    "Автоматическое заполнение массива"
    global arr, rows, cols
    if rows == 0 or cols == 0:
        print("Сначала задайте размер массива (пункт 1).")
        return
    arr = np.random.randint(0, 101, size=(rows, cols))
    print("Массив создан автоматически.")


def view_array():
    "Просмотр массива"
    global arr
    if arr is None:
        print("Массив ещё не создан.")
        return
    print("Текущий массив:")
    print(arr)


def create_menu():
    "Отображение меню создания массива"  
    while True:
        print("\n--- Создание массива ---")
        print("1. Вручную")
        print("2. Автоматически")
        print("3. Назад")
        choice = input("Выберите пункт: ").strip()
        if choice == "1":
            manual_input()
        elif choice == "2":
            auto_input()
        elif choice == "3":
            break


def func5():
    "Функция 5"
    global arr
    if arr is None:
        print("Массив не создан.")
        return
    found = False
    for i in range(rows):
        for j in range(cols):
            if arr[i, j] % 5 == 0:
                print(f"Элемент {arr[i, j]} на позиции [{i}][{j}]")
                found = True
    if not found:
        print("Элементов, кратных 5, нет.")


def func17():
    "Функция 17"
    global arr
    if arr is None:
        print("Массив не создан.")
        return
    arr = np.sort(arr, axis=0)
    print("Столбцы отсортированы по возрастанию:")
    print(arr)


def func24():
    "Функция 24"
    global arr
    if arr is None:
        print("Массив не создан.")
        return
    max_val = np.max(arr)
    idx = np.unravel_index(np.argmax(arr), arr.shape)
    print(f"Максимальный элемент: {max_val}")
    print(f"Строка: {idx[0]}, столбец: {idx[1]}")


def func28():
    "Функция 28"
    global arr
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


def func32():
    global arr
    if arr is None:
        print("Массив не создан.")
        return
    min_val = np.min(arr)
    idx = np.unravel_index(np.argmin(arr), arr.shape)
    i_min, j_min = idx
    print(f"Минимальный элемент: {min_val} на позиции [{i_min}][{j_min}]")
    arr = np.delete(arr, i_min, axis=0)
    arr = np.delete(arr, j_min, axis=1)
    print("Массив после удаления строки и столбца:")
    print(arr)


def functions_menu():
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
            func5()
        elif choice in ("б", "b", "17"):
            func17()
        elif choice in ("в", "v", "24"):
            func24()
        elif choice in ("г", "g", "28"):
            func28()
        elif choice in ("д", "d", "32"):
            func32()
        elif choice in ("е", "e", "назад"):
            break
        else:
            print("Функция ещё не реализована.")


def main():
    "Главная функция программы"
    while True:
        print("\n=== Главное меню ===")
        print("1. Ввод размера массива")
        print("2. Создание массива")
        print("3. Просмотр созданного массива")
        print("4. Выполнение функций")
        print("5. Выход")
        choice = input("Выберите пункт: ").strip()
        if choice == "1":
            input_size()
        elif choice == "2":
            create_menu()
        elif choice == "3":
            view_array()
        elif choice == "4":
            functions_menu()
        elif choice == "5":
            print("Программа завершена.")
            break

if __name__ == "__main__":
    main()
