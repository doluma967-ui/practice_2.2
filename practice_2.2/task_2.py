import time
import os
import random
from datetime import datetime

while True:
    os.system('cls' if os.name == 'nt' else 'clear')
    print("=" * 50)
    print(f"СИСТЕМНЫЙ МОНИТОР - {datetime.now().strftime('%H:%M:%S')}")
    print("=" * 50)

    # Генерируем случайные данные для демонстрации
    cpu = random.randint(10, 90)
    ram = random.randint(20, 80)
    disk = random.randint(30, 70)


    def bar(p):
        return '█' * int(p / 5) + '░' * (20 - int(p / 5))


    print(f"\nCPU: {bar(cpu)} {cpu}%")
    print(f"RAM: {bar(ram)} {ram}%")
    print(f"DISK: {bar(disk)} {disk}%")
    print("\nCtrl+C для выхода")

    time.sleep(1)