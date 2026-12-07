def vvod_studentov():
    studenty = {}

    print("Введите данные студентов (для окончания введите !!!):")

    while True:
        stroka = input()

        if stroka == "!!!":
            break

        try:
            imya, navyki = stroka.split("---")
        except ValueError:
            print("Ошибка ввода! Повторите строку.")
            continue

        imya = imya.strip()

        if not imya or imya in studenty:
            print("Ошибка ввода! Повторите строку.")
            continue

        navyki = set(n.strip() for n in navyki.split(","))

        if "" in navyki:
            print("Ошибка ввода! Повторите строку.")
            continue

        studenty[imya] = navyki

    return studenty


def odinakovie_navyki(studenty):
    imena = list(studenty.keys())
    est = False

    print("\nа. Студенты с одинаковыми наборами навыков:")

    for i in range(len(imena)):
        for j in range(i + 1, len(imena)):
            if studenty[imena[i]] == studenty[imena[j]]:
                print(imena[i], "и", imena[j])
                est = True

    if not est:
        print("Таких студентов нет.")


def nadmnozhestvo(studenty):
    est = False

    print("\nб. Студенты со строгим надмножеством навыков:")

    for imya1 in studenty:
        for imya2 in studenty:
            if imya1 != imya2:
                if studenty[imya1] > studenty[imya2]:
                    print(imya1, "является надмножеством", imya2)
                    est = True

    if not est:
        print("Таких студентов нет.")


def maksimum_navykov(studenty):
    print("\nв. Студенты с самым большим количеством навыков:")

    if not studenty:
        print("Студентов нет.")
        return

    maksimum = max(len(navyki) for navyki in studenty.values())

    for imya, navyki in studenty.items():
        if len(navyki) == maksimum:
            print(imya, "-", maksimum, "навыков")


def matrica_skhodstva(studenty):
    print("\nг. Матрица сходства навыков:")

    imena = list(studenty.keys())

    print(" " * 15, end="")

    for imya in imena:
        print(f"{imya:12}", end="")

    print()

    for imya1 in imena:
        print(f"{imya1:15}", end="")

        for imya2 in imena:
            peresechenie = studenty[imya1] & studenty[imya2]
            obedinenie = studenty[imya1] | studenty[imya2]

            if len(obedinenie) == 0:
                koefficient = 1.0
            else:
                koefficient = len(peresechenie) / len(obedinenie)

            print(f"{koefficient:<12.2f}", end="")

        print()


def main():
    studenty = vvod_studentov()

    odinakovie_navyki(studenty)
    nadmnozhestvo(studenty)
    maksimum_navykov(studenty)
    matrica_skhodstva(studenty)


main()
