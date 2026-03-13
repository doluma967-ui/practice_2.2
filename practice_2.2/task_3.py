from urllib.request import urlopen
import json
import os
import ssl

# Игнорируем SSL ошибки
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

URL = "https://www.cbr-xml-daily.ru/daily_json.js"
FILE = "save.json"
groups = {}

# Загрузка групп
if os.path.exists(FILE):
    with open(FILE, 'r', encoding='utf-8') as f:
        groups = json.load(f)


def save():
    with open(FILE, 'w', encoding='utf-8') as f:
        json.dump(groups, f, ensure_ascii=False, indent=2)


def get_data():
    try:
        response = urlopen(URL, context=ctx, timeout=5)
        return json.loads(response.read())['Valute']
    except:
        print("Ошибка загрузки!")
        return {}


while True:
    data = get_data()
    if not data: break

    print("\n1. Все валюты  2. Поиск  3. Новая группа")
    print("4. Мои группы  5. Изменить  6. Выход")
    cmd = input("> ")

    if cmd == '1':
        for code, val in sorted(data.items()):
            print(f"{code}: {val['Name'][:20]} - {val['Value'] / val['Nominal']:.2f} ₽")

    elif cmd == '2':
        code = input("Код: ").upper()
        if code in data:
            v = data[code]
            print(f"{code}: {v['Name']} - {v['Value'] / v['Nominal']:.2f} ₽")
        else:
            print("Не найдено")

    elif cmd == '3':
        name = input("Имя группы: ")
        codes = input("Коды через пробел: ").upper().split()
        groups[name] = [c for c in codes if c in data]
        save()

    elif cmd == '4':
        for name, codes in groups.items():
            print(f"\n{name}:")
            for c in codes:
                if c in data:
                    print(f"  {c}: {data[c]['Value'] / data[c]['Nominal']:.2f} ₽")

    elif cmd == '5':
        name = input("Имя группы: ")
        if name in groups:
            print(f"Текущие: {', '.join(groups[name])}")
            a = input("1 - добавить, 2 - удалить: ")
            code = input("Код: ").upper()
            if a == '1' and code in data and code not in groups[name]:
                groups[name].append(code)
            elif a == '2' and code in groups[name]:
                groups[name].remove(code)
            save()

    elif cmd == '6':
        break

    input("Enter...")