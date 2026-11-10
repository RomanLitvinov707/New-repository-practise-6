'''Практическая работа №4. Вариант 12.'''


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
        if choice == "5":
            print("Программа завершена.")
            break

if __name__ == "__main__":
    main()
