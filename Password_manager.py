
import json
import string
import random

symbols = string.ascii_letters + string.digits + "!_?"      # Выбираем символы, которые мы хотим получать при генерации нового пароля и склеиваем их
# print(random.choice(symbols))                             # Генерация случайного символа


# 1.Придумываем, как хранить данные на диске, загружать, сохранять и считывать их.

def load_db(filename):                   # функция считывает данные из json
    with open(filename) as file:         # открытие файла
        db = json.load(file)             # считывание файла

    return db

def save_db(filename, db):               # функция сохраняет данные в json
    with open(filename, "w") as file:    # открытие файла
        json.dump(db, file, indent=3)    # сохранение в файл


# 2.Напишем функции для добавления и изменения паролей.

def add_pass(db):
    site = input("  Введите название сайта: ")      # Считываем имя сайта
    login = input("  Введите логин: ")              # Считываем логин
    password = input("  Введите пароль: ")          # Считываем пароль

    db.append(
        {
                "site": site,
                "login": login,
                "password": password
        }
    )

def change(subject, prev):
    t = input(f"Введите {subject} ({prev}): ")
    if t == "":
        return prev
    else:
        return t

def change_pass(info):
    info["site"] = change("название сайта", info["site"])
    info["login"] = change("логин", info["login"])
    info["password"] = change("пароль", info["password"])


# 3.Реалезуем генерацию паролей разного типа.

def compare(s1, s2):                # Вспомогательная функция для проверки сгенерированного пароля (на сколько он хорош)

    s1_set = set(s1)
    s2_set = set(s2)
    inter = s1_set.intersection(s2_set)
    return len(inter) > 0

def gen_pass(L):
    while True:
        res = ""
        for i in range(L):
            res += random.choice(symbols)

        bools = [
            compare(res, string.ascii_lowercase),
            compare(res, string.ascii_uppercase),
            compare(res, string.digits),
            compare(res, "!_?"),
            res[0] not in string.ascii_uppercase
        ]
        if all(bools):
            return res

def add_and_gen(db):
    site = input("  Введите название сайта: ")
    login = input("  Введите логин: ")
    L = int(input("  Введите длину пароля: "))
    password = gen_pass(L)

    db.append(
        {
            "login": login,
            "password": password,
            "site": site
        }
    )


# 4.Напишем функции поиска и вывода паролей.

def show(info, num):     # Сделаем красивый вид вывода информации поиска
    print(f"{num:3} | {info['site']:10} | {info['login']:10} | {info['password']:10}")

def search(db):
    site = input("  Введите название сайта: ")
    results = []        # Создадим список, где будут храниться все пароли
    for info in db:
        if site in info["site"]:
            results.append(info)

    for num, info in enumerate(results):
        show(info, num)

    b = pass_mode()
    if b == "2":
        num = int(input("Введите номер пароля: "))
        db.remove(results[num])
    elif b == "3":
        num = int(input("Введите номер пароля: "))
        info = results[num]
        change_pass(info)


# 5.Создадим функцию для поиска уязвимостей.

def pass_mode():
    print("Список действий: ")
    print("1 - Выйти из поиска")
    print("2 - Удалить пароль")
    print("3 - Изменить пароль")
    b = input("Введите номер действия: ")
    return b

def check(db):
    cnt = {}
    for info in db:
        if info["password"] in cnt:
            cnt[info["password"]] += 1
        else:
            cnt[info["password"]] = 1

    for password, num in cnt.items():
        if num > 1:
            print(f"Пароль '{password}' не безопасен, т.к. он уже используется на сайтах: ")
            for info in db:
                if info["password"] == password:
                    print(f"  {info['site']} с логином {info['login']}")


# 6.Собираем все кусочки написанного кода, чтобы получилась единая программа.

def mode():
    print('Список режимов:')
    print("1 - Добавить пароль")
    print("2 - Сгенерировать новый пароль")
    print("3 - Найти пароль")
    print("4 - Найти уязвимости(повторяющиеся пароли)")
    print("5 - Выйти из программы")
    m = input('Введите номер режима: ')
    return m

def loop(filename):
    db = load_db(filename)
    while True:
        m = mode()
        if m == "1":
            add_pass(db)
        elif m == "2":
            add_and_gen(db)
        elif m == "3":
            search(db)
        elif m == "4":
            check(db)
        elif m == "5":
            break
        else:
            print("Такого режима нет!")

    save_db(filename, db)

loop("user.json")