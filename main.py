"""Лабораторная работа №2: циклы и коллекции Python."""
import random


def read_int(prompt='Введите целое число: ', minimum=None):
    while True:
        try:
            n = int(input(prompt))
            if minimum is None or n >= minimum:
                return n
            print(f'Число должно быть не меньше {minimum}.')
        except ValueError:
            print('Ошибка: необходимо целое число.')


def random_numbers(n=10):
    return [random.randint(-50, 50) for _ in range(n)]


# 1. Циклы

def task_1_1():
    for i in range(1, 10):
        for j in range(1, 10):
            print(i * j, end='\t')
        print()


def task_1_2():
    total = 0
    for i in range(1, 101, 2):
        total += i
    print('Сумма:', total)


def task_1_3():
    n = read_int('n: ', 1)
    divisors = []
    for i in range(1, n + 1):
        if n % i == 0:
            divisors.append(i)
    print('Делители:', divisors)


def task_1_4():
    n = read_int('n: ', 0)
    result = 1
    for i in range(1, n + 1):
        result *= i
    print('Факториал:', result)


def task_1_5():
    n = read_int('Длина последовательности: ', 0)
    a, b = 0, 1
    result = []
    for _ in range(n):
        result.append(a)
        a, b = b, a + b
    print('Фибоначчи:', result)


# 2. Списки

def task_2_1():
    numbers = random_numbers()
    print('Список:', numbers)
    even = []
    for n in numbers:
        if n % 2 == 0:
            even.append(n)
    print('Чётные:', even)


def task_2_2():
    numbers = random_numbers()
    print('Список:', numbers)
    print('Максимум:', max(numbers))
    print('Минимум:', min(numbers))


def task_2_3():
    numbers = []
    for i in range(5):
        numbers.append(read_int(f'Число {i + 1}: '))
    numbers.sort()
    print('Отсортированный список:', numbers)


def task_2_4():
    numbers = random_numbers()
    unique = []
    for n in numbers:
        if n not in unique:
            unique.append(n)
    print('Исходный список:', numbers)
    print('Без дубликатов:', unique)


def task_2_5():
    numbers = random_numbers()
    print('До обмена:', numbers)
    numbers[0], numbers[-1] = numbers[-1], numbers[0]
    print('После обмена:', numbers)


# 3. Словари

def task_3_1():
    grades = {'Анна': 5, 'Иван': 4, 'Олег': 3, 'Мария': 5}
    print('Оценки:', grades)
    print('Средний балл:', sum(grades.values()) / len(grades))


def task_3_2():
    counts = {}
    for char in input('Введите строку: ').lower():
        if char.isalpha():
            counts[char] = counts.get(char, 0) + 1
    print('Количество букв:', counts)


def task_3_3():
    squares = {}
    for n in range(1, 11):
        squares[n] = n ** 2
    print('Квадраты:', squares)


def task_3_4():
    keys = ['Имя', 'Возраст', 'Город']
    values = ['Иван', 20, 'Смоленск']
    print('Ключи:', keys)
    print('Значения:', values)
    print('Словарь:', dict(zip(keys, values)))


# 4. Множества

def task_4_1():
    a, b = {1, 2, 3}, {3, 4, 5}
    print('Множества:', a, b)
    print('Пересечение:', a & b)
    print('Объединение:', a | b)


def get_words(text):
    # Знаки препинания заменяем пробелами, регистр не учитываем.
    cleaned = ''.join(c.lower() if c.isalnum() else ' ' for c in text)
    return cleaned.split()


def task_4_2():
    words = get_words(input('Введите текст: '))
    print('Уникальные слова:', sorted(set(words)))


def task_4_3():
    a, b = [1, 2, 3, 3], [2, 3, 4, 5]
    print('Списки:', a, b)
    print('Общие элементы:', set(a) & set(b))


def task_4_4():
    a, b = {1, 2}, {1, 2, 3, 4}
    print('Множества:', a, b)
    print('A — подмножество B:', a.issubset(b))


def task_4_5():
    numbers = set(random_numbers())
    limit = read_int('Введите порог: ')
    print('Исходное множество:', numbers)
    for n in numbers.copy():
        if n < limit:
            numbers.remove(n)
    print('Результат:', numbers)


