from urllib.request import Request, urlopen
import json
import ssl

# Отключаем проверку SSL (для простоты)
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

BASE = "https://api.github.com"
HEADERS = {'User-Agent': 'Python-App'}

def api_get(url):
    try:
        req = Request(url, headers=HEADERS)
        return json.loads(urlopen(req, context=ctx, timeout=10).read())
    except Exception as e:
        print(f"Ошибка: {e}")
        return None

# 1. Профиль пользователя
def get_profile(user):
    data = api_get(f"{BASE}/users/{user}")
    if data:
        print(f"\n--- ПРОФИЛЬ {user} ---")
        print(f"Имя: {data.get('name', '—')}")
        print(f"Ссылка: {data.get('html_url', '—')}")
        print(f"Репозитории: {data.get('public_repos', 0)}")
        print(f"Подписки: {data.get('following', 0)}")
        print(f"Подписчики: {data.get('followers', 0)}")

        # Получаем количество обсуждений (issues) через поиск
        issues = api_get(f"{BASE}/search/issues?q=author:{user}+type:issue")
        print(f"Обсуждения: {issues.get('total_count', 0) if issues else 0}")

# 2. Все репозитории пользователя
def get_repos(user):
    repos = api_get(f"{BASE}/users/{user}/repos?per_page=100")
    if repos:
        print(f"\n--- РЕПОЗИТОРИИ {user} ---")
        for r in repos:
            print(f"\nНазвание: {r['name']}")
            print(f"Ссылка: {r['html_url']}")
            print(f"Просмотры: {r.get('watchers_count', 0)}")
            print(f"Язык: {r.get('language', '—')}")
            print(f"Видимость: {'Публичный' if not r['private'] else 'Приватный'}")
            print(f"Ветка: {r.get('default_branch', '—')}")

# 3. Поиск репозиториев по названию
def search_repos(query):
    data = api_get(f"{BASE}/search/repositories?q={query}&per_page=10")
    if data and data['items']:
        print(f"\n--- РЕЗУЛЬТАТЫ ПОИСКА: {query} ---")
        for r in data['items']:
            print(f"\n• {r['full_name']}")
            print(f"  Ссылка: {r['html_url']}")
            print(f"  Язык: {r.get('language', '—')}")
            print(f"  ⭐ {r.get('stargazers_count', 0)}")

# Меню
while True:
    print("\n1. Профиль пользователя")
    print("2. Репозитории пользователя")
    print("3. Поиск репозиториев")
    print("4. Выход")
    choice = input("> ")

    if choice == '1':
        get_profile(input("Имя пользователя: "))
    elif choice == '2':
        get_repos(input("Имя пользователя: "))
    elif choice == '3':
        search_repos(input("Поисковый запрос: "))
    elif choice == '4':
        break
    input("\nEnter...")