students = {
    "Мария": [4, 4, 5, 3],
    "Глаша": [4, 3, 4, 5, 2],
    "Сина": [5, 5, 4, 5],
    "Роза": [3, 2, 4, 3]
}


def proverka(students):
    try:
        for imya, ocenki in students.items():
            if not isinstance(imya, str) or not imya:
                raise ValueError("Некорректное имя")

            if not isinstance(ocenki, list) or not ocenki:
                raise ValueError("Некорректный список оценок")

            if not all(map(lambda x: type(x) == int and 2 <= x <= 5, ocenki)):
                raise ValueError("Оценки должны быть от 2 до 5")

        return True

    except (ValueError, TypeError) as oshibka:
        print("Ошибка:", oshibka)
        return False


def srednie_bally(students):
    return dict(map(
        lambda p: (p[0], round(sum(p[1]) / len(p[1]), 2)),
        students.items()
    ))


def sortirovka(srednie):
    return dict(sorted(
        srednie.items(),
        key=lambda p: (-p[1], p[0])
    ))


def kolichestvo(students):
    return sum(map(len, students.values()))


def razbros(students):
    return max(
        students,
        key=lambda x: max(students[x]) - min(students[x])
    )


if proverka(students):
    srednie = srednie_bally(students)

    rezultaty = {
        "a. Средние баллы": srednie,
        "b. Сортировка": sortirovka(srednie),
        "c. Количество оценок": kolichestvo(students),
        "d. Наибольший разброс": razbros(students)
    }

    for nazvanie, rezultat in rezultaty.items():
        print(nazvanie, ":", rezultat)