# 5. Комбинированные задания

def task_5_1():
    numbers = random_numbers(20)
    print('Список:', numbers)
    print('Уникальные значения:', sorted(set(numbers)))


def task_5_2():
    numbers = [1, 2, 1, 3, 2, 1, 4]
    counts = {}
    for n in numbers:
        counts[n] = counts.get(n, 0) + 1
    print('Список:', numbers)
    print('Повторения:', counts)


def task_5_3():
    words = ['Python', 'Java', 'программа', 'код', 'словарь']
    result = set()
    for word in words:
        if len(word) > 5:
            result.add(word)
    print('Слова:', words)
    print('Длиннее 5 символов:', result)


def task_5_4():
    counts = {}
    for word in get_words(input('Введите предложение: ')):
        counts[word] = counts.get(word, 0) + 1
    print('Количество слов:', counts)


def task_5_5():
    numbers = [1, 2, 2, 3, 1, 4]
    unique = set(numbers)
    print('Исходный список:', numbers)
    print('Множество:', unique)
    print('Список без дубликатов:', list(unique))


def task_5_6():
    prices = {'Хлеб': 50, 'Молоко': 90, 'Сыр': 350}
    product = max(prices, key=prices.get)
    print('Товары:', prices)
    print('Самый дорогой товар:', product, '—', prices[product], 'руб.')


def task_5_7():
    names = ['Анна', 'Иван', 'Анна', 'Олег', 'Иван', 'Анна']
    counts = {}
    for name in names:
        counts[name] = counts.get(name, 0) + 1
    repeated = [name for name in counts if counts[name] > 1]
    print('Имена:', names)
    print('Повторяющиеся:', repeated)
    maximum = max(counts.values())
    print('Чаще всего:', [name for name in counts if counts[name] == maximum])


def task_5_8():
    text = input('Введите строку: ')
    indices = {}
    for i, char in enumerate(text):
        if char not in indices:
            indices[char] = i
    print('Первые индексы:', indices)


GROUPS = [
    ('Циклы', [('Таблица умножения', task_1_1), ('Сумма нечётных', task_1_2), ('Делители', task_1_3), ('Факториал', task_1_4), ('Фибоначчи', task_1_5)]),
    ('Списки', [('Чётные элементы', task_2_1), ('Максимум и минимум', task_2_2), ('Сортировка', task_2_3), ('Удаление дубликатов', task_2_4), ('Обмен элементов', task_2_5)]),
    ('Словари', [('Средний балл', task_3_1), ('Количество букв', task_3_2), ('Квадраты', task_3_3), ('Словарь из списков', task_3_4)]),
    ('Множества', [('Пересечение и объединение', task_4_1), ('Уникальные слова', task_4_2), ('Общие элементы', task_4_3), ('Подмножество', task_4_4), ('Удаление элементов', task_4_5)]),
    ('Комбинированные задания', [('Уникальные числа', task_5_1), ('Количество повторений', task_5_2), ('Длинные слова', task_5_3), ('Количество слов', task_5_4), ('Список и множество', task_5_5), ('Самый дорогой товар', task_5_6), ('Повторяющиеся имена', task_5_7), ('Индексы символов', task_5_8)])
]


def main():
    while True:
        print('\nЛАБОРАТОРНАЯ РАБОТА №2')
        for i, (name, _) in enumerate(GROUPS, 1):
            print(f'{i}. {name}')
        print('0. Выход')
        group = read_int('Выберите группу: ')
        if group == 0:
            break
        if not 1 <= group <= len(GROUPS):
            print('Нет такой группы.')
            continue
        tasks = GROUPS[group - 1][1]
        while True:
            for i, (name, _) in enumerate(tasks, 1):
                print(f'{i}. {name}')
            task = read_int('Выберите задание (0 — назад): ')
            if task == 0:
                break
            if not 1 <= task <= len(tasks):
                print('Нет такого задания.')
                continue
            name, func = tasks[task - 1]
            print(f'\nЗадание {group}.{task}: {name}')
            func()
            print()
            break


if __name__ == '__main__':
    main()
