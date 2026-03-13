from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError
import ssl

# Игнорируем SSL ошибки
ssl_context = ssl.create_default_context()
ssl_context.check_hostname = False
ssl_context.verify_mode = ssl.CERT_NONE

urls = [
    "https://github.com/",
    "https://www.binance.com/en",
    "https://tomtit.tomsk.ru/",
    "https://jsonplaceholder.typicode.com/",
    "https://moodle.tomtit-tomsk.ru/"
]

print("Результаты проверки сайтов:\n")

for url in urls:
    try:
        req = Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        response = urlopen(req, context=ssl_context, timeout=5)
        code = response.getcode()

        if code == 200:
            status = "доступен"
        elif code == 403:
            status = "вход запрещен"
        elif code == 404:
            status = "не найден"
        else:
            status = f"код {code}"

        print(f"{url} – {status} – {code}")
        response.close()

    except HTTPError as e:
        code = e.code
        if code == 403:
            status = "вход запрещен"
        elif code == 404:
            status = "не найден"
        else:
            status = f"код {code}"
        print(f"{url} – {status} – {code}")

    except URLError:
        print(f"{url} – не доступен – ошибка соединения")
    except Exception:
        print(f"{url} – не доступен – ошибка")