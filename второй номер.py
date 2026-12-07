import re


def prochitat_tekst():
    tekst = ""
    print("Введите текст:")

    while True:
        try:
            stroka = input()
        except EOFError:
            break

        if stroka == "":
            break

        tekst += stroka + "\n"

    return tekst


def proverit_skobki(nomer):
    schetchik = 0

    for simvol in nomer:
        if simvol == "(":
            schetchik += 1

        elif simvol == ")":
            schetchik -= 1

        if schetchik < 0:
            return False

    return schetchik == 0


def nayti_kandidatov(tekst):
    kandidaty = []

    pattern = r'(?<!\S)([+]?\d[\d ()-]*\d)(?=$|[\s,.])'

    sovpadeniya = re.finditer(pattern, tekst)

    for sovpadenie in sovpadeniya:
        nomer = sovpadenie.group(1)

        kandidaty.append(nomer)

    return kandidaty


def nayti_telefony(kandidaty):
    rezultaty = []

    for nomer in kandidaty:

        if not proverit_skobki(nomer):
            continue

        cifry = re.sub(r'\D', '', nomer)

        if re.fullmatch(r'([57]\d{8}|0[57]\d{8}|996[57]\d{8})', cifry):

            telefon = "+996" + cifry[-9:]

            if telefon not in rezultaty:
                rezultaty.append(telefon)

    return rezultaty


def main():
    tekst = prochitat_tekst()

    kandidaty = nayti_kandidatov(tekst)

    telefony = nayti_telefony(kandidaty)

    print("\nНайденные мобильные номера:")

    for telefon in telefony:
        print(telefon)


main()
